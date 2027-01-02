from reflection_updates import cooldown_rows, damage_pairs, update_nibble
import unittest
import struct


class Updates(unittest.TestCase):
    def test_damage(self):
        self.assertEqual(damage_pairs(bytes.fromhex("000100ba")), [(0, 10, 11)])
        self.assertEqual(damage_pairs(bytes.fromhex("010200040010040020")),
                         [(4, 0, 1), (4, 0, 2)])

    def test_change(self):
        for v in range(256):
            for i in range(2):
                for x in range(16):
                    b, changed = update_nibble(v, i, x)
                    self.assertEqual((b >> (4*i)) & 15, x)
                    self.assertEqual((v ^ b) & (240 if i == 0 else 15), 0)
                    self.assertEqual(changed, v != b)

    def test_cooldown(self):
        self.assertEqual(cooldown_rows(struct.pack("<IIff", 1, 7, 0.25, -1)),
                         [(7, 0.25, -1)])

    def test_empty_slot(self):
        self.assertEqual(cooldown_rows(struct.pack("<Iii2f", 2, -1, 1, 1, 2)),
                         [(1, 1.0, 2.0)])

    def test_reject(self):
        for fn in (damage_pairs, cooldown_rows):
            with self.assertRaises(ValueError):
                fn(bytes.fromhex("01010000"))
