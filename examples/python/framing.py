"""Dependency-free framing iterator for a decompressed WRPL packet stream.

The iterator consumes a bytes-like object, restores packet timestamps before
optional type filtering, and exposes read-only views into the input. Unknown
packet types, including type 7, remain opaque bodies that callers can preserve.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass


class ProtocolError(ValueError):
    """A framing error with a stable code and stream offset."""

    def __init__(self, code: str, offset: int, detail: str = "") -> None:
        self.code = code
        self.offset = offset
        self.detail = detail
        message = f"{code} at offset {offset}"
        if detail:
            message = f"{message}: {detail}"
        super().__init__(message)


@dataclass(frozen=True, slots=True)
class Frame:
    """One parsed packet and its half-open locations in the packet stream."""

    index: int
    offset: int
    prefix_width: int
    length: int
    start: int
    end: int
    ptype: int
    timestamp_ms: int | None
    header_length: int
    explicit_timestamp: bool
    raw: memoryview
    payload: memoryview


def _readonly_bytes_view(data: object) -> memoryview:
    try:
        view = memoryview(data)
    except TypeError as exc:
        raise TypeError("stream must support the buffer protocol") from exc
    if not view.readonly:
        view = memoryview(view.tobytes())
    if view.ndim != 1 or view.format != "B" or not view.c_contiguous:
        if view.ndim == 1 and view.c_contiguous:
            try:
                view = view.cast("B")
            except (TypeError, ValueError):
                view = memoryview(view.tobytes())
        else:
            view = memoryview(view.tobytes())
    return view


def _u32le(view: memoryview, offset: int) -> int:
    return (
        view[offset]
        | (view[offset + 1] << 8)
        | (view[offset + 2] << 16)
        | (view[offset + 3] << 24)
    )


def _prefix(view: memoryview, offset: int) -> tuple[int, int]:
    size = len(view)
    first = view[offset]
    if first & 0x80:
        return 1, first & 0x7F
    if first & 0x40:
        if offset + 1 >= size:
            raise ProtocolError("truncated_prefix", offset, "two-byte prefix")
        return 2, ((first & 0x3F) << 8) | view[offset + 1]
    if first & 0x20:
        if offset + 2 >= size:
            raise ProtocolError("truncated_prefix", offset, "three-byte prefix")
        return 3, (
            ((first & 0x1F) << 16)
            | (view[offset + 1] << 8)
            | view[offset + 2]
        )
    raise ProtocolError("unknown_prefix", offset, f"first byte 0x{first:02x}")


def iter_frames(
    stream: object,
    *,
    ptypes: Iterable[int] | None = None,
) -> Iterator[Frame]:
    """Yield packets in stream order with read-only raw and payload views.

    Packet lengths count the header and body but exclude the prefix. Explicit
    packets have a six-byte header and read a little-endian u32 timestamp at
    header offset 2. Inherited packets have a two-byte header and reuse the
    last explicit timestamp across packet types. Timestamp inheritance is
    resolved before ``ptypes`` filtering; ``index`` always counts every parsed
    packet. Type 0 must have an empty body and ends iteration. Type 1 must have
    an empty body and continues. All other types, including uninterpreted type
    7, are yielded with their bodies intact unless excluded by ``ptypes``.
    """

    view = _readonly_bytes_view(stream)
    allowed = None if ptypes is None else frozenset(ptypes)
    cursor = 0
    last_timestamp: int | None = None
    index = 0
    size = len(view)

    while cursor < size:
        prefix_width, length = _prefix(view, cursor)
        if length < 2:
            raise ProtocolError("packet_too_short", cursor, f"length {length}")
        start = cursor + prefix_width
        end = start + length
        if end > size:
            raise ProtocolError(
                "packet_out_of_bounds",
                cursor,
                f"end {end} exceeds stream size {size}",
            )

        first = view[start]
        ptype = first & 0xEF
        explicit = (first & 0x10) == 0
        header_length = 6 if explicit else 2
        if length < header_length:
            raise ProtocolError(
                "truncated_header",
                start,
                f"type {ptype} needs {header_length} bytes, packet has {length}",
            )

        if explicit:
            timestamp = _u32le(view, start + 2)
            last_timestamp = timestamp
        else:
            timestamp = last_timestamp

        body_start = start + header_length
        payload = view[body_start:end]
        if ptype in (0, 1) and len(payload) != 0:
            raise ProtocolError(
                "nonempty_control_body",
                start,
                f"type {ptype} has {len(payload)} body bytes",
            )

        frame = Frame(
            index=index,
            offset=cursor,
            prefix_width=prefix_width,
            length=length,
            start=start,
            end=end,
            ptype=ptype,
            timestamp_ms=timestamp,
            header_length=header_length,
            explicit_timestamp=explicit,
            raw=view[cursor:end],
            payload=payload,
        )
        index += 1
        cursor = end

        if allowed is None or ptype in allowed:
            yield frame
        if ptype == 0:
            return
