#!/usr/bin/env python3
"""Dependency-free reader for naval ECS snapshot payloads."""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from typing import Any, Sequence

__all__ = [
    "NavalDecodeError",
    "breach_layout",
    "decode_naval_event",
    "main",
    "water_layout",
]

_WATER_EVENT = 0x93A6EC2C
_BREACH_EVENT = 0xBA3383C0


class NavalDecodeError(ValueError):
    """A malformed naval snapshot payload or invalid list layout."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code


def _checked_count(value: object, label: str) -> int:
    if type(value) is not int or value < 0:
        raise NavalDecodeError(
            f"{label}_not_nonnegative_int",
            f"{label} must be a non-negative int",
        )
    return value


def water_layout(count: int) -> int:
    """Return the part count for a flooding element count."""

    count = _checked_count(count, "water_count")
    if count & 1:
        raise NavalDecodeError(
            "water_odd_element_count",
            "flooding element count must be even",
        )
    return count // 2


def breach_layout(counts: Sequence[int]) -> int:
    """Validate breach list counts and return the breach count."""

    if not isinstance(counts, (list, tuple)) or len(counts) != 3:
        raise NavalDecodeError(
            "breach_requires_three_counts",
            "breach layout requires three list counts",
        )
    breach_count = _checked_count(counts[0], "breach_pos_count")
    _checked_count(counts[1], "breach_id_count")
    _checked_count(counts[2], "breach_progress_count")
    if tuple(counts) != (
        breach_count,
        3 * breach_count,
        3 * breach_count,
    ):
        raise NavalDecodeError(
            "breach_list_count_mismatch",
            "breach counts must be N, 3N, 3N",
        )
    return breach_count


class _Bits:
    """MSB-first bit reader whose fixed-width scalars are little-endian."""

    def __init__(self, payload: bytes | bytearray | memoryview) -> None:
        if not isinstance(payload, (bytes, bytearray, memoryview)):
            raise NavalDecodeError(
                "payload_must_be_bytes",
                "payload must be bytes, bytearray, or memoryview",
            )
        self.data = bytes(payload)
        self.pos = 0
        self.limit = len(self.data) * 8

    def take(self, width: int) -> int:
        if width < 0 or self.pos + width > self.limit:
            raise NavalDecodeError(
                "truncated_payload",
                f"payload is truncated at bit {self.pos}",
            )
        value = 0
        for _ in range(width):
            at = self.pos
            byte = self.data[at >> 3]
            value = (value << 1) | ((byte >> (7 - (at & 7))) & 1)
            self.pos += 1
        return value

    def compressed(self) -> int:
        value = 0
        for group in range(10):
            part = self.take(8)
            value |= (part & 0x7F) << (7 * group)
            if not part & 0x80:
                return value
        raise NavalDecodeError(
            "compressed_integer_too_long",
            "compressed count exceeds ten bytes",
        )

    def fixed_le(self, size: int) -> bytes:
        return bytes(self.take(8) for _ in range(size))

    def f32(self) -> float:
        value = struct.unpack("<f", self.fixed_le(4))[0]
        if not math.isfinite(value):
            raise NavalDecodeError(
                "nonfinite_f32",
                "floating-point fields must be finite",
            )
        return value

    def i32(self) -> int:
        return struct.unpack("<i", self.fixed_le(4))[0]

    def finish(self) -> None:
        if self.pos != self.limit:
            raise NavalDecodeError(
                "trailing_bits",
                f"{self.limit - self.pos} trailing bits remain",
            )


def decode_naval_event(
    payload: bytes | bytearray | memoryview,
) -> dict[str, Any]:
    """Decode one complete, decompressed naval event valid-bit payload."""

    reader = _Bits(payload)
    event_type = struct.unpack("<I", reader.fixed_le(4))[0]
    unit_version = reader.take(8)

    if event_type == _WATER_EVENT:
        count = reader.compressed()
        part_count = water_layout(count)
        if reader.limit - reader.pos < count * 32:
            raise NavalDecodeError(
                "truncated_payload",
                "payload ends before all flooding elements",
            )
        values = [reader.f32() for _ in range(count)]
        result: dict[str, Any] = {
            "event": "EventShipWaterNetSync",
            "unit_version": unit_version,
            "element_count": count,
            "part_count": part_count,
            "parts": [
                [values[index], values[part_count + index]]
                for index in range(part_count)
            ],
        }
    elif event_type == _BREACH_EVENT:
        counts = [reader.compressed() for _ in range(3)]
        breach_count = breach_layout(counts)
        if reader.limit - reader.pos < breach_count * 320:
            raise NavalDecodeError(
                "truncated_payload",
                "payload ends before all breach fields",
            )
        positions = [
            [reader.f32() for _ in range(4)] for _ in range(breach_count)
        ]
        identifiers = [
            [reader.i32() for _ in range(3)] for _ in range(breach_count)
        ]
        progress = [
            [reader.f32() for _ in range(3)] for _ in range(breach_count)
        ]
        result = {
            "event": "EventShipBreachesNetSync",
            "unit_version": unit_version,
            "list_element_counts": counts,
            "breach_count": breach_count,
            "breaches": [
                {
                    "position_size": positions[index],
                    "breach_id": identifiers[index][0],
                    "packed_part_id": identifiers[index][1],
                    "cover_id": identifiers[index][2],
                    "repair_leaked_depth": progress[index],
                }
                for index in range(breach_count)
            ],
        }
    else:
        raise NavalDecodeError(
            "unknown_event_type",
            f"unsupported event type 0x{event_type:08X}",
        )

    reader.finish()
    result["valid_bits"] = reader.pos
    return result


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "payload",
        nargs="?",
        help=(
            "hex bytes of a decompressed naval event payload, including "
            "eventType and unitVersion; omit to read standard input"
        ),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line reader and return a process exit status."""

    args = _build_parser().parse_args(argv)
    text = args.payload if args.payload is not None else sys.stdin.read()
    try:
        decoded = decode_naval_event(bytes.fromhex(text))
    except NavalDecodeError as exc:
        print(f"error: {exc.code}: {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(decoded, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
