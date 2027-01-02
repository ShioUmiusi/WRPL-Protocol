#!/usr/bin/env python3
"""Synthetic tests for the WRPL reflection record reader."""

from __future__ import annotations

import unittest

from reflection import (
    ReflectionFormatError,
    iter_fields,
    read_reflection_batch,
    decode_reflected_unit_ref,
    read_reflection_fields,
    read_reflection_record,
)


STANDARD_CODES = {1: 1, 8: 2, 16: 3, 32: 4, 64: 5, 96: 6, 128: 7}


def _uleb_bytes(value: int) -> list[int]:
    out: list[int] = []
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return out


def _bits_to_bytes(bits: str) -> bytes:
    if len(bits) % 8:
        bits += "0" * (8 - len(bits) % 8)
    return bytes(int(bits[index : index + 8], 2) for index in range(0, len(bits), 8))


def _width_entry(width: int) -> str:
    code = STANDARD_CODES.get(width)
    if code is not None:
        return format(code, "03b")
    return "000" + "".join(format(byte, "08b") for byte in _uleb_bytes(width))


def _raw_uleb_width_entry(encoded: bytes) -> str:
    return "000" + "".join(format(byte, "08b") for byte in encoded)


def _ground_entry(value: int, width: int) -> str:
    parts: list[str] = []
    left = width
    while left:
        take = min(8, left)
        parts.append(format(value & ((1 << take) - 1), f"0{take}b"))
        value >>= take
        left -= take
    return "".join(parts)


def _build_record(
    widths: list[int],
    indices: list[int],
    index_width: int,
    data_bits: str,
    *,
    width_entries: dict[int, str] | None = None,
    gap_bits: str | None = None,
    index_tail_bits: str | None = None,
    gap_extra_bytes: int = 0,
) -> bytes:
    """Build a synthetic stripped record without replay data."""

    field_count = len(widths)
    if field_count != len(indices) or not (0 < field_count < 255):
        raise ValueError("invalid synthetic field count")
    if len(data_bits) != sum(widths):
        raise ValueError("data_bits length does not match widths")

    index_bits = index_width * field_count
    index_bytes = (index_bits + 7) // 8
    tail_length = index_bytes * 8 - index_bits
    if index_tail_bits is None:
        index_tail_bits = "0" * tail_length
    if len(index_tail_bits) != tail_length:
        raise ValueError("index_tail_bits length mismatch")

    data_bytes = (len(data_bits) + 7) // 8
    gap_length = data_bytes * 8 - len(data_bits) + gap_extra_bytes * 8
    if gap_bits is None:
        gap_bits = "0" * gap_length
    if len(gap_bits) != gap_length:
        raise ValueError("gap_bits length mismatch")

    off = 4 + data_bytes + gap_extra_bytes + index_bytes
    header = off.to_bytes(2, "little") + (
        (index_width << 12) | field_count
    ).to_bytes(2, "little")
    data_region = _bits_to_bytes(data_bits + gap_bits)
    index_stream = (
        "".join(_ground_entry(value, index_width) for value in indices)
        + index_tail_bits
    )
    index_region = _bits_to_bytes(index_stream)
    width_table = _bits_to_bytes(
        "".join(
            (width_entries or {}).get(position, _width_entry(width))
            for position, width in enumerate(widths)
        )
    )
    return header + data_region + index_region + width_table


def _header(off: int, count: int) -> bytes:
    return off.to_bytes(2, "little") + count.to_bytes(2, "little")


