#!/usr/bin/env python3
"""Experimental reader for the F0AB candidate record bitstream.

This module is a post-hoc fit: the record grammar was selected by examining
the same material later used to check closure.  It has no prospective blind
validation, and other tail-width rules can fit the same observations.  It is
therefore a working hypothesis, not a confirmed protocol requirement.

Only the fitted rule is accepted.  Alternative retrospective modes, unknown
tail tags, and nonzero terminators are refused as unsupported by this
experimental reader.  Those refusals describe the reader's fitted domain and
do not establish that such inputs are forbidden by the wire format.

The values A, W, x, y, and z are preserved as opaque bit fields.  No business
meaning is assigned to them.
"""

from __future__ import annotations

from typing import Any

__all__ = ["F0ABError", "READER_VERSION", "SUPPORTED_MODE", "parse_message"]

READER_VERSION = "f0ab-reader-py/0.1.0-experimental"
SUPPORTED_MODE = "post-hoc-fit"
MIN_RECORD_BITS = 41


class F0ABError(ValueError):
    """The input is outside this experimental reader's supported domain."""

    def __init__(
        self,
        code: str,
        *,
        bit_offset: int | None = None,
        record_index: int | None = None,
        detail: str | None = None,
    ) -> None:
        self.code = code
        self.bit_offset = bit_offset
        self.record_index = record_index
        self.detail = detail
        message = code
        if bit_offset is not None:
            message += f" at bit {bit_offset}"
        if record_index is not None:
            message += f" record {record_index}"
        if detail:
            message += f": {detail}"
        super().__init__(message)


class _BitReader:
    def __init__(self, data: bytes, bit_limit: int | None = None) -> None:
        self.data = data
        self.limit = len(data) * 8 if bit_limit is None else bit_limit
        if self.limit < 0 or self.limit > len(data) * 8:
            raise F0ABError("INVALID_BIT_LIMIT", bit_offset=self.limit)
        self.pos = 0

    def read_bits(self, width: int, *, record_index: int | None = None) -> int:
        if width < 0 or self.pos + width > self.limit:
            raise F0ABError(
                "TRUNCATED",
                bit_offset=self.pos,
                record_index=record_index,
                detail=f"need {width} bits",
            )
        value = 0
        for _ in range(width):
            byte = self.data[self.pos >> 3]
            bit = (byte >> (7 - (self.pos & 7))) & 1
            value = (value << 1) | bit
            self.pos += 1
        return value

    def read_byte(self, *, record_index: int | None = None) -> int:
        return self.read_bits(8, record_index=record_index)

    def read_uleb128(
        self,
        field: str,
        *,
        record_index: int | None = None,
    ) -> tuple[int, int]:
        start = self.pos
        value = 0
        shift = 0
        count = 0
        while True:
            if count >= 10:
                raise F0ABError(
                    "ULEB_OVERFLOW",
                    bit_offset=start,
                    record_index=record_index,
                    detail=field,
                )
            octet = self.read_byte(record_index=record_index)
            count += 1
            value |= (octet & 0x7F) << shift
            if not (octet & 0x80):
                if count > 1 and octet == 0:
                    raise F0ABError(
                        "NON_CANONICAL_ULEB",
                        bit_offset=start,
                        record_index=record_index,
                        detail=field,
                    )
                if count == 10 and octet > 1:
                    raise F0ABError(
                        "ULEB_OVERFLOW",
                        bit_offset=start,
                        record_index=record_index,
                        detail=field,
                    )
                return value, count
            shift += 7


def _tail_width(tag: int) -> int | None:
    if tag == 0x00:
        return 0
    if 0x40 <= tag <= 0x7F:
        return 16
    return None


def _parse_payload(data: bytes, bit_length: int) -> dict[str, Any]:
    reader = _BitReader(data, bit_length)
    records: list[dict[str, int]] = []
    long_records = 0
    short_records = 0
    record_index = 0

    while reader.pos < bit_length:
        if bit_length - reader.pos < MIN_RECORD_BITS:
            raise F0ABError(
                "BOUNDARY_MISMATCH",
                bit_offset=reader.pos,
                record_index=record_index,
                detail="remaining bits shorter than minimum record",
            )

        a_value, a_width = reader.read_uleb128("A", record_index=record_index)
        word = reader.read_bits(32, record_index=record_index)
        tag = word & 0xFF
        tail_bits = _tail_width(tag)
        if tail_bits is None:
            raise F0ABError(
                "UNKNOWN_BRANCH",
                bit_offset=reader.pos,
                record_index=record_index,
                detail=f"tag=0x{tag:02x}",
            )

        x: int | None = None
        y: int | None = None
        if tail_bits == 16:
            x = reader.read_byte(record_index=record_index)
            y = reader.read_byte(record_index=record_index)
            long_records += 1
        else:
            short_records += 1

        terminator = reader.read_bits(1, record_index=record_index)
        if terminator != 0:
            raise F0ABError(
                "NONZERO_TERMINATOR",
                bit_offset=reader.pos - 1,
                record_index=record_index,
                detail=f"z={terminator}",
            )

        records.append(
            {
                "a": a_value,
                "a_bytes": a_width,
                "w": word,
                "tag": tag,
                "tail_bits": tail_bits,
                "x": -1 if x is None else x,
                "y": -1 if y is None else y,
                "z": terminator,
            }
        )
        record_index += 1

        if reader.pos < bit_length and bit_length - reader.pos < MIN_RECORD_BITS:
            raise F0ABError(
                "BOUNDARY_MISMATCH",
                bit_offset=reader.pos,
                record_index=record_index,
                detail="trailing bits after record",
            )

    return {
        "records": records,
        "record_count": record_index,
        "long_records": long_records,
        "short_records": short_records,
    }


def parse_message(
    message: bytes | bytearray | memoryview,
    *,
    mode: str = SUPPORTED_MODE,
) -> dict[str, Any]:
    """Parse one F0AB message body, excluding the F0AB opcode.

    ``mode`` exists only to make unsupported decoding modes fail explicitly.
    The sole accepted value is :data:`SUPPORTED_MODE`; the fitted tail-width
    rule is fixed and cannot be switched to an alternative hypothesis.

    Error offsets for payload failures are measured from bit 0 of the payload
    after the outer ULEB128 bit-length prefix.
    """

    if mode != SUPPORTED_MODE:
        raise F0ABError(
            "UNSUPPORTED_MODE",
            detail=f"only {SUPPORTED_MODE!r} is supported",
        )
    if not isinstance(message, (bytes, bytearray, memoryview)):
        raise F0ABError(
            "INVALID_TYPE",
            detail="message must be bytes, bytearray, or memoryview",
        )

    encoded = bytes(message)
    outer_reader = _BitReader(encoded)
    bit_length, outer_bytes = outer_reader.read_uleb128("N")
    byte_length = (bit_length + 7) // 8
    expected_length = outer_bytes + byte_length
    if len(encoded) != expected_length:
        raise F0ABError(
            "OUTER_LENGTH_MISMATCH",
            bit_offset=outer_reader.pos,
            detail=f"got {len(encoded)} expected {expected_length}",
        )

    payload = encoded[outer_bytes : outer_bytes + byte_length]
    parsed = _parse_payload(payload, bit_length)
    unused_bits = byte_length * 8 - bit_length
    padding_nonzero = bool(
        unused_bits and payload and payload[-1] & ((1 << unused_bits) - 1)
    )
    return {
        "bit_length": bit_length,
        "outer_bytes": outer_bytes,
        "byte_length": byte_length,
        "unused_bits": unused_bits,
        "padding_nonzero": padding_nonzero,
        **parsed,
    }
