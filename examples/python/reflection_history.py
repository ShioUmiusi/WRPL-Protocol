"""Packet-ordered ECS lifetimes and current-layout reflection routing.

Supply events in replay order. Use a separate history per independent replay.
The returned route describes a candidate sink, not evidence of application.
"""
from dataclasses import dataclass


@dataclass
class Lifetime:
    index: int
    generation: int
    template: str
    born: int
    end: int | None = None


class ReflectionHistory:
    def __init__(self):
        self.live = {}
        self.intervals = []
        self.position = -1

    def _advance(self, packet):
        if packet < self.position:
            raise ValueError("events out of order")
        self.position = packet

    def create(self, packet, index, generation, template):
        self._advance(packet)
        if index in self.live:
            raise ValueError("missing destruction or duplicate creation")
        life = Lifetime(index, generation, template, packet)
        self.live[index] = life
        self.intervals.append(life)
        return life

    def destroy(self, packet, index, generation):
        self._advance(packet)
        life = self.live.get(index)
        if life is None or life.generation != generation:
            return False
        life.end = packet
        del self.live[index]
        return True

    def lookup(self, packet, word, packed):
        """Current-layout extended references only. Preserve route separately."""
        self._advance(packet)
        if not 0 <= word < 0xFFFF or word & 0x7FF != 0x7FF:
            raise ValueError("expected extended object reference")
        route = word >> 11
        if not 0 < packed < 0xFFFFFFFF:
            return route, None
        life = self.live.get(packed >> 10)
        if life and life.generation == packed & 1023 and life.born <= packet:
            return route, life
        return route, None


def merge_unit_flags(previous, incoming):
    """Unit reflection #20. Only the masked bits are replaced."""
    return (previous & 0xC1323D31) | (incoming & 0x3ECDC2CE)
