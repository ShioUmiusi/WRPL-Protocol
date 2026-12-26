#!/usr/bin/env python3
"""Synthetic tests for the experimental F0AB candidate reader."""

from __future__ import annotations

import unittest

from experimental_f0ab import (
    SUPPORTED_MODE,
    F0ABError,
    parse_message,
)


class BitWriter:
    def __init__(self) -> None:
        self.bits: list[int] = []

    def write(self, value: int, width: int) -> None:
        for shift in range(width - 1, -1, -1):
            self.bits.append((value >> shift) & 1)

    def write_uleb128(self, value: int) -> None:
        while True:
            octet = value & 0x7F
            value >>= 7
            if value:
                self.write(octet | 0x80, 8)
            else:
                self.write(octet, 8)
                return

    def to_bytes(self, pad_bit: int = 0) -> bytes:
        padded = list(self.bits)
        while len(padded) % 8:
            padded.append(pad_bit)
        out = bytearray()
        for index in range(0, len(padded), 8):
            byte = 0
            for bit in padded[index : index + 8]:
                byte = (byte << 1) | bit
            out.append(byte)
        return bytes(out)


def record_bits(
    a: int,
    word: int,
    x: int | None = None,
    y: int | None = None,
    z: int = 0,
) -> BitWriter:
    writer = BitWriter()
    writer.write_uleb128(a)
    writer.write(word, 32)
    if x is not None:
        writer.write(x, 8)
    if y is not None:
        writer.write(y, 8)
    writer.write(z, 1)
    return writer


def message_from_records(
    records: list[BitWriter],
    pad_bit: int = 0,
) -> bytes:
    inner = BitWriter()
    for record in records:
        inner.bits.extend(record.bits)
    outer = BitWriter()
    outer.write_uleb128(len(inner.bits))
    return outer.to_bytes() + inner.to_bytes(pad_bit=pad_bit)


def message_from_bits(bits: list[int], pad_bit: int = 0) -> bytes:
    inner = BitWriter()
    inner.bits = list(bits)
    outer = BitWriter()
    outer.write_uleb128(len(bits))
    return outer.to_bytes() + inner.to_bytes(pad_bit=pad_bit)


