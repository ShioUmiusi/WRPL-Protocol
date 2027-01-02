"""Selected reflection bodies. Resolve type, lifetime and route before use."""
import struct


def damage_pairs(body: bytes):
    """Return ordered (wire pair, low nibble, high nibble). No component remap."""
    if len(body) < 3:
        raise ValueError("short damage header")
    flags, count = struct.unpack_from("<Bh", body)
    indexed = flags & 1
    if count < 0 or len(body) != 3 + count * (1 + 2 * indexed):
        raise ValueError("damage count/length mismatch")
    result = []
    p = 3
    for i in range(count):
        if indexed:
            i = struct.unpack_from("<h", body, p)[0]
            p += 2
        result.append((i, body[p] & 15, body[p] >> 4))
        p += 1
    return result


def update_nibble(old, slot, value):
    """Apply one already-resolved nonnegative slot. Return byte and change flag."""
    if slot < 0 or not 0 <= old <= 255 or not 0 <= value <= 15:
        raise ValueError("invalid slot or nibble")
    shift = 4 * (slot & 1)
    new = (old & ~(15 << shift)) | (value << shift)
    return new, new != old


def cooldown_rows(body: bytes):
    """Return ordered (weapon index, first float, second float) writes."""
    if len(body) < 4:
        raise ValueError("missing count")
    count = int.from_bytes(body[:4], "little")
    if count > (len(body) - 4) // 4:
        raise ValueError("missing slot")
    rows, p = [], 4
    for _ in range(count):
        if p + 4 > len(body):
            raise ValueError("missing index")
        i = struct.unpack_from("<i", body, p)[0]
        p += 4
        if i < 0:
            continue
        if p + 8 > len(body):
            raise ValueError("missing floats")
        rows.append((i, *struct.unpack_from("<ff", body, p)))
        p += 8
    if p != len(body):
        raise ValueError("extra bytes")
    return rows