class ReflectionReaderTests(unittest.TestCase):
    def test_unaligned_widths_and_fields(self) -> None:
        data_bits = "101" + "01101" + "1" + "1100110"
        record = _build_record([3, 5, 1, 7], [5, 2, 7, 1], 3, data_bits)
        parsed = read_reflection_record(record)

        self.assertEqual(read_reflection_fields(record), data_bits)
        self.assertEqual(parsed.widths, (3, 5, 1, 7))
        self.assertEqual(parsed.indices, (5, 2, 7, 1))
        self.assertEqual([field.value for field in parsed.fields], [5, 13, 1, 102])
        self.assertEqual(parsed.descriptor_end_bit, 8 * 8 + 36)
        self.assertEqual(parsed.index_tail_bits, "0000")
        self.assertEqual([field for field in iter_fields(record)], list(parsed.fields))

    def test_64bit_values_remain_exact(self) -> None:
        value_a = 0x0020000000000001
        value_b = 0x0020000000000000
        bits_a = format(value_a, "064b")
        bits_b = format(value_b, "064b")
        record = _build_record([64, 64], [1, 2], 2, bits_a + bits_b)
        parsed = read_reflection_record(record)

        self.assertEqual(read_reflection_fields(record), bits_a + bits_b)
        self.assertEqual([field.value for field in parsed.fields], [value_a, value_b])
        self.assertNotEqual(parsed.fields[0].value, parsed.fields[1].value)
        self.assertEqual(float(value_a), float(value_b))

    def test_standard_widths_include_96_and_128_bits(self) -> None:
        widths = [1, 8, 16, 32, 64, 96, 128]
        data_bits = "".join("1" if index % 3 == 0 else "0" for index in range(sum(widths)))
        record = _build_record(widths, list(range(7)), 3, data_bits)
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.widths, tuple(widths))
        self.assertEqual(read_reflection_fields(record), data_bits)
        self.assertEqual(parsed.fields[-1].value, int(data_bits[-128:], 2))

    def test_multibyte_uleb_custom_width(self) -> None:
        data_bits = "10" * 65
        record = _build_record([130], [3], 1, data_bits)
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.widths, (130,))
        self.assertEqual(read_reflection_fields(record), data_bits)
        self.assertEqual(parsed.fields[0].value, int(data_bits, 2))

    def test_noncanonical_uleb_beyond_five_bytes_is_accepted(self) -> None:
        record = _build_record(
            [8],
            [1],
            1,
            "10100101",
            width_entries={0: _raw_uleb_width_entry(b"\x88\x80\x80\x80\x80\x00")},
        )
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.widths, (8,))
        self.assertEqual(read_reflection_fields(record), "10100101")

    def test_custom_width_overflow_is_not_data_overlap(self) -> None:
        record = _build_record(
            [8],
            [1],
            1,
            "10100101",
            width_entries={0: _raw_uleb_width_entry(b"\xff\xff\xff\xff\x7f")},
        )
        with self.assertRaises(ReflectionFormatError) as caught:
            read_reflection_record(record)

        self.assertEqual(caught.exception.code, "width_overflow")

    def test_custom_width_capacity_boundary(self) -> None:
        data_bits = "10" * 68
        exact = _build_record([136], [1], 1, data_bits)
        self.assertEqual(read_reflection_fields(exact), data_bits)

        overflow = _build_record(
            [136],
            [1],
            1,
            data_bits,
            width_entries={0: _raw_uleb_width_entry(bytes(_uleb_bytes(137)))},
        )
        with self.assertRaises(ReflectionFormatError) as caught:
            read_reflection_record(overflow)

        self.assertEqual(caught.exception.code, "width_overflow")

    def test_custom_zero_width_is_structurally_preserved(self) -> None:
        record = _build_record([0, 3], [1, 2], 2, "101")
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.widths, (0, 3))
        self.assertEqual(parsed.fields[0].bits, "")
        self.assertEqual(parsed.fields[0].value, 0)
        self.assertEqual(read_reflection_fields(record), "101")

    def test_nonzero_padding_is_retained(self) -> None:
        record = _build_record(
            [3],
            [1],
            2,
            "101",
            gap_bits="10101",
            index_tail_bits="101010",
        )
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.gap_bits, "10101")
        self.assertEqual(parsed.index_tail_bits, "101010")
        self.assertEqual(read_reflection_fields(record), "101")

    def test_index_groups_are_read_low_group_first(self) -> None:
        record = _build_record([8, 8], [0x101, 0x002], 9, "0000000100000010")
        parsed = read_reflection_record(record)
        off = int.from_bytes(record[0:2], "little")
        index_bytes = (9 * 2 + 7) // 8
        raw_index_bits = "".join(
            format(byte, "08b") for byte in record[off - index_bytes : off]
        )
        naive_indices = [
            int(raw_index_bits[:9], 2),
            int(raw_index_bits[9:18], 2),
        ]

        self.assertEqual(parsed.indices, (0x101, 0x002))
        self.assertEqual(naive_indices, [3, 4])

    def test_fifteen_bit_index_uses_two_groups(self) -> None:
        indices = [0x1234, 0x0ABC]
        record = _build_record([8, 8], indices, 15, "1010101001010101")
        parsed = read_reflection_record(record)

        self.assertEqual(parsed.indices, tuple(indices))

    def test_bytes_like_inputs_are_accepted(self) -> None:
        record = _build_record([8], [4], 1, "10100101")

        self.assertEqual(read_reflection_fields(bytearray(record)), "10100101")
        self.assertEqual(read_reflection_fields(memoryview(record)), "10100101")

    def test_non_bytes_input_is_rejected(self) -> None:
        with self.assertRaises(TypeError):
            read_reflection_record("not bytes")  # type: ignore[arg-type]

    def test_malformed_records_have_stable_error_codes(self) -> None:
        cases = [
            ("short", b"\x00\x00\x00", "short"),
            ("field_count_zero", _header(4, 0), "field_count"),
            ("field_count_255", _header(4, 255), "field_count"),
            ("table_offset_low", _header(3, (1 << 12) | 1), "table_offset"),
            ("table_offset_high", _header(99, (1 << 12) | 1), "table_offset"),
            (
                "width_table_end",
                _build_record([8], [1], 1, "10101010") + b"\x00",
                "width_table_end",
            ),
            (
                "index_region",
                _header(4, (1 << 12) | 1) + bytes([0x40]),
                "index_region",
            ),
            (
                "data_overlap",
                _header(5, (1 << 12) | 1) + bytes([0x00, 0xA0]),
                "data_overlap",
            ),
            (
                "uleb_too_long",
                _header(4, (1 << 12) | 1)
                + _bits_to_bytes("000" + "10000000" * 5),
                "uleb_too_long",
            ),
        ]

        for name, record, expected in cases:
            with self.subTest(name=name):
                with self.assertRaises(ReflectionFormatError) as caught:
                    read_reflection_record(record)
                self.assertEqual(caught.exception.code, expected)


