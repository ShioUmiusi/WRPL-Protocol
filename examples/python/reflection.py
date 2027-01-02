#!/usr/bin/env python3
"""Read one object-reference-stripped WRPL reflection record.

``read_reflection_fields(record)`` returns the exact field-data bit string in
width-table order. ``read_reflection_record(record)`` also exposes indices,
widths, exact integer values, index-tail bits, and data padding bits.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

__all__ = [
    "ReflectionFormatError",
    "read_reflection_batch",
    "decode_reflected_unit_ref",
    "ReflectionField",
    "ReflectionRecord",
    "read_reflection_fields",
    "read_reflection_record",
    "iter_fields",
]


WIDTH_CODES = (0, 1, 8, 16, 32, 64, 96, 128)


class ReflectionFormatError(ValueError):
    """A malformed reflection record with a stable rejection code."""

    def __init__(self, code: str, detail: str = "") -> None:
        self.code = code
        self.detail = detail
        super().__init__(f"{code}: {detail}" if detail else code)


@dataclass(frozen=True)
class ReflectionField:
    """One field's index, width, raw bits, and exact unsigned integer."""

    index: int
    width: int
    bits: str
    value: int


@dataclass(frozen=True)
class ReflectionRecord:
    """Structural and bit-level details of one stripped reflection record."""

    off: int
    count: int
    field_count: int
    index_width: int
    widths: tuple[int, ...]
    indices: tuple[int, ...]
    fields: tuple[ReflectionField, ...]
    bits: str
    gap_bits: str
    index_tail_bits: str
    descriptor_end_bit: int
    data_end_bit: int
    index_start_bit: int


class _BitReader:
    __slots__ = ("data", "pos", "nbits")

    def __init__(self, data: bytes) -> None:
        self.data = data
        self.pos = 0
        self.nbits = len(data) * 8

    def read_bits(self, count: int) -> str:
        if count < 0:
            raise ReflectionFormatError("negative_width", str(count))
        if self.pos + count > self.nbits:
            raise ReflectionFormatError(
                "bit_eof", f"pos={self.pos} need={count} total={self.nbits}"
            )
        out: list[str] = []
        left = count
        while left:
            byte_index = self.pos >> 3
            bit_index = self.pos & 7
            take = min(left, 8 - bit_index)
            shift = 8 - bit_index - take
            value = (self.data[byte_index] >> shift) & ((1 << take) - 1)
            out.append(format(value, f"0{take}b"))
            self.pos += take
            left -= take
        return "".join(out)

    def read_uint(self, count: int) -> int:
        bits = self.read_bits(count)
        return int(bits, 2) if bits else 0

    def read_uleb(self) -> int:
        value = 0
        index = 0
        while True:
            try:
                byte = self.read_uint(8)
            except ReflectionFormatError as exc:
                if exc.code == "bit_eof" and index >= 5:
                    raise ReflectionFormatError(
                        "uleb_too_long",
                        f"unterminated ULEB128 after {index} bytes",
                    ) from exc
                raise
            value |= (byte & 0x7F) << (7 * index)
            if not (byte & 0x80):
                return value
            index += 1

    def read_ground_uint(self, width: int) -> int:
        value = 0
        shift = 0
        left = width
        while left > 0:
            take = min(8, left)
            value |= self.read_uint(take) << shift
            shift += 8
            left -= take
        return value


def _slot_width(reader: _BitReader) -> tuple[int, bool]:
    code = reader.read_uint(3)
    if code:
        return WIDTH_CODES[code], False
    return reader.read_uleb(), True


