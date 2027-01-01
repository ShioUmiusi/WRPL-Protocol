import unittest
from mpi_table import read_table


class TableTests(unittest.TestCase):
    def test_non_aligned(self):
        # bit 1, then little-endian 0x12345678 starting at bit 25
        t = read_table(bytes.fromhex("080006bc2b1a090030"))
        self.assertEqual(t["fields"][2]["start"], 25)
        self.assertEqual(t["fields"][2]["raw"].to_bytes(4, "big"), bytes.fromhex("78563412"))

    def test_missing(self):
        self.assertEqual(list(read_table(bytes.fromhex("0400028020"))["fields"]), [1])

    def test_custom_width(self):
        t = read_table(bytes.fromhex("040002a000a0"))
        self.assertEqual(t["fields"][1]["width"], 5)
        self.assertEqual(t["fields"][1]["raw"], 20)

    def test_invalid(self):
        for hx in ("", "040002", "040002802000", "0400028080", "050002000020"):
            with self.assertRaises(ValueError):
                read_table(bytes.fromhex(hx))
