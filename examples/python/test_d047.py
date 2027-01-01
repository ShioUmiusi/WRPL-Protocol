#!/usr/bin/env python3
"""Synthetic tests for the D047 slot-array reader."""

from __future__ import annotations

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout

from d047 import decode_d047_stream, D047DecodeError, decode_d047_slots, main


class DecodeD047Tests(unittest.TestCase):
    def test_stream_length(self):
        for n, prefix in [(0, "00"), (2, "20"), (7, "70"), (8, "8001"), (16, "8002")]:
            raw = bytes.fromhex(prefix) + bytes.fromhex("0900") * n
            self.assertEqual(decode_d047_stream(raw)["slot_raw_values"], (9,) * n)
        for b in (b"", bytes([128]), bytes([1, 0]), bytes([16, 0]), bytes(2)):
            with self.assertRaises(D047DecodeError):
                decode_d047_stream(b)

    def test_two_slots_little_endian(self) -> None:
        decoded = decode_d047_slots(bytes.fromhex("20 39 05 00 00"))
        self.assertEqual(decoded["slot_count"], 2)
        self.assertEqual(decoded["slot_raw_values"], (1337, 0))
        self.assertEqual(decoded["low_nibble"], 0)
        self.assertEqual(decoded["low_nibble_meaning"], "unknown")

    def test_nonzero_low_nibble_is_preserved(self) -> None:
        decoded = decode_d047_slots(
            bytes.fromhex("3A FF FF 34 12 00 80")
        )
        self.assertEqual(decoded["slot_count"], 3)
        self.assertEqual(
            decoded["slot_raw_values"], (65535, 4660, 32768)
        )
        self.assertEqual(decoded["low_nibble"], 0x0A)
        self.assertEqual(decoded["low_nibble_meaning"], "unknown")

    def test_header_bounds_are_structural(self) -> None:
        empty_array = decode_d047_slots(bytes([0x0F]))
        self.assertEqual(empty_array["slot_count"], 0)
        self.assertEqual(empty_array["slot_raw_values"], ())
        self.assertEqual(empty_array["low_nibble"], 0x0F)

        max_array = decode_d047_slots(bytes([0xF0]) + bytes(30))
        self.assertEqual(max_array["slot_count"], 15)
        self.assertEqual(max_array["slot_raw_values"], (0,) * 15)
        self.assertEqual(max_array["low_nibble"], 0)

    def test_bytearray_and_memoryview_are_accepted(self) -> None:
        body = bytearray.fromhex("10 2A 00")
        self.assertEqual(
            decode_d047_slots(body)["slot_raw_values"], (42,)
        )
        self.assertEqual(
            decode_d047_slots(memoryview(body))["slot_raw_values"], (42,)
        )

    def assert_decode_error(
        self, body: object, expected_code: str
    ) -> None:
        with self.assertRaises(D047DecodeError) as caught:
            decode_d047_slots(body)  # type: ignore[arg-type]
        self.assertEqual(caught.exception.code, expected_code)

    def test_failures_are_explicit(self) -> None:
        self.assert_decode_error(b"", "empty")
        self.assert_decode_error(bytes.fromhex("20 01 00 02"), "truncated")
        self.assert_decode_error(
            bytes.fromhex("20 01 00 00 00 00"), "trailing_bytes"
        )
        self.assert_decode_error("10", "type")


class CommandLineTests(unittest.TestCase):
    def test_cli_decodes_hex_argument(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            status = main(["20 39 05 00 00"])
        self.assertEqual(status, 0)
        self.assertEqual(
            json.loads(output.getvalue()),
            {
                "slot_count": 2,
                "slot_raw_values": [1337, 0],
                "bit_length": 32,
                "prefix_bytes": 1,
            },
        )

    def test_cli_reports_malformed_body(self) -> None:
        error = io.StringIO()
        with redirect_stderr(error):
            status = main(["20 01 00"])
        self.assertEqual(status, 2)
        self.assertIn("length mismatch", error.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