class BatchTests(unittest.TestCase):
    def test_reflected_unit_ref(self):
        for ix in (0, 1, 16383, 16384, 1048575):
            for gen in (0, 1, 2, 257, 258, 1023):
                if ix < 16384 and gen < 2:
                    wire = (4 * ix + 2 * gen + 1).to_bytes(2, "little")
                elif ix < 16384 and gen < 258:
                    wire = (4 * ix + 2).to_bytes(2, "little") + bytes([gen - 2])
                else:
                    wire = (4 * ix + (gen << 22)).to_bytes(4, "little")
                bits = "".join(f"{b:08b}" for b in wire)
                self.assertEqual(decode_reflected_unit_ref(bits), (ix, gen))
        for bits in ("", "0" * 16, "1" * 24, "0" * 31, "x" * 16):
            with self.assertRaises(ReflectionFormatError):
                decode_reflected_unit_ref(bits)

    def test_reference_modes(self):
        body = _build_record([1], [0], 1, "1")
        for version, word, ext in [(101279, 1024, b"\x81\x52"),
                                   (101286, 1, b""), (101404, 1024, b""),
                                   (101404, 2047, b"\x82\x01"), (101404, 65535, b"")]:
            record = word.to_bytes(2, "little") + ext + body
            batch = b"\x02\x00" + 2 * (len(record).to_bytes(2, "little") + record)
            self.assertEqual(read_reflection_batch(batch, version),
                             [(word, ext, read_reflection_record(body))] * 2)

    def test_batch_bounds(self):
        for raw in (b"", bytes(3), bytes.fromhex("0100 0300 ff07 80"),
                    bytes.fromhex("0100 0800 0000")):
            with self.assertRaises(ReflectionFormatError):
                read_reflection_batch(raw, 101404)
        with self.assertRaises(ReflectionFormatError):
            read_reflection_batch(bytes(2), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
