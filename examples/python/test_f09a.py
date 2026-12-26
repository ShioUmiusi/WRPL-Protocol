import unittest

from f09a import F09AError, _read_uleb128, parse_f09a


def uleb(value):
    encoded = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            byte |= 0x80
        encoded.append(byte)
        if not value:
            return bytes(encoded)


def envelope(signed, block=b""):
    payload = signed.to_bytes(4, "little", signed=True) + bytes(block)
    return uleb(8 * len(payload)) + payload


def tail(marker, a=1, b=2):
    return (
        marker.to_bytes(4, "little", signed=True)
        + a.to_bytes(4, "little")
        + b.to_bytes(4, "little")
    )


def plain_body(content=b"", a=1, b=2):
    content = bytes(content)
    return content + tail(~(8 * len(content)), a, b)


def compressed_body(content=b"", a=1, b=2):
    content = bytes(content)
    return content + tail(8 * len(content), a, b)


class F09ATests(unittest.TestCase):
    def assert_error(self, code, call):
        with self.assertRaises(F09AError) as caught:
            call()
        self.assertEqual(caught.exception.code, code)

    def test_uleb_canonical_u32_boundary(self):
        self.assertEqual(
            _read_uleb128(b"\xff\xff\xff\xff\x0f"),
            (0xFFFFFFFF, 5),
        )

    def test_uleb_truncated(self):
        self.assert_error("ULEB_TRUNCATED", lambda: parse_f09a(b"\x80", None))

    def test_uleb_overflow(self):
        self.assert_error(
            "ULEB_OVERFLOW",
            lambda: parse_f09a(b"\xff\xff\xff\xff\x10", None),
        )

    def test_uleb_noncanonical(self):
        for encoded in (b"\x80\x00", b"\x80\x80\x80\x80\x00"):
            with self.subTest(encoded=encoded):
                self.assert_error(
                    "ULEB_NONCANONICAL",
                    lambda encoded=encoded: parse_f09a(encoded, None),
                )

    def test_outer_length_constraints(self):
        cases = (
            (b"\x18", "BIT_LENGTH_TOO_SMALL"),
            (b"\x21\x00\x00\x00\x00\x00", "UNALIGNED_LENGTH"),
            (b"\x20\x00\x00\x00", "TRUNCATED_BODY"),
            (envelope(0, b"\x01") + b"\x00", "TRAILING_DATA"),
        )
        for data, code in cases:
            with self.subTest(code=code):
                self.assert_error(code, lambda data=data: parse_f09a(data, None))

    def test_input_and_option_types(self):
        for value in ("text", 1, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    parse_f09a(value, None)
        for limit in (-1, True, 1.5):
            with self.subTest(limit=limit):
                self.assert_error(
                    "OUTPUT_LIMIT",
                    lambda limit=limit: parse_f09a(envelope(0), None, max_output=limit),
                )
        with self.assertRaises(TypeError):
            parse_f09a(envelope(0), None, allow_unresolved=1)
        with self.assertRaises(TypeError):
            parse_f09a(memoryview(b"\x00\x01\x02\x03")[::2], None)
        for baseline in (-1, True, 1.5, "4"):
            with self.subTest(baseline=baseline):
                with self.assertRaises(TypeError):
                    parse_f09a(envelope(0), None, baseline_size=baseline)

    def test_unresolved_branch_is_preserved_or_rejected(self):
        result = parse_f09a(envelope(0, b"\x01\x02\x03"), None)
        self.assertEqual(result["branch"], "unresolved")
        self.assertTrue(result["unresolved"])
        self.assertIsNone(result["body"])
        self.assertEqual(result["block"], b"\x01\x02\x03")
        self.assert_error(
            "UNRESOLVED_BRANCH",
            lambda: parse_f09a(envelope(0), None, allow_unresolved=False),
        )

    def test_s_alignment(self):
        self.assert_error("UNALIGNED_S", lambda: parse_f09a(envelope(-7, b"\x00"), None))

    def test_plain_size_and_output_limit(self):
        self.assert_error(
            "PLAIN_SIZE_MISMATCH",
            lambda: parse_f09a(envelope(-16, b"\x00"), None),
        )
        body = plain_body()
        self.assert_error(
            "OUTPUT_LIMIT",
            lambda: parse_f09a(envelope(-8 * len(body), body), None, max_output=len(body) - 1),
        )
        self.assert_error(
            "OUTPUT_LIMIT",
            lambda: parse_f09a(envelope(-2147483648, b""), None),
        )

    def test_plain_empty_delta_and_tail(self):
        body = plain_body(a=10, b=11)
        result = parse_f09a(envelope(-8 * len(body), body), None)
        self.assertEqual(result["branch"], "plain")
        self.assertEqual(result["delta"], [])
        self.assertEqual(result["tail"]["l"], -1)
        self.assertEqual((result["tail"]["a"], result["tail"]["b"]), (10, 11))

    def test_plain_delta_entries(self):
        body = plain_body(b"\x01\x00\xaa\x02\x00\xbb")
        result = parse_f09a(envelope(-8 * len(body), body), None)
        self.assertEqual(result["delta"], [(1, 0xAA), (2, 0xBB)])

    def test_plain_delta_structure_errors(self):
        cases = (
            (plain_body(b"\x01\x00"), "DELTA_ALIGNMENT"),
            (plain_body(b"\x01\x00\x01\x01\x00\x02"), "DELTA_ORDER"),
            (plain_body(b"\x02\x00\x01\x01\x00\x02"), "DELTA_ORDER"),
        )
        for body, code in cases:
            with self.subTest(code=code, body=body):
                self.assert_error(
                    code,
                    lambda body=body: parse_f09a(envelope(-8 * len(body), body), None),
                )

    def test_plain_delta_range_uses_prior_baseline(self):
        body = plain_body(b"\x64\x00\xaa")
        data = envelope(-8 * len(body), body)
        result = parse_f09a(data, None)
        self.assertEqual(result["delta"], [(100, 0xAA)])
        result = parse_f09a(data, None, baseline_size=101)
        self.assertEqual(result["delta"], [(100, 0xAA)])
        self.assert_error(
            "DELTA_RANGE",
            lambda: parse_f09a(data, None, baseline_size=100),
        )
        empty = plain_body()
        self.assertEqual(
            parse_f09a(envelope(-8 * len(empty), empty), None, baseline_size=0)["delta"],
            [],
        )

    def test_tail_validation(self):
        cases = (
            (envelope(-88, b"\x00" * 11), "TAIL_TRUNCATED"),
            (envelope(-96, tail(0)), "TAIL_LENGTH_MISMATCH"),
            (envelope(-96, tail(-1, 2, 2)), "TAIL_ORDER"),
            (envelope(-96, tail(-1, 3, 2)), "TAIL_ORDER"),
        )
        for data, code in cases:
            with self.subTest(code=code):
                self.assert_error(code, lambda data=data: parse_f09a(data, None))

    def test_plain_never_calls_decompressor(self):
        body = plain_body()
        called = []
        result = parse_f09a(
            envelope(-8 * len(body), body),
            lambda *args: called.append(args),
        )
        self.assertEqual(result["branch"], "plain")
        self.assertEqual(called, [])

    def test_lz4_callback_contract_and_metadata(self):
        body = compressed_body(b"abcd")
        seen = []

        def callback(block, expected, limit):
            seen.append((block, expected, limit))
            return memoryview(body)

        result = parse_f09a(envelope(8 * len(body), b"raw"), callback, max_output=100)
        self.assertEqual(result["branch"], "lz4")
        self.assertTrue(result["compressed"])
        self.assertEqual(result["body"], body)
        self.assertEqual(result["tail"]["l"], 8 * 4)
        self.assertIsNone(result["delta"])
        self.assertEqual(seen, [(b"raw", len(body), 100)])

    def test_lz4_bytearray_result(self):
        body = compressed_body(b"\x00")
        result = parse_f09a(
            envelope(8 * len(body), b"x"),
            lambda *_: bytearray(body),
        )
        self.assertEqual(result["body"], body)

    def test_lz4_declared_limit_checked_before_callback(self):
        called = []
        self.assert_error(
            "OUTPUT_LIMIT",
            lambda: parse_f09a(
                envelope(8 * 101, b"x"),
                lambda *args: called.append(args),
                max_output=100,
            ),
        )
        self.assertEqual(called, [])

    def test_lz4_requires_callable(self):
        self.assert_error("LZ4_CALLBACK", lambda: parse_f09a(envelope(8, b"x"), None))

    def test_lz4_result_validation(self):
        body = compressed_body(b"abcd")
        cases = (
            (lambda *_: "text", 100, "LZ4_RESULT_TYPE"),
            (lambda *_: memoryview(bytearray(20))[::2], 100, "LZ4_RESULT_TYPE"),
            (lambda *_: b"short", 100, "LZ4_SIZE_MISMATCH"),
            (lambda *_: b"x" * 101, 100, "OUTPUT_LIMIT"),
        )
        for callback, limit, code in cases:
            with self.subTest(code=code):
                self.assert_error(
                    code,
                    lambda callback=callback, limit=limit: parse_f09a(
                        envelope(8 * len(body), b"x"),
                        callback,
                        max_output=limit,
                    ),
                )

    def test_lz4_exception_propagates(self):
        def callback(*_):
            raise RuntimeError("decoder failed")

        with self.assertRaisesRegex(RuntimeError, "decoder failed"):
            parse_f09a(envelope(8, b"x"), callback)

    def test_compressed_tail_errors(self):
        cases = (
            (envelope(88, b"x"), b"\x00" * 11, "TAIL_TRUNCATED"),
            (envelope(96, b"x"), tail(-1), "TAIL_LENGTH_MISMATCH"),
            (envelope(96, b"x"), tail(0, 4, 4), "TAIL_ORDER"),
        )
        for data, body, code in cases:
            with self.subTest(code=code):
                self.assert_error(
                    code,
                    lambda data=data, body=body: parse_f09a(
                        data,
                        lambda _block, _size, _limit: body,
                    ),
                )

    def test_bytearray_and_memoryview_inputs(self):
        body = plain_body(b"\x01\x00\xaa")
        data = envelope(-8 * len(body), body)
        for value in (bytearray(data), memoryview(data)):
            with self.subTest(kind=type(value).__name__):
                result = parse_f09a(value, None)
                self.assertEqual(result["delta"], [(1, 0xAA)])


if __name__ == "__main__":
    unittest.main()
