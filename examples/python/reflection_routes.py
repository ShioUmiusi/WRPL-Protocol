"""Decode complete extended reflection property #2 bodies, after route selection."""
from struct import unpack


class _Bits:
    def __init__(self, bits):
        if set(bits) - {"0", "1"}:
            raise ValueError("expected binary field data")
        self.bits = bits
        self.pos = 0

    def take(self, width):
        start = self.pos
        if start + width > len(self.bits):
            raise ValueError("truncated reflection field")
        self.pos += width
        return self.bits[start:self.pos]

    def raw(self, n):
        return int(self.take(8 * n), 2).to_bytes(n, "big")

    def uint(self, n):
        return int.from_bytes(self.raw(n), "little")

    def v16(self):
        result = 0
        for shift in (0, 7, 14):
            x = self.uint(1)
            if shift == 14 and x > 3:
                raise ValueError("noncanonical u16")
            result |= (x & 127) << shift
            if x < 128:
                return result
        raise ValueError("invalid u16")

    def finish(self):
        if self.pos != len(self.bits):
            raise ValueError("unconsumed bits")


def emitters(bits):
    """Route 12. Return ordered writes and the four trailing words."""
    r = _Bits(bits)
    writes = []
    for _ in range(r.uint(1)):
        word = r.uint(4)
        writes.append((word >> 7, word & 127))
    tail = unpack("<4I", r.raw(16))
    r.finish()
    return writes, tail


def unit_fx(bits):
    """Route 13. Absent slots are omitted. Keep the packed direction and mask."""
    r = _Bits(bits)
    result = {}
    for slot in range(32):
        if r.take(1) == "0":
            continue
        flag = int(r.take(1))
        preset = r.uint(4)
        aux = r.uint(2)
        vector = unpack("<3f", r.raw(12))
        direction = r.raw(3)
        extra = r.take(r.uint(1))
        result[slot] = (flag, preset, aux, vector, direction, extra)
    r.finish()
    return result


def ammo_parts(bits):
    """Route 25. Return ordered slot and wire-bit-string pairs, including repeats."""
    r = _Bits(bits)
    groups = []
    while True:
        slot = r.v16()
        if slot == 65535:
            r.finish()
            return groups
        groups.append((slot, r.take(r.v16())))


def fx_angles(direction):
    """Decode the two signed angles in radians from a three-byte direction."""
    from math import pi
    if len(direction) != 3:
        raise ValueError("expected three direction bytes")
    q = int.from_bytes(direction, "little")
    yaw = (q & 2047) * pi / 2047
    pitch = ((q >> 11) & 2047) * (pi / 2) / 2047
    return (yaw if q & (1 << 23) else -yaw,
            -pitch if q & (1 << 22) else pitch)


def fx_expiry(previous, enabled, clock, duration):
    """One mapped extra-effect slot, finite inputs in the same clock domain."""
    from struct import pack

    def f32(x):
        return unpack("<f", pack("<f", x))[0]

    now = f32(clock)
    prior = f32(previous)
    if bool(enabled) == (now < prior):
        return prior
    return f32(now + f32(duration)) if enabled else -1.0


def emitter_update(previous, bits, capacity=163):
    """Copy the previous sparse table, then replace the four mask groups."""
    writes, words = emitters(bits)
    state = dict(previous)
    for index, value in writes:
        if index < capacity:
            state[index] = value
    masks = tuple(w & ((1 << n) - 1) for w, n in zip(words, (32, 32, 20, 1)))
    return state, masks