class ExperimentalF0ABTests(unittest.TestCase):
    def assert_error(
        self,
        message: object,
        code: str,
        *,
        mode: str = SUPPORTED_MODE,
    ) -> F0ABError:
        with self.assertRaises(F0ABError) as caught:
            parse_message(message, mode=mode)  # type: ignore[arg-type]
        self.assertEqual(caught.exception.code, code)
        return caught.exception

    def test_short_record_preserves_raw_fields_and_padding(self) -> None:
        message = message_from_records(
            [record_bits(1, 0xA1B2C300)],
            pad_bit=1,
        )
        parsed = parse_message(message)
        self.assertEqual(parsed["bit_length"], 41)
        self.assertEqual(parsed["outer_bytes"], 1)
        self.assertEqual(parsed["byte_length"], 6)
        self.assertEqual(parsed["unused_bits"], 7)
        self.assertTrue(parsed["padding_nonzero"])
        self.assertEqual(parsed["record_count"], 1)
        self.assertEqual(parsed["short_records"], 1)
        self.assertEqual(parsed["long_records"], 0)
        self.assertEqual(
            parsed["records"],
            [
                {
                    "a": 1,
                    "a_bytes": 1,
                    "w": 0xA1B2C300,
                    "tag": 0x00,
                    "tail_bits": 0,
                    "x": -1,
                    "y": -1,
                    "z": 0,
                }
            ],
        )

    def test_short_record_with_two_byte_a(self) -> None:
        parsed = parse_message(
            message_from_records(
                [record_bits(300, 0x01020300)],
                pad_bit=1,
            )
        )
        self.assertEqual(parsed["bit_length"], 49)
        self.assertEqual(parsed["unused_bits"], 7)
        self.assertEqual(parsed["records"][0]["a"], 300)
        self.assertEqual(parsed["records"][0]["a_bytes"], 2)

    def test_long_records_at_both_tag_boundaries(self) -> None:
        cases = [
            (5, 0x11223340, 87, 1, 57),
            (432, 0x1122337F, 214, 129, 65),
        ]
        for a, word, x, y, bit_length in cases:
            with self.subTest(tag=hex(word & 0xFF)):
                parsed = parse_message(
                    message_from_records(
                        [record_bits(a, word, x, y)],
                        pad_bit=1,
                    )
                )
                self.assertEqual(parsed["bit_length"], bit_length)
                self.assertEqual(parsed["long_records"], 1)
                record = parsed["records"][0]
                self.assertEqual(record["w"], word)
                self.assertEqual(record["tag"], word & 0xFF)
                self.assertEqual(record["tail_bits"], 16)
                self.assertEqual((record["x"], record["y"]), (x, y))

    def test_mixed_tail_widths_in_one_non_byte_aligned_packet(self) -> None:
        parsed = parse_message(
            message_from_records(
                [
                    record_bits(7, 0x11223300),
                    record_bits(8, 0x11223340, 72, 129),
                ],
                pad_bit=1,
            )
        )
        self.assertEqual(parsed["bit_length"], 98)
        self.assertEqual(parsed["unused_bits"], 6)
        self.assertEqual(parsed["record_count"], 2)
        self.assertEqual(parsed["short_records"], 1)
        self.assertEqual(parsed["long_records"], 1)

    def test_multiple_records_with_two_byte_a(self) -> None:
        parsed = parse_message(
            message_from_records(
                [
                    record_bits(300, 0x01020300),
                    record_bits(301, 0x0102037F, 200, 1),
                ],
                pad_bit=1,
            )
        )
        self.assertEqual(parsed["bit_length"], 114)
        self.assertEqual(parsed["unused_bits"], 6)
        self.assertEqual(parsed["record_count"], 2)
        self.assertEqual(
            [record["a"] for record in parsed["records"]],
            [300, 301],
        )

    def test_bytes_like_inputs_are_accepted(self) -> None:
        message = message_from_records([record_bits(1, 0x11223300)])
        expected = parse_message(message)
        self.assertEqual(parse_message(bytearray(message)), expected)
        self.assertEqual(parse_message(memoryview(message)), expected)

    def test_unsupported_modes_are_rejected(self) -> None:
        message = message_from_records([record_bits(1, 0x11223300)])
        for mode in (
            "conditional",
            "fixed16",
            "always0",
            "zero_else16",
            "below64_short",
            "fitted",
            "",
        ):
            with self.subTest(mode=mode):
                error = self.assert_error(
                    message,
                    "UNSUPPORTED_MODE",
                    mode=mode,
                )
                self.assertIsNone(error.bit_offset)

    def test_unknown_tail_tags_are_rejected(self) -> None:
        for tag in (0x01, 0x3F, 0x80, 0xFF):
            with self.subTest(tag=hex(tag)):
                message = message_from_records(
                    [record_bits(1, 0x11223300 | tag)]
                )
                error = self.assert_error(message, "UNKNOWN_BRANCH")
                self.assertEqual(error.bit_offset, 40)
                self.assertEqual(error.record_index, 0)

    def test_nonzero_terminators_are_refused(self) -> None:
        cases = [
            record_bits(1, 0x11223300, z=1),
            record_bits(1, 0x11223340, 87, 1, z=1),
        ]
        for record in cases:
            with self.subTest(bits=len(record.bits)):
                message = message_from_records([record])
                error = self.assert_error(message, "NONZERO_TERMINATOR")
                self.assertEqual(error.bit_offset, len(record.bits) - 1)
                self.assertEqual(error.record_index, 0)

    def test_truncation_and_boundary_failures_are_distinct(self) -> None:
        full = record_bits(1, 0x11223340, 87, 1).bits
        cases = [
            (8, "BOUNDARY_MISMATCH", 0),
            (40, "BOUNDARY_MISMATCH", 0),
            (41, "TRUNCATED", 40),
            (55, "TRUNCATED", 48),
            (56, "TRUNCATED", 56),
        ]
        for cut, code, offset in cases:
            with self.subTest(cut=cut):
                error = self.assert_error(
                    message_from_bits(full[:cut]),
                    code,
                )
                self.assertEqual(error.bit_offset, offset)
                self.assertEqual(error.record_index, 0)

    def test_outer_length_must_match_exactly(self) -> None:
        message = message_from_records([record_bits(1, 0x11223300)])
        self.assert_error(message[:-1], "OUTER_LENGTH_MISMATCH")
        self.assert_error(message + b"\x00", "OUTER_LENGTH_MISMATCH")

    def test_noncanonical_uleb_is_rejected(self) -> None:
        inner = BitWriter()
        inner.write(0x81, 8)
        inner.write(0x00, 8)
        inner.write(0x11223300, 32)
        inner.write(0, 1)
        outer = BitWriter()
        outer.write_uleb128(len(inner.bits))
        error = self.assert_error(
            outer.to_bytes() + inner.to_bytes(),
            "NON_CANONICAL_ULEB",
        )
        self.assertEqual(error.bit_offset, 0)
        self.assertEqual(error.record_index, 0)

        self.assert_error(
            b"\xC1\x00" + bytes(7),
            "NON_CANONICAL_ULEB",
        )

    def test_uleb_overflow_is_rejected(self) -> None:
        self.assert_error(
            b"\x80" * 10 + b"\x01",
            "ULEB_OVERFLOW",
        )

    def test_trailing_bits_after_record_are_rejected(self) -> None:
        record = record_bits(1, 0x11223300)
        error = self.assert_error(
            message_from_bits(record.bits + [0]),
            "BOUNDARY_MISMATCH",
        )
        self.assertEqual(error.bit_offset, 41)
        self.assertEqual(error.record_index, 1)

    def test_non_bytes_like_input_is_rejected(self) -> None:
        for value in (None, "00", 0, [0]):
            with self.subTest(value=value):
                self.assert_error(value, "INVALID_TYPE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
