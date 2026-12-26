#!/usr/bin/env python3
"""Synthetic tests for the 0x68E53F5D ammunition snapshot reader."""

from __future__ import annotations

import struct
import unittest
from typing import Any

from ammo import AmmoDecodeError, EVENT_HASH, MAX_ITEMS, decode_event


def encode_uleb128(value: int) -> bytes:
    if value < 0:
        raise ValueError("unsigned value required")
    result = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            byte |= 0x80
        result.append(byte)
        if not value:
            return bytes(result)


def encode_svarint32(value: int) -> bytes:
    if not -(1 << 31) <= value <= (1 << 31) - 1:
        raise ValueError("signed 32-bit value required")
    return encode_uleb128(((value << 1) ^ (value >> 31)) & 0xFFFFFFFF)


def pack_bits(bits: list[int]) -> bytes:
    padded = bits + [0] * ((-len(bits)) % 8)
    return bytes(
        sum(padded[offset + bit] << (7 - bit) for bit in range(8))
        for offset in range(0, len(padded), 8)
    )


def byte_bits(data: bytes) -> list[tuple[int, int]]:
    return [
        ((byte >> shift) & 1, 1)
        for byte in data
        for shift in range(7, -1, -1)
    ]


class BitBuilder:
    def __init__(self) -> None:
        self.bits: list[int] = []

    def write(self, value: int, width: int) -> None:
        if value < 0 or value >= (1 << width):
            raise ValueError("value does not fit")
        self.bits.extend(
            (value >> shift) & 1 for shift in range(width - 1, -1, -1)
        )

    def write_bool(self, value: bool) -> None:
        self.write(int(value), 1)

    def write_bytes(self, data: bytes) -> None:
        for byte in data:
            self.write(byte, 8)

    def write_f32le(self, value: float) -> None:
        self.write_bytes(struct.pack("<f", value))

    def write_svarint32(self, value: int) -> None:
        self.write_bytes(encode_svarint32(value))


def make_event(
    racks: tuple[tuple[bool, float], ...] = (),
    slots: tuple[tuple[Any, ...], ...] = (),
    *,
    raw_counts: tuple[int, int] | None = None,
    extra_inner: tuple[tuple[int, int], ...] = (),
    outer_tail: tuple[int, ...] = (),
    event_hash: int = EVENT_HASH,
    declared_inner_bits: int | None = None,
) -> tuple[bytes, int]:
    writer = BitBuilder()
    rack_count, slot_count = (
        raw_counts if raw_counts is not None else (len(racks), len(slots))
    )
    writer.write_svarint32(rack_count)
    for replenishing, seconds in racks:
        writer.write_bool(replenishing)
        if replenishing:
            writer.write_f32le(seconds)
    writer.write_svarint32(slot_count)
    for slot in slots:
        kind, *values = slot
        if kind == "empty":
            writer.write_bool(True)
        elif kind == "full":
            writer.write_bool(False)
            writer.write(values[0], 8)
            writer.write_bool(True)
        elif kind == "partial":
            writer.write_bool(False)
            writer.write(values[0], 8)
            writer.write_bool(False)
            writer.write_svarint32(values[1])
        elif kind == "raw":
            payload = values[0]
            if isinstance(payload, bytes):
                writer.write_bytes(payload)
            else:
                for value, width in payload:
                    writer.write(value, width)
        else:
            raise ValueError(f"unknown slot kind: {kind}")
    for value, width in extra_inner:
        writer.write(value, width)

    inner_bits = (
        len(writer.bits)
        if declared_inner_bits is None
        else declared_inner_bits
    )
    prefix = event_hash.to_bytes(4, "little") + encode_uleb128(inner_bits)
    all_bits = writer.bits + list(outer_tail)
    return prefix + pack_bits(all_bits), len(prefix) * 8 + len(all_bits)