def read_reflection_record(
    record: bytes | bytearray | memoryview,
) -> ReflectionRecord:
    """Parse one stripped reflection record while retaining all field bits.

    The input begins at inner-payload byte zero, after any object reference has
    been removed. No batch, compression, reference, or lifecycle parsing is
    performed here.
    """

    if not isinstance(record, (bytes, bytearray, memoryview)):
        raise TypeError("record must be bytes-like")
    raw = bytes(record)
    if len(raw) < 4:
        raise ReflectionFormatError("short", f"bytes={len(raw)}")

    off = int.from_bytes(raw[0:2], "little")
    count = int.from_bytes(raw[2:4], "little")
    field_count = count & 0x0FFF
    index_width = count >> 12

    if field_count == 0 or field_count >= 255:
        raise ReflectionFormatError("field_count", f"n={field_count}")
    if off < 4 or off > len(raw):
        raise ReflectionFormatError("table_offset", f"off={off} bytes={len(raw)}")

    reader = _BitReader(raw)
    reader.pos = off * 8
    widths: list[int] = []
    custom_widths: list[int] = []
    try:
        for _ in range(field_count):
            width, is_custom = _slot_width(reader)
            widths.append(width)
            if is_custom:
                custom_widths.append(width)
    except ReflectionFormatError as exc:
        if exc.code == "bit_eof":
            raise ReflectionFormatError("width_table_end", exc.detail) from exc
        raise

    if (reader.pos + 7) // 8 != len(raw):
        raise ReflectionFormatError(
            "width_table_end",
            f"end_bit={reader.pos} bytes={len(raw)}",
        )
    descriptor_end_bit = reader.pos

    index_bits = index_width * field_count
    index_bytes = (index_bits + 7) // 8
    index_start_bit = off * 8 - index_bytes * 8
    if index_width == 0 or index_start_bit < 32:
        raise ReflectionFormatError(
            "index_region",
            f"b={index_width} start={index_start_bit}",
        )

    reader.pos = index_start_bit
    indices: list[int] = []
    for _ in range(field_count):
        indices.append(reader.read_ground_uint(index_width))
    index_tail_bits = reader.read_bits(index_bytes * 8 - index_bits)

    data_end_bit = 32 + sum(widths)
    data_capacity_bits = index_start_bit - 32
    if any(width > data_capacity_bits for width in custom_widths):
        raise ReflectionFormatError(
            "width_overflow",
            f"capacity={data_capacity_bits} max_custom={max(custom_widths)}",
        )
    if data_end_bit > index_start_bit:
        raise ReflectionFormatError(
            "data_overlap",
            f"data_end={data_end_bit} index_start={index_start_bit}",
        )

    reader.pos = data_end_bit
    gap_bits = reader.read_bits(index_start_bit - data_end_bit)

    reader.pos = 32
    fields: list[ReflectionField] = []
    parts: list[str] = []
    for index, width in zip(indices, widths):
        bits = reader.read_bits(width)
        fields.append(
            ReflectionField(
                index=index,
                width=width,
                bits=bits,
                value=int(bits, 2) if bits else 0,
            )
        )
        parts.append(bits)

    return ReflectionRecord(
        off=off,
        count=count,
        field_count=field_count,
        index_width=index_width,
        widths=tuple(widths),
        indices=tuple(indices),
        fields=tuple(fields),
        bits="".join(parts),
        gap_bits=gap_bits,
        index_tail_bits=index_tail_bits,
        descriptor_end_bit=descriptor_end_bit,
        data_end_bit=data_end_bit,
        index_start_bit=index_start_bit,
    )


def read_reflection_fields(
    record: bytes | bytearray | memoryview,
) -> str:
    """Return exact field-data bits in width-table order."""

    return read_reflection_record(record).bits


def iter_fields(
    record: bytes | bytearray | memoryview,
) -> Iterable[ReflectionField]:
    """Yield parsed fields with indices, widths, bits, and exact integers."""

    yield from read_reflection_record(record).fields

def read_reflection_batch(
    batch: bytes, version: int
) -> list[tuple[int, bytes, ReflectionRecord]]:
    """Read unwrapped F02D/F0AA bytes. Keep the reference word and extension raw."""
    legacy = version in (101279, 101286)
    if not legacy and version not in (
        101163, 101196, 101201, 101233, 101345, 101356, 101359,
        101374, 101387, 101404, 101421, 101431,
    ):
        raise ReflectionFormatError("reference_version")
    if len(batch) < 2:
        raise ReflectionFormatError("batch_count")
    pos = 2
    result = []
    for _ in range(int.from_bytes(batch[:2], "little")):
        size = int.from_bytes(batch[pos:pos + 2], "little")
        pos += 2
        end = pos + size
        if size < 2 or end > len(batch):
            raise ReflectionFormatError("record_size")
        word = int.from_bytes(batch[pos:pos + 2], "little")
        pos += 2
        start = pos
        extended = bool(word & 0x400) if legacy else (word & 0x7FF) == 0x7FF
        if word != 0xFFFF and extended:
            while pos < end:
                pos += 1
                if batch[pos - 1] < 128:
                    break
            else:
                raise ReflectionFormatError("reference_end")
        result.append((word, batch[start:pos], read_reflection_record(batch[pos:end])))
        pos = end
    if pos != len(batch):
        raise ReflectionFormatError("batch_tail")
    return result

def decode_reflected_unit_ref(bits: str) -> tuple[int, int]:
    """Return (index, generation) from one complete MPlayer unit-reference field."""
    if len(bits) not in (16, 24, 32) or set(bits) - {"0", "1"}:
        raise ReflectionFormatError("unit_ref_bits")
    x = int.from_bytes(int(bits, 2).to_bytes(len(bits) // 8, "big"), "little")
    if x & 1:
        size, index, generation = 16, x >> 2, (x >> 1) & 1
    elif x & 2:
        size, index, generation = 24, (x >> 2) & 0x3FFF, (x >> 16) + 2
    else:
        size, index, generation = 32, (x >> 2) & 0xFFFFF, x >> 22
    if size != len(bits):
        raise ReflectionFormatError("unit_ref_size")
    return index, generation
