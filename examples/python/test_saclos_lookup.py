import unittest
from saclos_lookup import Record, lookup


class LookupTests(unittest.TestCase):
    rows = (Record(1, 0, True, -1), Record(2, 0, False, 7),
            Record(6, 3, True, -1), Record(5, 3, False, 8))

    def test_zero_uid_and_trigger(self):
        self.assertEqual(lookup(self.rows, 7, stored_uid=0), 1)
        self.assertEqual(lookup(self.rows, 8, stored_uid=0), 2)
        self.assertEqual(lookup(self.rows, -1, stored_uid=3), 2)

    def test_config_intersection(self):
        self.assertEqual(lookup(self.rows, 7, source_mask=6), 1)
        self.assertIsNone(lookup(self.rows, 8, source_mask=6))
        self.assertIsNone(lookup([], 7))

    def test_slot_vs_runtime(self):
        opts = dict(optic_first_only=True, index_nonzero=True)
        self.assertEqual(lookup(self.rows, 7, **opts), 2)
        self.assertEqual(lookup(self.rows, 7, stored_uid=3, **opts), 1)
        self.assertEqual(lookup(self.rows, 7, stored_uid=0, optic_first_only=True), 2)
