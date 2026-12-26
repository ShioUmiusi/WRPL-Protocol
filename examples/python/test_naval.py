#!/usr/bin/env python3
"""Synthetic tests for the naval ECS snapshot reader."""

from __future__ import annotations

import io
import json
import struct
import unittest
from contextlib import redirect_stderr, redirect_stdout

from naval import (
    NavalDecodeError,
    breach_layout,
    decode_naval_event,
    main,
    water_layout,
)

WATER = 0x93A6EC2C
BREACH = 0xBA3383C0


def uleb(value: int) -> bytes:
    encoded = bytearray()
    while True:
        part = value & 0x7F
        value >>= 7
        encoded.append(part | (0x80 if value else 0))
        if not value:
            return bytes(encoded)


def f32s(values: list[float]) -> bytes:
    return b"".join(struct.pack("<f", value) for value in values)


def i32s(values: list[int]) -> bytes:
    return b"".join(struct.pack("<i", value) for value in values)


def header(event_type: int, unit_version: int = 0) -> bytes:
    return struct.pack("<IB", event_type, unit_version)


def water(
    count: int,
    values: list[float],
    version: int = 0,
    count_bytes: bytes | None = None,
) -> bytes:
    encoded = uleb(count) if count_bytes is None else count_bytes
    return header(WATER, version) + encoded + f32s(values)


def breach(
    counts: list[int],
    poses: list[float],
    identifiers: list[int],
    progress: list[float],
    version: int = 0,
    count_bytes: bytes | None = None,
) -> bytes:
    encoded = (
        b"".join(uleb(value) for value in counts)
        if count_bytes is None
        else count_bytes
    )
    return (
        header(BREACH, version)
        + encoded
        + f32s(poses)
        + i32s(identifiers)
        + f32s(progress)
    )


