import unittest
from reflection_history import ReflectionHistory, merge_unit_flags


class HistoryTests(unittest.TestCase):
    def test_reuse(self):
        h = ReflectionHistory()
        k = 7 << 10 | 1
        self.assertIsNone(h.lookup(0, 2047, k)[1])
        a = h.create(1, 7, 1, "aircraft")
        self.assertEqual(h.lookup(2, 2047, k), (0, a))
        self.assertEqual(h.lookup(2, 0x87ff, k), (16, a))
        self.assertFalse(h.destroy(3, 7, 2))
        self.assertTrue(h.destroy(4, 7, 1))
        self.assertIsNone(h.lookup(4, 2047, k)[1])
        h.create(5, 7, 2, "tank")
        self.assertIsNone(h.lookup(6, 2047, k)[1])
        h.destroy(7, 7, 2)
        b = h.create(8, 7, 1, "ship")
        self.assertIsNot(a, b)
        self.assertEqual(h.lookup(9, 4095, k), (1, b))
        self.assertEqual(a.end, 4)

    def test_boundaries(self):
        h = ReflectionHistory()
        h.create(1, 1, 1, "tank")
        for w in (1, 0xffff, 0x7001):
            with self.assertRaises(ValueError):
                h.lookup(2, w, 1025)
        with self.assertRaises(ValueError):
            h.create(2, 1, 2, "ship")
        with self.assertRaises(ValueError):
            h.destroy(0, 1, 1)

    def test_flags(self):
        self.assertEqual(merge_unit_flags(0, -1), 0x3ecdc2ce)
        self.assertEqual(merge_unit_flags(-1, 0), 0xc1323d31)
