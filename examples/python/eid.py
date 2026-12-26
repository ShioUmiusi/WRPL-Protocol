#!/usr/bin/env python3
"""Dependency-free decoders for ECS wire EIDs and MPI object references.

The ECS 2/3/4-byte forms follow Dagor's ``read_server_eid`` and
``write_server_eid``. The four-byte branch is established by that source
implementation and synthetic vectors only; decoding one does not imply that a
four-byte EID has been observed in replay traffic.

The ECS wire word and Dagor's in-memory ``EntityId`` use different generation
positions. ECS wire EIDs place generation above a 20-bit index. MPI extension
values and in-memory handles pack a 22-bit index above a 10-bit generation as
``(index << 10) | generation``. Keep those representations separate.

This module reads already decoded byte buffers. It does not parse replay
packets, decompress payloads, or track entity lifetimes.
"""

from __future__ import annotations

from typing import Any

__all__ = [
    "BitCursor",
    "DecodeError",
    "decode_mpi_object_ref",
    "decode_server_eid",
    "encode_server_eid",
    "encode_uleb128",
]

_MAX_U32 = (1 << 32) - 1
_SHORT_INDEX_LIMIT = 1 << 14
_WIRE_INDEX_LIMIT = 1 << 20
_MEMORY_INDEX_LIMIT = 1 << 22
_GENERATION_LIMIT = 1 << 10


