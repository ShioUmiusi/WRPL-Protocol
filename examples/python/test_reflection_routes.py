import math
import struct
import unittest
from reflection_routes import ammo_parts, emitter_update, emitters, fx_angles, fx_expiry, unit_fx


def bits(data):
    return "".join(f"{v:08b}" for v in data)


class Routes(unittest.TestCase):
    def test_sparse(self):
        b = bits(struct.pack("<B7I", 3, 129, 132, 163 << 7, 1, 2, 0xffffffff, 2))
        self.assertEqual(emitter_update({0: 3}, b), ({0: 3, 1: 4}, (1, 2, 1048575, 0)))

    def test_unaligned_fx(self):
        b = "01" + "1" + bits(struct.pack("<IH3f3sB", 7, 9, 1, 2, 3, bytes(3), 3))
        self.assertEqual(unit_fx(b + "101" + "0"*30)[1][-1], "101")
        self.assertEqual(unit_fx("0"*32), {})

    def test_angles(self):
        self.assertEqual(fx_angles(bytes.fromhex("ffffff")), (math.pi, -math.pi / 2))

    def test_no_refresh(self):
        self.assertEqual(fx_expiry(10, True, 9, 5), 10)
        self.assertEqual(fx_expiry(10, True, 10, 5), 15)
        self.assertEqual(fx_expiry(10, False, 9, 5), -1)
        self.assertEqual(fx_expiry(8, False, 9, 5), 8)

    def test_ammo(self):
        end = bits(bytes.fromhex("ffff03"))
        self.assertEqual(ammo_parts(end), [])
        self.assertEqual(ammo_parts(bits(bytes([2, 3])) + "101" + end), [(2, "101")])

    def test_invalid(self):
        for reader in (emitters, unit_fx, ammo_parts):
            for payload in ("", "01", "0"*17, "1"*100, "z"):
                with self.assertRaises(ValueError):
                    reader(payload)
