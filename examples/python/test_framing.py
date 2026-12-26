from __future__ import annotations

import struct
import unittest

from framing import Frame, ProtocolError, iter_frames


def encode_prefix(length: int) -> bytes:
    if length < 0 or length > 0x1FFFFF:
        raise ValueError("length outside the three-byte prefix range")
    if length < 128:
        return bytes([0x80 | length])
    if length < 8192:
        return bytes([0x40 | (length >> 8), length & 0xFF])
    return bytes([0x20 | (length >> 16), (length >> 8) & 0xFF, length & 0xFF])


def packet(
    ptype: int,
    *,
    timestamp: int | None = None,
    inherited: bool = False,
    body: bytes = b"",
) -> bytes:
    if not 0 <= ptype <= 0xEF or ptype & 0x10:
        raise ValueError("ptype must be a byte without bit 4")
    if inherited:
        header = bytes([ptype | 0x10, 0])
    else:
        if timestamp is None:
            raise ValueError("explicit packets need a timestamp")
        header = bytes([ptype, 0]) + struct.pack("<I", timestamp)
    raw = header + body
    return encode_prefix(len(raw)) + raw


class FramingTests(unittest.TestCase):
    def test_order_timestamps_and_readonly_views(self) -> None:
        source = bytearray(
            packet(8, timestamp=100, body=b"ab")
            + packet(2, inherited=True, body=b"xyz")
            + packet(4, timestamp=250, body=b"")
            + packet(6, inherited=True, body=b"q")
        )
        frames = list(iter_frames(source))
        self.assertEqual([frame.index for frame in frames], [0, 1, 2, 3])
        self.assertEqual([frame.ptype for frame in frames], [8, 2, 4, 6])
        self.assertEqual(
            [frame.timestamp_ms for frame in frames],
            [100, 100, 250, 250],
        )
        self.assertEqual(
            [bytes(frame.payload) for frame in frames],
            [b"ab", b"xyz", b"", b"q"],
        )
        self.assertEqual([frame.header_length for frame in frames], [6, 2, 6, 2])
        self.assertEqual(
            [frame.explicit_timestamp for frame in frames],
            [True, False, True, False],
        )
        self.assertEqual(frames[0].start, 1)
        self.assertEqual(frames[0].end, 9)
        self.assertEqual(frames[1].offset, 9)
        self.assertTrue(all(frame.payload.readonly and frame.raw.readonly for frame in frames))
        with self.assertRaises(TypeError):
            frames[0].payload[0] = 0
        source[:] = b"\x00" * len(source)
        self.assertEqual(bytes(frames[0].payload), b"ab")

    def test_header_length_regression_vectors(self) -> None:
        explicit = next(iter_frames(bytes.fromhex("86 04 00 E8 03 00 00")))
        self.assertEqual(explicit.ptype, 4)
        self.assertEqual(explicit.header_length, 6)
        self.assertTrue(explicit.explicit_timestamp)
        self.assertEqual(explicit.timestamp_ms, 1000)
        self.assertEqual(explicit.length, 6)
        self.assertEqual(bytes(explicit.payload), b"")

        frames = list(
            iter_frames(
                bytes.fromhex("86 04 00 E8 03 00 00")
                + bytes.fromhex("84 14 00 AA BB")
            )
        )
        self.assertEqual(frames[0].timestamp_ms, 1000)
        self.assertEqual(frames[1].ptype, 4)
        self.assertEqual(frames[1].header_length, 2)
        self.assertFalse(frames[1].explicit_timestamp)
        self.assertEqual(frames[1].timestamp_ms, 1000)
        self.assertEqual(bytes(frames[1].payload), bytes.fromhex("AA BB"))
        self.assertEqual(frames[1].offset, 7)

    def test_unknown_time_until_first_explicit_timestamp(self) -> None:
        stream = packet(2, inherited=True, body=b"a") + packet(4, timestamp=7)
        frames = list(iter_frames(stream))
        self.assertIsNone(frames[0].timestamp_ms)
        self.assertEqual(frames[1].timestamp_ms, 7)

    def test_filter_resolves_time_before_filtering(self) -> None:
        stream = packet(4, timestamp=123) + packet(2, inherited=True, body=b"z")
        frames = list(iter_frames(stream, ptypes={2}))
        self.assertEqual(len(frames), 1)
        self.assertEqual(frames[0].index, 1)
        self.assertEqual(frames[0].ptype, 2)
        self.assertEqual(frames[0].timestamp_ms, 123)

    def test_prefix_boundaries(self) -> None:
        for length, width in ((127, 1), (128, 2), (8191, 2), (8192, 3)):
            header = bytes([4, 0]) + struct.pack("<I", 1)
            stream = encode_prefix(length) + header + bytes(length - len(header))
            frame = next(iter_frames(stream))
            self.assertIsInstance(frame, Frame)
            self.assertEqual(frame.prefix_width, width)
            self.assertEqual(frame.length, length)
            self.assertEqual(len(frame.payload), length - 6)

    def test_type_seven_is_opaque_and_reading_continues(self) -> None:
        stream = packet(7, timestamp=42, body=b"\x00opaque\xff") + packet(
            4, inherited=True, body=b"x"
        )
        frames = list(iter_frames(stream))
        self.assertEqual([frame.ptype for frame in frames], [7, 4])
        self.assertEqual(frames[0].timestamp_ms, 42)
        self.assertEqual(bytes(frames[0].payload), b"\x00opaque\xff")
        self.assertEqual(frames[1].timestamp_ms, 42)
        self.assertEqual(bytes(frames[1].payload), b"x")

        only_seven = list(iter_frames(stream, ptypes={7}))
        self.assertEqual([frame.index for frame in only_seven], [0])
        self.assertEqual(bytes(only_seven[0].payload), b"\x00opaque\xff")

    def test_end_marker_stops_and_type_one_continues(self) -> None:
        stream = (
            packet(1, timestamp=1)
            + packet(0, inherited=True)
            + b"\x00"
        )
        frames = list(iter_frames(stream))
        self.assertEqual([frame.ptype for frame in frames], [1, 0])
        self.assertEqual(bytes(frames[1].payload), b"")

    def test_unknown_ptype_is_preserved(self) -> None:
        frame = next(iter_frames(packet(5, timestamp=9, body=b"k")))
        self.assertEqual(frame.ptype, 5)
        self.assertEqual(bytes(frame.payload), b"k")

    def test_empty_stream_and_empty_filter(self) -> None:
        self.assertEqual(list(iter_frames(b"")), [])
        stream = packet(4, timestamp=1, body=b"x")
        self.assertEqual(list(iter_frames(stream, ptypes=set())), [])

    def test_malformed_inputs(self) -> None:
        cases = {
            "unknown_prefix": b"\x00",
            "truncated_prefix": b"\x40",
            "packet_too_short": b"\x81\x00",
            "packet_out_of_bounds": b"\x85\x14\x00",
            "truncated_header": b"\x82\x04\x00",
            "nonempty_control_body": b"\x87\x00\x00\x00\x00\x00\x00x",
        }
        for code, stream in cases.items():
            with self.subTest(code=code), self.assertRaises(ProtocolError) as caught:
                list(iter_frames(stream))
            self.assertEqual(caught.exception.code, code)
            self.assertIsInstance(caught.exception.offset, int)

        with self.assertRaises(ProtocolError) as caught:
            list(iter_frames(b"\x20\x00"))
        self.assertEqual(caught.exception.code, "truncated_prefix")

        with self.assertRaises(ProtocolError) as caught:
            list(iter_frames(b"\x83\x11\x00x"))
        self.assertEqual(caught.exception.code, "nonempty_control_body")

        with self.assertRaises(ProtocolError) as caught:
            list(iter_frames(b"\x83\x10\x00x"))
        self.assertEqual(caught.exception.code, "nonempty_control_body")

        with self.assertRaises(ProtocolError) as caught:
            list(iter_frames(b"\x85\x04\x00\x01\x02\x03"))
        self.assertEqual(caught.exception.code, "truncated_header")

    def test_buffer_errors_and_noncontiguous_view(self) -> None:
        with self.assertRaises(TypeError):
            list(iter_frames("not bytes"))

        stream = packet(4, timestamp=8, body=b"ok")
        padded = memoryview(b"pre" + stream + b"post")
        frame = next(iter_frames(padded[3:-4]))
        self.assertEqual(bytes(frame.payload), b"ok")
        self.assertTrue(frame.payload.readonly)

        interleaved = bytearray(len(stream) * 2)
        interleaved[::2] = stream
        frame = next(iter_frames(memoryview(interleaved)[::2]))
        self.assertEqual(bytes(frame.payload), b"ok")
        self.assertTrue(frame.payload.readonly)
        interleaved[:] = b"\x00" * len(interleaved)
        self.assertEqual(bytes(frame.payload), b"ok")


if __name__ == "__main__":
    unittest.main()
