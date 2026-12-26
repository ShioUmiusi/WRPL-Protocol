import unittest

from eid import (
    BitCursor,
    DecodeError,
    decode_mpi_object_ref,
    decode_server_eid,
    encode_server_eid,
    encode_uleb128,
)


def from_hex(text):
    return bytes.fromhex(text)


def pack_after_prefix(prefix, payload, suffix=""):
    bits = prefix + "".join(f"{byte:08b}" for byte in payload) + suffix
    bits += "0" * (-len(bits) % 8)
    return bytes(int(bits[offset : offset + 8], 2) for offset in range(0, len(bits), 8))


class CursorTests(unittest.TestCase):
    def test_bits_are_msb_first_and_little_endian_u16(self):
        cursor = BitCursor(from_hex("b2 01 00"))
        self.assertEqual(cursor.bits(1), 1)
        self.assertEqual(cursor.bits(2), 1)
        self.assertEqual(cursor.pos, 3)
        self.assertEqual(cursor.u16(), 0x0890)
        self.assertEqual(cursor.pos, 19)
        self.assertEqual(cursor.bits(5), 0)
        self.assertEqual(cursor.pos, 24)

    def test_zero_bit_read_does_not_advance(self):
        cursor = BitCursor(b"\x00")
        self.assertEqual(cursor.bits(0), 0)
        self.assertEqual(cursor.pos, 0)

    def test_byte_like_inputs_and_non_contiguous_view(self):
        for value in (b"\x05\x00", bytearray(b"\x05\x00"), memoryview(b"\x05\x00")):
            with self.subTest(kind=type(value).__name__):
                self.assertEqual(decode_server_eid(BitCursor(value))["index"], 1)
        for value in ("0500", 5, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    BitCursor(value)
        with self.assertRaises(TypeError):
            BitCursor(memoryview(b"\x05\x00\x00\x00")[::2])

    def test_cursor_position_and_read_validation(self):
        for position in (-1, 9):
            with self.subTest(position=position):
                with self.assertRaises(DecodeError) as caught:
                    BitCursor(b"\x00", position)
                self.assertEqual(caught.exception.code, "CURSOR_RANGE")
        for position in (True, 1.5, "0"):
            with self.subTest(position=position):
                with self.assertRaises(TypeError):
                    BitCursor(b"\x00", position)
        with self.assertRaises(TypeError):
            BitCursor(b"\x00").bits(True)
        with self.assertRaises(ValueError):
            BitCursor(b"\x00").bits(-1)
        with self.assertRaises(DecodeError) as caught:
            BitCursor(b"\x00").bits(9)
        self.assertEqual(caught.exception.code, "TRUNCATED")

    def test_uleb128_maximum_and_noncanonical_rules(self):
        cursor = BitCursor(from_hex("ff ff ff ff 0f"))
        self.assertEqual(cursor.uleb128(), (0xFFFFFFFF, 5))
        self.assertEqual(cursor.pos, 40)
        for raw in (from_hex("80 00"), from_hex("ff 00"), from_hex("80 80 80 80 00")):
            with self.subTest(raw=raw.hex(" ")):
                with self.assertRaises(DecodeError) as caught:
                    BitCursor(raw).uleb128()
                self.assertEqual(caught.exception.code, "ULEB_NONCANONICAL")
        for raw in (from_hex("ff ff ff ff 10"), from_hex("ff ff ff ff 7f")):
            with self.subTest(raw=raw.hex(" ")):
                with self.assertRaises(DecodeError) as caught:
                    BitCursor(raw).uleb128()
                self.assertEqual(caught.exception.code, "ULEB_OVERFLOW")
        for raw in (from_hex("80 80 80 80 80"), from_hex("80 80 80 80 80 00")):
            with self.subTest(raw=raw.hex(" ")):
                with self.assertRaises(DecodeError) as caught:
                    BitCursor(raw).uleb128()
                self.assertEqual(caught.exception.code, "ULEB_TOO_LONG")
        with self.assertRaises(DecodeError) as caught:
            BitCursor(from_hex("80")).uleb128()
        self.assertEqual(caught.exception.code, "TRUNCATED")
        for limit in (0, 6, True, 1.5):
            with self.subTest(limit=limit):
                with self.assertRaises(ValueError):
                    BitCursor(b"\x00").uleb128(limit)


class ServerEIDTests(unittest.TestCase):
    TWO_BYTE = (
        ((0, 0), "01 00"),
        ((0, 1), "03 00"),
        ((1, 0), "05 00"),
        ((0x3FFF, 0), "fd ff"),
        ((0x3FFF, 1), "ff ff"),
    )
    THREE_BYTE = (
        ((0, 2), "02 00 00"),
        ((0, 257), "02 00 ff"),
        ((1, 2), "06 00 00"),
        ((0x3FFF, 2), "fe ff 00"),
        ((0x3FFF, 128), "fe ff 7e"),
        ((0x3FFF, 257), "fe ff ff"),
    )
    FOUR_BYTE = (
        ((0, 258), "00 00 80 40"),
        ((0, 1023), "00 00 c0 ff"),
        ((1, 258), "04 00 80 40"),
        ((0xFFFFF, 258), "fc ff bf 40"),
        ((0xFFFFF, 1023), "fc ff ff ff"),
        ((0x10000, 2), "00 00 84 00"),
    )

    def assert_wire_vectors(self, form, vectors):
        for (index, generation), expected_hex in vectors:
            raw = from_hex(expected_hex)
            with self.subTest(form=form, index=index, generation=generation):
                self.assertEqual(len(raw), int(form))
                self.assertEqual(encode_server_eid(index, generation), raw)
                self.assertEqual(
                    encode_server_eid(index, generation, force_form=form), raw
                )
                cursor = BitCursor(raw)
                self.assertEqual(
                    decode_server_eid(cursor),
                    {
                        "form": form,
                        "bytes": int(form),
                        "bits": len(raw) * 8,
                        "index": index,
                        "generation": generation,
                    },
                )
                self.assertEqual(cursor.pos, len(raw) * 8)

    def test_two_byte_wire_vectors(self):
        self.assert_wire_vectors("2", self.TWO_BYTE)

    def test_three_byte_wire_vectors(self):
        self.assert_wire_vectors("3", self.THREE_BYTE)

    def test_four_byte_wire_vectors(self):
        self.assert_wire_vectors("4", self.FOUR_BYTE)

    def test_four_byte_branch_accepts_nonminimal_pairs(self):
        raw = encode_server_eid(1, 0, force_form="4")
        self.assertEqual(raw, from_hex("04 00 00 00"))
        decoded = decode_server_eid(BitCursor(raw))
        self.assertEqual((decoded["form"], decoded["index"], decoded["generation"]), ("4", 1, 0))

    def test_non_aligned_cursor_and_trailing_bits(self):
        cases = (
            ("2", 0x3FFF, 1, "ff ff"),
            ("3", 0x3FFF, 257, "fe ff ff"),
            ("4", 0xFFFFF, 1023, "fc ff ff ff"),
        )
        prefix, suffix = "101", "01101"
        for form, index, generation, expected_hex in cases:
            raw = from_hex(expected_hex)
            packed = pack_after_prefix(prefix, raw, suffix)
            cursor = BitCursor(packed, len(prefix))
            with self.subTest(form=form):
                decoded = decode_server_eid(cursor)
                self.assertEqual(decoded["form"], form)
                self.assertEqual(decoded["index"], index)
                self.assertEqual(decoded["generation"], generation)
                self.assertEqual(decoded["bits"], len(raw) * 8)
                self.assertEqual(cursor.pos, len(prefix) + len(raw) * 8)
                self.assertEqual(cursor.bits(len(suffix)), int(suffix, 2))

    def test_wrong_generation_changes_identity_for_each_form(self):
        cases = (("2", 7, 0), ("3", 7, 2), ("4", 0x20000, 258))
        for form, index, generation in cases:
            with self.subTest(form=form):
                right = decode_server_eid(
                    BitCursor(encode_server_eid(index, generation, force_form=form))
                )
                wrong = decode_server_eid(
                    BitCursor(encode_server_eid(index, generation ^ 1, force_form=form))
                )
                self.assertEqual(right["index"], wrong["index"])
                self.assertNotEqual(right["generation"], wrong["generation"])

    def test_truncated_branches(self):
        cases = (
            (b"\x01", "2"),
            (from_hex("02 00"), "3"),
            (from_hex("00 00 00"), "4"),
            (from_hex("00 00"), "4"),
        )
        for raw, form in cases:
            with self.subTest(form=form, raw=raw.hex(" ")):
                with self.assertRaises(DecodeError) as caught:
                    decode_server_eid(BitCursor(raw))
                self.assertEqual(caught.exception.code, "TRUNCATED")

    def test_encoder_range_and_argument_errors(self):
        invalid_ranges = (
            (1 << 14, 0, "2"),
            (0, 2, "2"),
            (1 << 14, 2, "3"),
            (0, 1, "3"),
            (0, 258, "3"),
            (1 << 20, 258, "4"),
            (0, 1 << 10, "4"),
            (1 << 22, 0, None),
            (0, 1 << 10, None),
        )
        for index, generation, form in invalid_ranges:
            with self.subTest(index=index, generation=generation, form=form):
                with self.assertRaises(ValueError):
                    encode_server_eid(index, generation, force_form=form)
        for index, generation in ((-1, 0), (0, -1)):
            with self.subTest(index=index, generation=generation):
                with self.assertRaises(ValueError):
                    encode_server_eid(index, generation)
        for index, generation in ((True, 0), (0, False), (1.0, 0)):
            with self.subTest(index=index, generation=generation):
                with self.assertRaises(TypeError):
                    encode_server_eid(index, generation)
        with self.assertRaises(ValueError):
            encode_server_eid(0, 0, force_form="5")
        with self.assertRaises(TypeError):
            decode_server_eid(b"\x01\x00")
        with self.assertRaises(TypeError):
            decode_mpi_object_ref(b"\xff\xff")

    def test_wire_and_memory_generation_layouts_differ(self):
        index, generation = 0x12345, 678
        wire = int.from_bytes(encode_server_eid(index, generation), "little")
        memory = (index << 10) | generation
        self.assertNotEqual(wire, memory)
        self.assertEqual((wire >> 22), generation)
        self.assertEqual(((wire >> 2) & 0xFFFFF), index)
        self.assertEqual(memory & 0x3FF, generation)
        self.assertEqual(memory >> 10, index)
        self.assertEqual(((0x3FFFFF << 10) | 0x3FF), 0xFFFFFFFF)


class MPIObjectRefTests(unittest.TestCase):
    EXTENSION_TRIGGERS = tuple(
        (namespace << 11) | 0x7FF for namespace in range(32) if namespace != 31
    )
    EXTENSION_PAIRS = ((0, 0), (1, 2), (0x12345, 678), (0x3FFFFF, 1023))

    def test_short_references_keep_namespace_and_uid(self):
        cases = ((0x0000, 0, 0), (0x1234, 2, 0x234), (0xF7FE, 30, 0x7FE))
        for first, namespace, uid in cases:
            with self.subTest(first=f"{first:04x}"):
                cursor = BitCursor(first.to_bytes(2, "little"))
                self.assertEqual(
                    decode_mpi_object_ref(cursor),
                    {
                        "kind": "short",
                        "first": first,
                        "namespace": namespace,
                        "uid": uid,
                        "bits": 16,
                    },
                )
                self.assertEqual(cursor.pos, 16)

    def test_invalid_object_sentinel_is_not_an_extension(self):
        cursor = BitCursor(from_hex("ff ff"))
        self.assertEqual(
            decode_mpi_object_ref(cursor),
            {"kind": "sentinel", "first": 0xFFFF, "bits": 16},
        )
        self.assertEqual(cursor.pos, 16)

    def test_all_extension_triggers_and_handle_boundaries(self):
        self.assertEqual(len(self.EXTENSION_TRIGGERS), 31)
        for trigger in self.EXTENSION_TRIGGERS:
            for index, generation in self.EXTENSION_PAIRS:
                packed = (index << 10) | generation
                raw = trigger.to_bytes(2, "little") + encode_uleb128(packed)
                cursor = BitCursor(raw)
                with self.subTest(trigger=f"{trigger:04x}", packed=packed):
                    decoded = decode_mpi_object_ref(cursor)
                    self.assertEqual(decoded["kind"], "extended")
                    self.assertEqual(decoded["first"], trigger)
                    self.assertEqual(decoded["packed_eid"], packed)
                    self.assertEqual(decoded["index"], index)
                    self.assertEqual(decoded["generation"], generation)
                    self.assertEqual(decoded["uleb_bytes"], len(raw) - 2)
                    self.assertEqual(decoded["bits"], len(raw) * 8)
                    self.assertEqual(cursor.pos, len(raw) * 8)

    def test_five_byte_extension_and_raw_maximum(self):
        raw = from_hex("ff 07 ff ff ff ff 0f")
        decoded = decode_mpi_object_ref(BitCursor(raw))
        self.assertEqual(decoded["packed_eid"], 0xFFFFFFFF)
        self.assertEqual((decoded["index"], decoded["generation"]), (0x3FFFFF, 1023))
        self.assertEqual((decoded["uleb_bytes"], decoded["bits"]), (5, 56))

    def test_wrong_generation_changes_identity(self):
        trigger = self.EXTENSION_TRIGGERS[0]
        for index, generation in self.EXTENSION_PAIRS:
            right_packed = (index << 10) | generation
            wrong_packed = (index << 10) | (generation ^ 1)
            right = decode_mpi_object_ref(
                BitCursor(trigger.to_bytes(2, "little") + encode_uleb128(right_packed))
            )
            wrong = decode_mpi_object_ref(
                BitCursor(trigger.to_bytes(2, "little") + encode_uleb128(wrong_packed))
            )
            with self.subTest(index=index, generation=generation):
                self.assertEqual(right["index"], wrong["index"])
                self.assertNotEqual(right["generation"], wrong["generation"])
                self.assertNotEqual(right["packed_eid"], wrong["packed_eid"])

    def test_non_aligned_mpi_references(self):
        prefix, suffix = "110", "1001"
        cases = (
            ("sentinel", from_hex("ff ff"), 0xFFFF),
            ("short", from_hex("34 12"), 0x1234),
            ("extended", from_hex("ff 07 80 30"), 6144),
        )
        for kind, raw, expected in cases:
            packed = pack_after_prefix(prefix, raw, suffix)
            cursor = BitCursor(packed, len(prefix))
            with self.subTest(kind=kind):
                decoded = decode_mpi_object_ref(cursor)
                self.assertEqual(decoded["kind"], kind)
                if kind == "sentinel":
                    self.assertEqual(decoded["first"], expected)
                elif kind == "short":
                    self.assertEqual(decoded["first"], expected)
                else:
                    self.assertEqual(decoded["packed_eid"], expected)
                    self.assertEqual((decoded["index"], decoded["generation"]), (6, 0))
                self.assertEqual(cursor.pos, len(prefix) + len(raw) * 8)
                self.assertEqual(cursor.bits(len(suffix)), int(suffix, 2))

    def test_malformed_extensions_are_rejected(self):
        cases = (
            ("ff", "TRUNCATED"),
            ("ff 07", "TRUNCATED"),
            ("ff 07 80", "TRUNCATED"),
            ("ff 07 80 80 80 80 80", "ULEB_TOO_LONG"),
            ("ff 07 80 80 80 80 80 00", "ULEB_TOO_LONG"),
            ("ff 07 ff ff ff ff 10", "ULEB_OVERFLOW"),
            ("ff 07 80 00", "ULEB_NONCANONICAL"),
            ("ff 07 ff 00", "ULEB_NONCANONICAL"),
        )
        for text, code in cases:
            with self.subTest(text=text):
                with self.assertRaises(DecodeError) as caught:
                    decode_mpi_object_ref(BitCursor(from_hex(text)))
                self.assertEqual(caught.exception.code, code)

    def test_uleb_encoder_bounds(self):
        cases = (
            (0, "00"),
            (127, "7f"),
            (128, "80 01"),
            (0xFFFFFFFF, "ff ff ff ff 0f"),
        )
        for value, expected in cases:
            with self.subTest(value=value):
                encoded = encode_uleb128(value)
                self.assertEqual(encoded, from_hex(expected))
                self.assertEqual(BitCursor(encoded).uleb128(), (value, len(encoded)))
        for value in (-1, 1 << 32):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    encode_uleb128(value)
        for value in (True, 1.5, "1"):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    encode_uleb128(value)


if __name__ == "__main__":
    unittest.main()
