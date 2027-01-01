#!/usr/bin/env python3
"""Dependency-free reader for the D047 engine-slot array body."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Sequence

__all__ = ["D047DecodeError", "decode_d047_slots", "decode_d047_stream", "main"]


class D047DecodeError(ValueError):
    """A malformed D047 slot-array body."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code


def decode_d047_stream(body: bytes | bytearray | memoryview) -> dict[str, Any]:
    """Read the MPI bit length and all whole little-endian engine slots."""
    if not isinstance(body, (bytes, bytearray, memoryview)):
        raise D047DecodeError("type", "expected bytes")
    data = bytes(body)
    bits = 0
    for i in range(5):
        if i >= len(data):
            raise D047DecodeError("prefix", "truncated bit length")
        octet = data[i]
        bits |= (octet & 127) << (7 * i)
        if not octet & 128:
            break
    else:
        raise D047DecodeError("prefix", "unterminated bit length")
    start = i + 1
    if bits > 0xffffffff or bits % 16:
        raise D047DecodeError("width", "expected whole 16-bit slots")
    if start + bits // 8 != len(data):
        raise D047DecodeError("length", "slot array length mismatch")
    values = tuple(int.from_bytes(data[j:j+2], "little")
                   for j in range(start, len(data), 2))
    return {"bit_length": bits, "prefix_bytes": start,
            "slot_count": len(values), "slot_raw_values": values}


def decode_d047_slots(body: bytes | bytearray | memoryview) -> dict[str, Any]:
    """Decode the bytes immediately after the D047 identifier.

    Legacy single-byte interpretation only. Prefer decode_d047_stream. The
    header's high nibble is the slot count. Its low nibble is preserved
    verbatim because its meaning is unknown. Slot values are returned as raw
    unsigned little-endian 16-bit integers without semantic interpretation.
    """

    if not isinstance(body, (bytes, bytearray, memoryview)):
        raise D047DecodeError(
            "type", "body must be bytes, bytearray, or memoryview"
        )
    data = bytes(body)
    if not data:
        raise D047DecodeError("empty", "D047 body is empty")

    header = data[0]
    count = header >> 4
    low_nibble = header & 0x0F
    expected = 1 + 2 * count
    actual = len(data)
    if actual != expected:
        code = "truncated" if actual < expected else "trailing_bytes"
        raise D047DecodeError(
            code,
            f"header count {count} requires {expected} bytes; received {actual}",
        )

    values = tuple(
        int.from_bytes(
            data[1 + 2 * index : 3 + 2 * index], "little", signed=False
        )
        for index in range(count)
    )
    return {
        "slot_count": count,
        "slot_raw_values": values,
        "low_nibble": low_nibble,
        "low_nibble_meaning": "unknown",
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "body",
        nargs="?",
        help=(
            "hex bytes starting with the bit length immediately after the "
            "D047 identifier; omit to read them from standard input"
        ),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line reader and return a process exit status."""

    args = _build_parser().parse_args(argv)
    text = args.body if args.body is not None else sys.stdin.read()
    try:
        raw = bytes.fromhex(text)
        decoded = decode_d047_stream(raw)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(decoded, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