class AmmoDecoderTests(unittest.TestCase):
    def assert_decode_error(
        self,
        code: str,
        call: Any,
        detail: str | None = None,
    ) -> None:
        with self.assertRaises(AmmoDecodeError) as caught:
            call()
        self.assertEqual(caught.exception.code, code)
        if detail is not None:
            self.assertEqual(caught.exception.detail, detail)

    def test_exact_synthetic_payload_and_zigzag(self) -> None:
        self.assertEqual(encode_svarint32(1), b"\x02")
        self.assertEqual(encode_svarint32(-1), b"\x01")
        payload = bytes.fromhex("5d 3f e5 68 22 00 02 03 86 80")
        snapshot = decode_event(payload)
        self.assertEqual(snapshot["racks"], [])
        self.assertEqual(
            snapshot["slots"],
            [
                {
                    "ordinal": 0,
                    "ammo_index": 7,
                    "is_full": False,
                    "state": "partial",
                    "rounds": 13,
                }
            ],
        )
        self.assertEqual(snapshot["inner_bits"], 34)
        self.assertEqual(snapshot["outer_tail_bits"], 6)
        self.assertFalse(snapshot["outer_tail_nonzero"])
        self.assertEqual(snapshot["warnings"], [])

    def test_racks_f32_and_zigzag_counts(self) -> None:
        data, outer_bits = make_event(
            racks=((True, 1.5), (False, 0.0)),
            slots=(("partial", 7, 13),),
        )
        snapshot = decode_event(data, {0: 20}, outer_bits=outer_bits)
        self.assertEqual(len(snapshot["racks"]), 2)
        self.assertTrue(snapshot["racks"][0]["is_replenishing"])
        self.assertAlmostEqual(snapshot["racks"][0]["remaining_time"], 1.5)
        self.assertEqual(
            snapshot["racks"][1], {"is_replenishing": False}
        )
        self.assertEqual(snapshot["slots"][0]["rounds"], 13)

    def test_negative_counts_fail(self) -> None:
        bad_racks, bits = make_event(raw_counts=(-1, 0))
        self.assert_decode_error(
            "negative_count",
            lambda: decode_event(bad_racks, outer_bits=bits),
            "racks",
        )
        bad_slots, bits = make_event(raw_counts=(0, -1))
        self.assert_decode_error(
            "negative_count",
            lambda: decode_event(bad_slots, outer_bits=bits),
            "slots",
        )
        bad_rounds, bits = make_event(
            slots=(
                (
                    "raw",
                    [(0, 1), (5, 8), (0, 1)]
                    + byte_bits(encode_svarint32(-1)),
                ),
            ),
            raw_counts=(0, 1),
        )
        self.assert_decode_error(
            "negative_count",
            lambda: decode_event(bad_rounds, outer_bits=bits),
            "rounds_slot_0",
        )

    def test_signed_varint32_boundaries_and_overflow(self) -> None:
        largest, bits = make_event(
            slots=(("partial", 1, (1 << 31) - 1),),
            raw_counts=(0, 1),
        )
        snapshot = decode_event(largest, outer_bits=bits)
        self.assertEqual(snapshot["slots"][0]["rounds"], (1 << 31) - 1)

        smallest, bits = make_event(
            slots=(("partial", 1, -(1 << 31)),),
            raw_counts=(0, 1),
        )
        self.assert_decode_error(
            "negative_count",
            lambda: decode_event(smallest, outer_bits=bits),
            "rounds_slot_0",
        )

        overflow_inner = encode_uleb128(1 << 32)
        overflow = (
            EVENT_HASH.to_bytes(4, "little")
            + encode_uleb128(len(overflow_inner) * 8)
            + overflow_inner
        )
        self.assert_decode_error(
            "varint_overflow",
            lambda: decode_event(overflow),
            "signed_32bit",
        )

    def test_empty_full_partial_and_missing_config(self) -> None:
        data, bits = make_event(
            racks=((False, 0.0),),
            slots=(("empty",), ("full", 3), ("partial", 4, 2)),
        )
        resolved = decode_event(data, {1: 35}, outer_bits=bits)
        self.assertEqual(
            [slot["state"] for slot in resolved["slots"]],
            ["empty", "full", "partial"],
        )
        self.assertEqual(
            [slot["rounds"] for slot in resolved["slots"]],
            [0, 35, 2],
        )

        absent = decode_event(data, outer_bits=bits)
        missing = absent["slots"][1]
        self.assertEqual(missing["state"], "missing_config")
        self.assertEqual(missing["reason"], "config_absent")
        self.assertTrue(missing["is_full"])
        self.assertIsNone(missing["rounds"])

        omitted = decode_event(data, {0: 99}, outer_bits=bits)
        self.assertEqual(
            omitted["slots"][1]["reason"], "slot_capacity_absent"
        )

    def test_config_validation_and_partial_rounds(self) -> None:
        full, bits = make_event(
            slots=(("full", 1),), raw_counts=(0, 1)
        )
        for capacity in (0, -1, True, "35", 3.5):
            with self.subTest(capacity=capacity):
                self.assert_decode_error(
                    "invalid_config",
                    lambda capacity=capacity: decode_event(
                        full, {0: capacity}, outer_bits=bits
                    ),
                    "slot_0",
                )

        overflow, bits = make_event(
            slots=(("partial", 1, 6),), raw_counts=(0, 1)
        )
        self.assert_decode_error(
            "rounds_exceed_capacity",
            lambda: decode_event(overflow, {0: 5}, outer_bits=bits),
            "slot_0",
        )

        equal, bits = make_event(
            slots=(("partial", 1, 5),), raw_counts=(0, 1)
        )
        snapshot = decode_event(equal, {0: 5}, outer_bits=bits)
        self.assertEqual(snapshot["slots"][0]["state"], "partial")
        self.assertEqual(snapshot["slots"][0]["rounds"], 5)

        zero, bits = make_event(
            slots=(("partial", 0, 0),), raw_counts=(0, 1)
        )
        snapshot = decode_event(zero, {0: 5}, outer_bits=bits)
        self.assertEqual(snapshot["slots"][0]["state"], "partial")
        self.assertEqual(snapshot["slots"][0]["rounds"], 0)

        with self.assertRaises(TypeError):
            decode_event(full, [35], outer_bits=bits)

    def test_count_guards(self) -> None:
        too_many_racks, bits = make_event(
            raw_counts=(MAX_ITEMS + 1, 0)
        )
        self.assert_decode_error(
            "count_limit",
            lambda: decode_event(too_many_racks, outer_bits=bits),
            "racks",
        )
        too_many_slots, bits = make_event(
            raw_counts=(0, MAX_ITEMS + 1)
        )
        self.assert_decode_error(
            "count_limit",
            lambda: decode_event(too_many_slots, outer_bits=bits),
            "slots",
        )

    def test_inner_tail_is_hard_failure(self) -> None:
        data, bits = make_event(
            raw_counts=(0, 0), extra_inner=((1, 3),)
        )
        self.assert_decode_error(
            "inner_tail",
            lambda: decode_event(data, outer_bits=bits),
            "3",
        )

    def test_outer_tail_zero_nonzero_and_limit(self) -> None:
        zero, bits = make_event(
            raw_counts=(0, 0), outer_tail=(0, 0, 0)
        )
        snapshot = decode_event(zero, outer_bits=bits)
        self.assertEqual(snapshot["outer_tail_bits"], 3)
        self.assertFalse(snapshot["outer_tail_nonzero"])
        self.assertEqual(snapshot["warnings"], [])

        nonzero, bits = make_event(
            raw_counts=(0, 0), outer_tail=(1, 0, 1)
        )
        snapshot = decode_event(nonzero, outer_bits=bits)
        self.assertEqual(snapshot["outer_tail_bits"], 3)
        self.assertTrue(snapshot["outer_tail_nonzero"])
        self.assertEqual(
            snapshot["warnings"], ["nonzero_outer_tail_3"]
        )

        too_long, bits = make_event(
            raw_counts=(0, 0), outer_tail=(0,) * 8
        )
        self.assert_decode_error(
            "outer_tail_too_long",
            lambda: decode_event(too_long, outer_bits=bits),
            "8",
        )

    def test_default_byte_padding_up_to_seven_bits(self) -> None:
        payload = bytes.fromhex("5d 3f e5 68 11 00 02 80")
        snapshot = decode_event(payload)
        self.assertEqual(snapshot["outer_tail_bits"], 7)
        self.assertFalse(snapshot["outer_tail_nonzero"])
        self.assertEqual(
            snapshot["slots"],
            [{"ordinal": 0, "state": "empty", "rounds": 0}],
        )

    def test_hash_eof_overrun_and_varint_errors(self) -> None:
        wrong, bits = make_event(
            raw_counts=(0, 0), event_hash=0x12345678
        )
        self.assert_decode_error(
            "hash_mismatch",
            lambda: decode_event(wrong, outer_bits=bits),
        )

        empty_inner = EVENT_HASH.to_bytes(4, "little") + b"\x00"
        self.assert_decode_error(
            "eof", lambda: decode_event(empty_inner)
        )

        overrun = (
            EVENT_HASH.to_bytes(4, "little")
            + encode_uleb128(9)
            + b"\x00"
        )
        self.assert_decode_error(
            "substream_overrun", lambda: decode_event(overrun)
        )

        too_long = (
            EVENT_HASH.to_bytes(4, "little")
            + encode_uleb128(88)
            + b"\x80" * 10
            + b"\x00"
        )
        self.assert_decode_error(
            "varint_too_long", lambda: decode_event(too_long)
        )

        outer_overflow = EVENT_HASH.to_bytes(4, "little") + b"\xff" * 8
        self.assert_decode_error(
            "varint_overflow",
            lambda: decode_event(outer_overflow),
            "unsigned",
        )

    def test_input_types_and_outer_bounds(self) -> None:
        payload = bytes.fromhex("5d 3f e5 68 11 00 02 80")
        for value in (bytearray(payload), memoryview(payload)):
            with self.subTest(kind=type(value).__name__):
                snapshot = decode_event(value)
                self.assertEqual(snapshot["slots"][0]["state"], "empty")

        for value in ("text", [0], None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    decode_event(value)  # type: ignore[arg-type]

        with self.assertRaises(TypeError):
            decode_event(memoryview(payload + b"\x00")[::2])
        for bits in (-1, len(payload) * 8 + 1):
            with self.subTest(bits=bits):
                self.assert_decode_error(
                    "invalid_outer_bounds",
                    lambda bits=bits: decode_event(payload, outer_bits=bits),
                )
        for bits in (True, 1.5, "64"):
            with self.subTest(bits=bits):
                with self.assertRaises(TypeError):
                    decode_event(payload, outer_bits=bits)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main(verbosity=2)