class NavalReaderTests(unittest.TestCase):
    def assert_decode_error(self, payload: object, code: str) -> None:
        with self.assertRaises(NavalDecodeError) as caught:
            decode_naval_event(payload)  # type: ignore[arg-type]
        self.assertEqual(caught.exception.code, code)

    def assert_layout_error(self, call: object, code: str) -> None:
        with self.assertRaises(NavalDecodeError) as caught:
            call()  # type: ignore[operator]
        self.assertEqual(caught.exception.code, code)

    def test_water_two_parts_preserves_x_then_y_order(self) -> None:
        decoded = decode_naval_event(
            water(4, [1.5, -2.25, 3.5, 4.0], version=7)
        )
        self.assertEqual(decoded["event"], "EventShipWaterNetSync")
        self.assertEqual(decoded["unit_version"], 7)
        self.assertEqual(decoded["element_count"], 4)
        self.assertEqual(decoded["part_count"], 2)
        self.assertEqual(decoded["parts"], [[1.5, 3.5], [-2.25, 4.0]])
        self.assertEqual(decoded["valid_bits"], 176)

    def test_water_empty_is_valid(self) -> None:
        decoded = decode_naval_event(water(0, []))
        self.assertEqual(decoded["element_count"], 0)
        self.assertEqual(decoded["part_count"], 0)
        self.assertEqual(decoded["parts"], [])
        self.assertEqual(decoded["valid_bits"], 48)

    def test_water_accepts_multi_byte_count(self) -> None:
        decoded = decode_naval_event(
            water(2, [0.0, -1.0], count_bytes=b"\x82\x00")
        )
        self.assertEqual(decoded["parts"], [[0.0, -1.0]])
        self.assertEqual(decoded["valid_bits"], 120)

    def test_water_preserves_full_unit_version_range(self) -> None:
        decoded = decode_naval_event(water(0, [], version=255))
        self.assertEqual(decoded["unit_version"], 255)

    def test_water_rejects_odd_element_count(self) -> None:
        self.assert_decode_error(
            water(3, [0.0, 0.0, 0.0]), "water_odd_element_count"
        )

    def test_water_rejects_trailing_bits(self) -> None:
        self.assert_decode_error(water(0, []) + b"\x00", "trailing_bits")

    def test_water_rejects_truncated_payload(self) -> None:
        self.assert_decode_error(
            header(WATER) + b"\x02" + f32s([0.0]),
            "truncated_payload",
        )

    def test_water_rejects_nonfinite_float(self) -> None:
        self.assert_decode_error(
            water(2, [float("nan"), 0.0]), "nonfinite_f32"
        )

    def test_breach_all_lists_empty_is_valid(self) -> None:
        decoded = decode_naval_event(breach([0, 0, 0], [], [], []))
        self.assertEqual(decoded["event"], "EventShipBreachesNetSync")
        self.assertEqual(decoded["list_element_counts"], [0, 0, 0])
        self.assertEqual(decoded["breach_count"], 0)
        self.assertEqual(decoded["breaches"], [])
        self.assertEqual(decoded["valid_bits"], 64)

    def test_breach_one_item_joins_fields_by_index(self) -> None:
        decoded = decode_naval_event(
            breach(
                [1, 3, 3],
                [1.0, 2.0, 3.0, 4.0],
                [10, 20, 30],
                [0.5, 0.25, -2.0],
                version=9,
            )
        )
        self.assertEqual(decoded["unit_version"], 9)
        self.assertEqual(decoded["list_element_counts"], [1, 3, 3])
        self.assertEqual(decoded["breach_count"], 1)
        self.assertEqual(
            decoded["breaches"],
            [
                {
                    "position_size": [1.0, 2.0, 3.0, 4.0],
                    "breach_id": 10,
                    "packed_part_id": 20,
                    "cover_id": 30,
                    "repair_leaked_depth": [0.5, 0.25, -2.0],
                }
            ],
        )
        self.assertEqual(decoded["valid_bits"], 384)

    def test_breach_two_items_join_by_index(self) -> None:
        decoded = decode_naval_event(
            breach(
                [2, 6, 6],
                [10.0, 11.0, 12.0, 13.0, 20.0, 21.0, 22.0, 23.0],
                [101, 102, 103, 201, 202, 203],
                [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
            )
        )
        self.assertEqual(decoded["breach_count"], 2)
        self.assertEqual(
            [item["breach_id"] for item in decoded["breaches"]],
            [101, 201],
        )
        self.assertEqual(
            decoded["breaches"][1]["repair_leaked_depth"],
            [4.0, 5.0, 6.0],
        )
        self.assertEqual(decoded["valid_bits"], 704)

    def test_breach_n64_mixed_count_widths(self) -> None:
        count = 64
        decoded = decode_naval_event(
            breach(
                [count, 3 * count, 3 * count],
                [float(index) for index in range(4 * count)],
                list(range(3 * count)),
                [float(index) for index in range(3 * count)],
                count_bytes=b"\x40\xc0\x01\xc0\x01",
            )
        )
        self.assertEqual(decoded["list_element_counts"], [64, 192, 192])
        self.assertEqual(decoded["breach_count"], 64)
        self.assertEqual(decoded["breaches"][63]["breach_id"], 189)
        self.assertEqual(decoded["valid_bits"], 20560)

    def test_breach_ids_are_signed_i32(self) -> None:
        decoded = decode_naval_event(
            breach(
                [1, 3, 3],
                [0.0, 0.0, 0.0, 0.0],
                [-1, -2147483648, 2147483647],
                [0.0, 0.0, 0.0],
            )
        )
        self.assertEqual(
            [
                decoded["breaches"][0]["breach_id"],
                decoded["breaches"][0]["packed_part_id"],
                decoded["breaches"][0]["cover_id"],
            ],
            [-1, -2147483648, 2147483647],
        )

    def test_breach_rejects_first_count_mismatch(self) -> None:
        self.assert_decode_error(
            breach([2, 3, 3], [], [], []), "breach_list_count_mismatch"
        )

    def test_breach_rejects_second_count_mismatch(self) -> None:
        self.assert_decode_error(
            breach([2, 3, 6], [], [], []), "breach_list_count_mismatch"
        )

    def test_breach_rejects_third_count_mismatch(self) -> None:
        self.assert_decode_error(
            breach([2, 6, 3], [], [], []), "breach_list_count_mismatch"
        )

    def test_breach_rejects_trailing_bits(self) -> None:
        self.assert_decode_error(
            breach([0, 0, 0], [], [], []) + b"\x00", "trailing_bits"
        )

    def test_breach_rejects_truncated_payload(self) -> None:
        self.assert_decode_error(
            breach([1, 3, 3], [0.0] * 4, [0, 0, 0], []),
            "truncated_payload",
        )

    def test_breach_rejects_nonfinite_float(self) -> None:
        self.assert_decode_error(
            breach(
                [1, 3, 3],
                [0.0, 0.0, 0.0, float("inf")],
                [0, 0, 0],
                [0.0] * 3,
            ),
            "nonfinite_f32",
        )

    def test_boolean_counts_are_rejected(self) -> None:
        self.assert_layout_error(
            lambda: water_layout(True), "water_count_not_nonnegative_int"
        )
        self.assert_layout_error(
            lambda: water_layout(False), "water_count_not_nonnegative_int"
        )
        self.assert_layout_error(
            lambda: breach_layout([True, 3, 3]),
            "breach_pos_count_not_nonnegative_int",
        )

    def test_negative_count_is_rejected(self) -> None:
        self.assert_layout_error(
            lambda: water_layout(-2), "water_count_not_nonnegative_int"
        )

    def test_breach_layout_checks_shape_and_each_count_type(self) -> None:
        self.assert_layout_error(
            lambda: breach_layout([0, 0]), "breach_requires_three_counts"
        )
        self.assert_layout_error(
            lambda: breach_layout([1, True, 3]),
            "breach_id_count_not_nonnegative_int",
        )
        self.assert_layout_error(
            lambda: breach_layout([1, 3, -3]),
            "breach_progress_count_not_nonnegative_int",
        )

    def test_unknown_event_type_is_rejected(self) -> None:
        self.assert_decode_error(header(0) + b"\x00" * 8, "unknown_event_type")

    def test_non_bytes_payload_is_rejected(self) -> None:
        self.assert_decode_error("2c eca6 930700", "payload_must_be_bytes")

    def test_overlong_compressed_count_is_rejected(self) -> None:
        self.assert_decode_error(
            header(WATER) + b"\x80" * 10,
            "compressed_integer_too_long",
        )


class NavalCommandLineTests(unittest.TestCase):
    def test_cli_decodes_hex_argument(self) -> None:
        payload = water(4, [1.5, -2.25, 3.5, 4.0], version=7)
        output = io.StringIO()
        with redirect_stdout(output):
            status = main([payload.hex(" ")])
        self.assertEqual(status, 0)
        decoded = json.loads(output.getvalue())
        self.assertEqual(decoded["parts"], [[1.5, 3.5], [-2.25, 4.0]])
        self.assertEqual(decoded["valid_bits"], 176)

    def test_cli_reports_malformed_payload(self) -> None:
        payload = header(WATER) + b"\x02" + f32s([0.0])
        error = io.StringIO()
        with redirect_stderr(error):
            status = main([payload.hex()])
        self.assertEqual(status, 2)
        self.assertIn("truncated", error.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