class DecodeError(ValueError):
    """Malformed input or an out-of-range cursor operation."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code


def _as_bytes(data: Any, name: str = "data") -> bytes:
    if isinstance(data, bytes):
        return data
    if isinstance(data, (bytearray, memoryview)):
        try:
            return memoryview(data).cast("B").tobytes()
        except (TypeError, ValueError, BufferError) as exc:
            raise TypeError(f"{name} must be a contiguous byte buffer") from exc
    raise TypeError(f"{name} must be bytes, bytearray, or memoryview")


def _uint(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return value


class BitCursor:
    """MSB-first bit cursor over an immutable byte buffer."""

    def __init__(self, data: bytes | bytearray | memoryview, bit_pos: int = 0) -> None:
        self.data = _as_bytes(data)
        self.limit = len(self.data) * 8
        if isinstance(bit_pos, bool) or not isinstance(bit_pos, int):
            raise TypeError("bit_pos must be an int")
        if not 0 <= bit_pos <= self.limit:
            raise DecodeError("CURSOR_RANGE", "cursor starts outside the buffer")
        self.pos = bit_pos

    def bits(self, count: int) -> int:
        """Read ``count`` bits, first bit from the most significant byte bit."""
        if isinstance(count, bool) or not isinstance(count, int):
            raise TypeError("bit count must be an int")
        if count < 0:
            raise ValueError("bit count must be non-negative")
        if self.pos + count > self.limit:
            raise DecodeError("TRUNCATED", "truncated bit read")
        value = 0
        for _ in range(count):
            byte = self.data[self.pos >> 3]
            value = (value << 1) | ((byte >> (7 - (self.pos & 7))) & 1)
            self.pos += 1
        return value

    def u16(self) -> int:
        """Read a little-endian unsigned 16-bit integer without aligning."""
        return self.bits(8) | (self.bits(8) << 8)

    def uleb128(self, max_bytes: int = 5) -> tuple[int, int]:
        """Read a strict, canonical unsigned 32-bit ULEB128 value.

        Returns ``(value, bytes_consumed)``. At most five bytes are allowed,
        the fifth byte may carry only four payload bits, and a multi-byte
        encoding may not end in a zero payload group.
        """
        if (
            isinstance(max_bytes, bool)
            or not isinstance(max_bytes, int)
            or not 1 <= max_bytes <= 5
        ):
            raise ValueError("max_bytes must be an integer from 1 to 5")
        value = 0
        for group in range(max_bytes):
            byte = self.bits(8)
            payload = byte & 0x7F
            if group == 4 and payload > 0x0F:
                raise DecodeError("ULEB_OVERFLOW", "ULEB128 exceeds u32")
            value |= payload << (7 * group)
            if not byte & 0x80:
                if group and payload == 0:
                    raise DecodeError("ULEB_NONCANONICAL", "non-canonical ULEB128")
                return value, group + 1
        raise DecodeError("ULEB_TOO_LONG", "ULEB128 exceeds five bytes")


def decode_server_eid(cursor: BitCursor) -> dict[str, Any]:
    """Decode one ECS server EID from ``cursor`` in MSB-first bit order."""
    if not isinstance(cursor, BitCursor):
        raise TypeError("cursor must be a BitCursor")
    start = cursor.pos
    first = cursor.u16()
    if first & 1:
        form = "2"
        index = first >> 2
        generation = (first >> 1) & 1
    elif first & 2:
        form = "3"
        index = first >> 2
        generation = cursor.bits(8) + 2
    else:
        form = "4"
        value = first | (cursor.u16() << 16)
        index = (value >> 2) & 0xFFFFF
        generation = value >> 22
    return {
        "form": form,
        "bytes": int(form),
        "bits": cursor.pos - start,
        "index": index,
        "generation": generation,
    }


def decode_mpi_object_ref(cursor: BitCursor) -> dict[str, Any]:
    """Decode one type-4 MPI object reference from ``cursor``.

    ``0xFFFF`` is the invalid-object sentinel. Other words whose low 11 bits
    are not all ones are short references in a separate namespace. A word
    with low 11 bits equal to ``0x7FF`` and not ``0xFFFF`` is followed by a
    ULEB128 MPI extension. The extension is unpacked with the in-memory
    layout, not with the ECS wire layout.
    """
    if not isinstance(cursor, BitCursor):
        raise TypeError("cursor must be a BitCursor")
    start = cursor.pos
    first = cursor.u16()
    if first == 0xFFFF:
        return {"kind": "sentinel", "first": first, "bits": cursor.pos - start}
    if (first & 0x7FF) != 0x7FF:
        return {
            "kind": "short",
            "first": first,
            "namespace": first >> 11,
            "uid": first & 0x7FF,
            "bits": cursor.pos - start,
        }
    packed, uleb_bytes = cursor.uleb128()
    index = packed >> 10
    generation = packed & 0x3FF
    return {
        "kind": "extended",
        "first": first,
        "uleb_bytes": uleb_bytes,
        "packed_eid": packed,
        "index": index,
        "generation": generation,
        "bits": cursor.pos - start,
    }


def encode_server_eid(
    index: int, generation: int, *, force_form: str | None = None
) -> bytes:
    """Encode an ECS wire EID using the shortest form unless forced.

    ``force_form`` is intended for synthetic decoder tests. The four-byte
    form accepts any wire-valid pair even when a shorter form would exist.
    """
    index = _uint(index, "index")
    generation = _uint(generation, "generation")
    form = force_form
    if form is not None and form not in {"2", "3", "4"}:
        raise ValueError("force_form must be '2', '3', '4', or None")
    if form is None:
        if index < _SHORT_INDEX_LIMIT and generation < 2:
            form = "2"
        elif index < _SHORT_INDEX_LIMIT and generation <= 257:
            form = "3"
        else:
            form = "4"
    if form == "2":
        if index >= _SHORT_INDEX_LIMIT or generation >= 2:
            raise ValueError("2-byte EID range exceeded")
        word = (index << 2) | (generation << 1) | 1
        return word.to_bytes(2, "little")
    if form == "3":
        if index >= _SHORT_INDEX_LIMIT or not 2 <= generation <= 257:
            raise ValueError("3-byte EID range exceeded")
        word = (index << 2) | 2
        return word.to_bytes(2, "little") + bytes([generation - 2])
    if index >= _WIRE_INDEX_LIMIT or generation >= _GENERATION_LIMIT:
        raise ValueError("4-byte ECS wire EID range exceeded")
    word = (index << 2) | (generation << 22)
    return word.to_bytes(4, "little")


def encode_uleb128(value: int) -> bytes:
    """Encode an unsigned 32-bit value as canonical ULEB128."""
    value = _uint(value, "value")
    if value > _MAX_U32:
        raise ValueError("ULEB128 value exceeds u32")
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            byte |= 0x80
        out.append(byte)
        if not value:
            return bytes(out)
