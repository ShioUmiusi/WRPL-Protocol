"""Dependency-free reference decoder for F09A framing and plain deltas.

The caller supplies raw LZ4 decompression. Its callback must enforce the
``max_output`` argument and return exactly ``expected_size`` bytes-like bytes.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any


class F09AError(ValueError):
    """Malformed F09A input or an invalid decoder callback result."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


Decoder = Callable[[bytes, int, int], bytes | bytearray | memoryview]


def _fail(code: str, message: str) -> None:
    raise F09AError(code, message)


def _as_bytes(value: Any, name: str) -> bytes:
    if not isinstance(value, (bytes, bytearray, memoryview)):
        raise TypeError(f"{name} must be bytes-like")
    if isinstance(value, bytes):
        return value
    try:
        return memoryview(value).cast("B").tobytes()
    except (TypeError, ValueError, BufferError) as exc:
        raise TypeError(f"{name} must be a contiguous byte buffer") from exc


def _read_uleb128(data: bytes, offset: int = 0, max_bytes: int = 5) -> tuple[int, int]:
    if offset < 0 or not 1 <= max_bytes <= 5:
        raise ValueError("invalid ULEB128 bounds")
    value = 0
    for used in range(max_bytes):
        position = offset + used
        if position >= len(data):
            _fail("ULEB_TRUNCATED", "truncated ULEB128")
        byte = data[position]
        value |= (byte & 0x7F) << (7 * used)
        if value > 0xFFFFFFFF:
            _fail("ULEB_OVERFLOW", "ULEB128 exceeds u32")
        if byte < 0x80:
            if used and byte == 0:
                _fail("ULEB_NONCANONICAL", "non-canonical ULEB128")
            return value, position + 1
    _fail("ULEB_OVERFLOW", "ULEB128 exceeds five bytes")


def _callback_bytes(value: Any, limit: int) -> bytes:
    if not isinstance(value, (bytes, bytearray, memoryview)):
        _fail("LZ4_RESULT_TYPE", "LZ4 callback must return bytes-like data")
    if isinstance(value, bytes):
        if len(value) > limit:
            _fail("OUTPUT_LIMIT", "LZ4 callback exceeded max_output")
        return value
    try:
        view = memoryview(value).cast("B")
    except (TypeError, ValueError, BufferError):
        _fail("LZ4_RESULT_TYPE", "LZ4 callback result must be a contiguous byte buffer")
    if len(view) > limit:
        _fail("OUTPUT_LIMIT", "LZ4 callback exceeded max_output")
    return view.tobytes()


def parse_f09a(
    data: bytes | bytearray | memoryview,
    lz4_decode: Decoder | None,
    *,
    max_output: int = 64 * 1024 * 1024,
    allow_unresolved: bool = True,
    baseline_size: int | None = None,
) -> dict[str, Any]:
    """Parse one complete F09A envelope.

    ``max_output`` caps the decoded body on every branch. For ``S > 0`` the
    callback receives ``(block, expected_size, max_output)`` only after the
    declared size passes that cap. Callback exceptions propagate unchanged.
    When ``baseline_size`` is supplied, plain delta indices must be below it.
    Without it, the standalone parser cannot check the prior full baseline.
    """
    if isinstance(max_output, bool) or not isinstance(max_output, int) or max_output < 0:
        _fail("OUTPUT_LIMIT", "invalid output limit")
    if not isinstance(allow_unresolved, bool):
        raise TypeError("allow_unresolved must be bool")
    if baseline_size is not None and (
        isinstance(baseline_size, bool)
        or not isinstance(baseline_size, int)
        or baseline_size < 0
    ):
        raise TypeError("baseline_size must be a non-negative int or None")

    raw = _as_bytes(data, "data")
    bit_length, header_bytes = _read_uleb128(raw)
    if bit_length < 32:
        _fail("BIT_LENGTH_TOO_SMALL", "F09A bit length is shorter than S")
    if bit_length % 8:
        _fail("UNALIGNED_LENGTH", "F09A bit length is not byte-aligned")

    payload_bytes = bit_length // 8
    remaining = len(raw) - header_bytes
    if remaining < payload_bytes:
        _fail("TRUNCATED_BODY", "F09A body is shorter than declared")
    if remaining > payload_bytes:
        _fail("TRAILING_DATA", "F09A envelope has trailing bytes")

    signed = int.from_bytes(raw[header_bytes : header_bytes + 4], "little", signed=True)
    block = raw[header_bytes + 4 :]
    common: dict[str, Any] = {
        "bit_length": bit_length,
        "header_bytes": header_bytes,
        "payload_bytes": payload_bytes,
        "s": signed,
    }
    if signed == 0:
        if not allow_unresolved:
            _fail("UNRESOLVED_BRANCH", "F09A S=0 branch is unresolved")
        return {
            **common,
            "branch": "unresolved",
            "compressed": False,
            "unresolved": True,
            "body": None,
            "block": block,
            "tail": None,
            "delta": None,
        }
    if signed % 8:
        _fail("UNALIGNED_S", "F09A S is not a multiple of eight")

    expected = abs(signed) // 8
    if expected > max_output:
        _fail("OUTPUT_LIMIT", "F09A decoded body exceeds max_output")
    if signed < 0:
        if len(block) != expected:
            _fail("PLAIN_SIZE_MISMATCH", "plain F09A size does not match S")
        body = block
        compressed = False
        branch = "plain"
    else:
        if not callable(lz4_decode):
            _fail("LZ4_CALLBACK", "lz4_decode must be callable")
        decoded = _callback_bytes(lz4_decode(block, expected, max_output), max_output)
        if len(decoded) != expected:
            _fail("LZ4_SIZE_MISMATCH", "LZ4 output does not match declared size")
        body = decoded
        compressed = True
        branch = "lz4"

    if len(body) < 12:
        _fail("TAIL_TRUNCATED", "F09A body is shorter than its 12-byte tail")
    body_length = len(body) - 12
    tail_start = body_length
    marker = int.from_bytes(body[tail_start : tail_start + 4], "little", signed=True)
    a = int.from_bytes(body[tail_start + 4 : tail_start + 8], "little")
    b = int.from_bytes(body[tail_start + 8 : tail_start + 12], "little")
    expected_marker = 8 * body_length if compressed else ~(8 * body_length)
    if marker != expected_marker:
        _fail("TAIL_LENGTH_MISMATCH", "F09A tail marker does not match body length")
    if b <= a:
        _fail("TAIL_ORDER", "F09A B must be greater than A")

    content = body[:body_length]
    delta: list[tuple[int, int]] | None = None
    if not compressed:
        if body_length % 3:
            _fail("DELTA_ALIGNMENT", "plain delta is not a multiple of three bytes")
        entries: list[tuple[int, int]] = []
        previous = -1
        for offset in range(0, body_length, 3):
            index = content[offset] | (content[offset + 1] << 8)
            value = content[offset + 2]
            if index <= previous:
                _fail("DELTA_ORDER", "delta indices are not strictly increasing")
            if baseline_size is not None and index >= baseline_size:
                _fail("DELTA_RANGE", "delta index is outside the baseline")
            entries.append((index, value))
            previous = index
        delta = entries

    return {
        **common,
        "branch": branch,
        "compressed": compressed,
        "unresolved": False,
        "body": body,
        "block": block,
        "tail": {
            "body_length": body_length,
            "content": content,
            "l": marker,
            "a": a,
            "b": b,
            "expected_l": expected_marker,
        },
        "delta": delta,
    }
