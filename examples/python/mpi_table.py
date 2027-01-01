"""Decode a single table body after the MPI ID. Dispatch by version first."""
from __future__ import annotations


def read_table(body: bytes) -> dict:
    """Preserve unknown fields as exact MSB-first bit strings."""
    if len(body) < 3:
        raise ValueError("missing table header")
    off = int.from_bytes(body[:2], "little")
    if not 3 <= off <= len(body):
        raise ValueError("table offset outside body")
    pos = 16
    limit = 8 * off

    def take(n: int) -> int:
        nonlocal pos
        if pos + n > limit:
            raise ValueError("truncated value")
        start = pos // 8
        pos += n
        word = int.from_bytes(body[start:(pos + 7) // 8], "big")
        return (word >> (-pos % 8)) & ((1 << n) - 1)

    def varuint() -> int:
        value = 0
        for shift in range(0, 35, 7):
            b = take(8)
            value |= (b & 127) << shift
            if b < 128 and value <= 0xffffffff:
                return value
        raise ValueError("invalid varuint32")

    mask = varuint()
    data_start = pos
    pos, limit = limit, len(body) * 8
    widths = {}
    for i in range(mask.bit_length()):
        if mask & (1 << i):
            code = take(3)
            widths[i] = (0, 1, 8, 16, 32, 64, 96, 128)[code] or varuint()
    if (pos + 7) // 8 != len(body):
        raise ValueError("trailing descriptor bytes")
    descriptor_padding = take(limit - pos)
    pos, limit = data_start, off * 8
    fields = {}
    for i, width in widths.items():
        start = pos
        raw = take(width)
        fields[i] = dict(start=start, width=width, raw=raw)
    if (pos + 7) // 8 != off:
        raise ValueError("unconsumed data bytes")
    return dict(mask=mask, fields=fields, data_padding=take(limit-pos),
                descriptor_padding=descriptor_padding)
