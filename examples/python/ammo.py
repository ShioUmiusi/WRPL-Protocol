"""Dependency-free reader for the 0x68E53F5D ammunition snapshot substream."""

from __future__ import annotations

import struct
from collections.abc import Mapping
from typing import Any

__all__ = ["AmmoDecodeError", "EVENT_HASH", "MAX_ITEMS", "decode_event"]

EVENT_HASH = 0x68E53F5D
MAX_ITEMS = 100_000
MAX_SAFE_INTEGER = (1 << 53) - 1


class AmmoDecodeError(ValueError):
    """Malformed ammunition snapshot input."""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(code if not detail else f"{code}: {detail}")
        self.code = code
        self.detail = detail


def _as_bytes(value: Any) -> bytes:
    if not isinstance(value, (bytes, bytearray, memoryview)):
        raise TypeError("data must be bytes-like")
    if isinstance(value, bytes):
        return value
    try:
        return memoryview(value).cast("B").tobytes()
    except (TypeError, ValueError) as exc:
        raise TypeError("data must be a contiguous byte buffer") from exc


class _BitReader:
    def __init__(
        self, data: bytes, start_bit: int = 0, end_bit: int | None = None
    ) -> None:
        self.data = data
        self.pos = start_bit
        self.end = len(data) * 8 if end_bit is None else end_bit

    def remaining(self) -> int:
        return self.end - self.pos

    def read_bits(self, width: int) -> int:
        if width < 0 or width > self.remaining():
            raise AmmoDecodeError("eof")
        value = 0
        for _ in range(width):
            byte = self.data[self.pos >> 3]
            value = (value << 1) | ((byte >> (7 - (self.pos & 7))) & 1)
            self.pos += 1
        return value

    def read_bool(self) -> bool:
        return bool(self.read_bits(1))

    def read_u8(self) -> int:
        return self.read_bits(8)

    def read_f32le(self) -> float:
        raw = bytes(self.read_bits(8) for _ in range(4))
        return struct.unpack("<f", raw)[0]

    def read_uleb128(self) -> int:
        value = 0
        for index in range(10):
            byte = self.read_u8()
            value |= (byte & 0x7F) << (7 * index)
            if value > MAX_SAFE_INTEGER:
                raise AmmoDecodeError("varint_overflow", "unsigned")
            if not byte & 0x80:
                return value
        raise AmmoDecodeError("varint_too_long")

    def read_svarint32(self) -> int:
        unsigned = self.read_uleb128()
        if unsigned > 0xFFFFFFFF:
            raise AmmoDecodeError("varint_overflow", "signed_32bit")
        return (unsigned >> 1) ^ -(unsigned & 1)


def _read_count(inner: _BitReader, label: str) -> int:
    count = inner.read_svarint32()
    if count < 0:
        raise AmmoDecodeError("negative_count", label)
    if count > MAX_ITEMS:
        raise AmmoDecodeError("count_limit", label)
    return count


def _capacity_for(
    capacities: Mapping[int, int] | None, slot_ordinal: int
) -> tuple[int | None, str | None]:
    if capacities is None:
        return None, "config_absent"
    if slot_ordinal not in capacities:
        return None, "slot_capacity_absent"
    capacity = capacities[slot_ordinal]
    if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
        raise AmmoDecodeError("invalid_config", f"slot_{slot_ordinal}")
    return capacity, None


def _read_substream(
    inner: _BitReader, capacities: Mapping[int, int] | None
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rack_count = _read_count(inner, "racks")
    racks: list[dict[str, Any]] = []
    for _ in range(rack_count):
        replenishing = inner.read_bool()
        rack: dict[str, Any] = {"is_replenishing": replenishing}
        if replenishing:
            rack["remaining_time"] = inner.read_f32le()
        racks.append(rack)

    slot_count = _read_count(inner, "slots")
    slots: list[dict[str, Any]] = []
    for ordinal in range(slot_count):
        if inner.read_bool():
            slots.append({"ordinal": ordinal, "state": "empty", "rounds": 0})
            continue

        ammo_index = inner.read_u8()
        is_full = inner.read_bool()
        if is_full:
            capacity, missing_reason = _capacity_for(capacities, ordinal)
            if capacity is None:
                slots.append(
                    {
                        "ordinal": ordinal,
                        "ammo_index": ammo_index,
                        "is_full": True,
                        "state": "missing_config",
                        "reason": missing_reason,
                        "rounds": None,
                    }
                )
            else:
                slots.append(
                    {
                        "ordinal": ordinal,
                        "ammo_index": ammo_index,
                        "is_full": True,
                        "state": "full",
                        "rounds": capacity,
                    }
                )
            continue

        rounds = inner.read_svarint32()
        if rounds < 0:
            raise AmmoDecodeError("negative_count", f"rounds_slot_{ordinal}")
        if capacities is not None and ordinal in capacities:
            capacity, _ = _capacity_for(capacities, ordinal)
            if capacity is not None and rounds > capacity:
                raise AmmoDecodeError(
                    "rounds_exceed_capacity", f"slot_{ordinal}"
                )
        slots.append(
            {
                "ordinal": ordinal,
                "ammo_index": ammo_index,
                "is_full": False,
                "state": "partial",
                "rounds": rounds,
            }
        )

    return racks, slots


def decode_event(
    data: bytes | bytearray | memoryview,
    capacities: Mapping[int, int] | None = None,
    *,
    outer_bits: int | None = None,
) -> dict[str, Any]:
    """Decode one 0x68E53F5D event payload.

    ``capacities`` maps slot ordinals to known positive full-slot capacities.
    ``outer_bits`` limits the enclosing event when it is shorter than the
    supplied byte buffer. Malformed input raises :class:`AmmoDecodeError`.
    """

    raw = _as_bytes(data)
    if capacities is not None and not isinstance(capacities, Mapping):
        raise TypeError("capacities must be a mapping or None")

    available_bits = len(raw) * 8
    if outer_bits is None:
        outer_bits = available_bits
    elif isinstance(outer_bits, bool) or not isinstance(outer_bits, int):
        raise TypeError("outer_bits must be an integer or None")
    if not 0 <= outer_bits <= available_bits:
        raise AmmoDecodeError("invalid_outer_bounds")

    outer = _BitReader(raw, 0, outer_bits)
    event_hash = int.from_bytes(
        bytes(outer.read_bits(8) for _ in range(4)), "little"
    )
    if event_hash != EVENT_HASH:
        raise AmmoDecodeError("hash_mismatch", f"0x{event_hash:08X}")

    valid_inner_bits = outer.read_uleb128()
    inner_start = outer.pos
    inner_end = inner_start + valid_inner_bits
    if inner_end > outer.end:
        raise AmmoDecodeError("substream_overrun")

    outer_tail_bits = outer.end - inner_end
    if outer_tail_bits > 7:
        raise AmmoDecodeError("outer_tail_too_long", str(outer_tail_bits))

    inner = _BitReader(raw, inner_start, inner_end)
    racks, slots = _read_substream(inner, capacities)
    if inner.remaining():
        raise AmmoDecodeError("inner_tail", str(inner.remaining()))

    tail_value = 0
    if outer_tail_bits:
        tail_value = _BitReader(raw, inner_end, outer.end).read_bits(
            outer_tail_bits
        )
    warnings = (
        [f"nonzero_outer_tail_{outer_tail_bits}"] if tail_value else []
    )
    return {
        "racks": racks,
        "slots": slots,
        "inner_bits": valid_inner_bits,
        "outer_tail_bits": outer_tail_bits,
        "outer_tail_nonzero": tail_value != 0,
        "warnings": warnings,
    }
