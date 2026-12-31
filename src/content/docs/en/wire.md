---
title: WRPL container, framing and MPI encoding
---

## File layout

For versions `101404`, `101421` and `101431`, offsets are absolute and ranges are half-open. Read fixed-width integers in little-endian order. Before using any fixed offset, identify the container:

| Offset or range | Content |
| --- | --- |
| `0` | `u32` magic, little-endian `0x1000ACE5` (bytes `E5 AC 00 10`) |
| `4` | `u32` file version, little-endian |
| `[0, 1224)` | Fixed file header, 1224 bytes |

Reject a file whose magic does not match. The current `2.63.0.50` build writes replay version `101431`, and its header reader accepts only that version. The container offsets above are verified for `101404`, `101421` and `101431`; do not silently apply them to an unknown version. Version-dependent behavior is listed under [version differences](../versions/).

| Offset | Content |
| --- | --- |
| 684 | `u32 R` gives the results offset |
| 748 | `u16 S` gives the settings length in bytes. Bytes 750 and 751 must both be zero for this layout |
| 1234 | Settings FAT BLK, `S` bytes |
| `1234 + S` | One Zstandard frame ending just before `R`, starting with magic bytes `28 B5 2F FD` (little-endian `0xFD2FB528`). Decompress it into a continuous packet stream |
| `R` | Results FAT BLK through EOF |

Check `1224 ≤ 1234 + S ≤ R ≤ file size` and verify the Zstandard magic before decompressing.

Both FAT BLKs start with `0x01`. Counts, byte lengths and indices use ULEB128. Each byte contributes seven low bits, least significant group first. Bit 7 signals another byte.

1. Read the name count, name area length and zero-separated names.
2. Read the block count, parameter count and parameter data length.
3. Read that many data bytes, then one 8-byte descriptor per parameter.
4. For each block, read the name index, parameter count and child count. If the child count is positive, read the first child index.

## Packet stream

The one-, two- and three-byte prefix forms are verified in replay traffic for versions `101404`, `101421` and `101431`. The current `2.63.0.50` writer implements all five forms below; the four- and five-byte branches rest on that writer and synthetic boundary vectors. At frame offset `p`, read `f` and the following bytes required by its leading bits. Length `N` counts the header and body only.

| First byte | Prefix bytes `w` | `N` |
| --- | ---: | --- |
| `1xxxxxxx` | 1 | `f & 127` |
| `01xxxxxx` | 2 | `(f & 63) × 256 + b1` |
| `001xxxxx` | 3 | `(f & 31) × 65536 + b1 × 256 + b2` |
| `0001xxxx` | 4 | `(f & 15) × 16777216 + b1 × 65536 + b2 × 256 + b3` |
| `00000000` | 5 | Big-endian `u32` formed by `b1`–`b4` |

The current writer selects the forms at these `N` ranges: `0..63`, `64..8191`, `8192..1048575`, `1048576..134217727`, and `134217728..268435456`. The final form writes `0x00` followed by a big-endian `u32(N)`.

Reject unknown or truncated prefixes. Set `start = p + w` and `end = start + N`. Check that the packet fits in the stream and has at least two bytes. Read `t` at `start` and compute `ptype = t & 0xEF`.

- If `t & 0x10` is zero, require a 6-byte header. Read the replay time in milliseconds as a little-endian `u32` at `start + 2`.
- Otherwise the header is 2 bytes. Inherit the previous frame’s time across packet types. Time is unknown until the first explicit timestamp.

The header length is therefore exactly 6 bytes for an explicit timestamp and exactly 2 bytes for an inherited timestamp. A 5-byte header is invalid. Resolve time before filtering. For header length `h`, require `N ≥ h`. The body `B` spans `[start + h, end)` and may be empty. The next frame starts at `end`.

Synthetic regression vectors, with prefix included:

- `86 04 00 E8 03 00 00` has `N = 6`, `ptype = 4`, explicit timestamp `1000` ms and an empty body.
- `84 14 00 AA BB` has `N = 4`, `ptype = 4`, inherits the preceding timestamp and has body `AA BB`.

| `ptype` | Body |
| ---: | --- |
| 0 | Empty, end of stream |
| 1 | Empty, continue reading |
| 2 | Motion records grouped in a bitstream. Preserve the bit cursor across groups |
| 3 | Chat or system message. Three strings have 7-bit continuation length prefixes; an intervening byte and two flags follow the first two strings. |
| 4 | Dagor MPI |
| 5 | Next replay segment ID as one 16-bit value |
| 6 | ECS, control code at `B[0]` |
| 7 | Replay snapshot with an inner byte-length-prefixed payload. Preserve uninterpreted inner fields. |
| 8 | Opening packet, use the body length derived from the frame |

Do not discard an uninterpreted body or treat it as stream corruption. Other unlisted type values likewise have no body layout assigned on this page and should be preserved as opaque until a rule is verified.

## Python reference iterator

The public repository provides a dependency-free [Python framing iterator](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/framing.py) and its [synthetic tests](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_framing.py). It consumes an already decompressed packet stream:

```python
from framing import iter_frames

# Synthetic stream: explicit timestamp 1000 ms, then an inherited timestamp with body AA BB.
packet_stream = bytes.fromhex("86 04 00 E8 03 00 00 84 14 00 AA BB")
for frame in iter_frames(packet_stream, ptypes={4}):
    print(frame.index, frame.timestamp_ms, frame.payload.hex())
```

The iterator restores timestamps before filtering, returns read-only `memoryview` payloads and raises `ProtocolError` for malformed framing. It implements the one-, two- and three-byte prefix forms above; the four- and five-byte branches are not implemented in that example. Run the tests from `examples/python` with `python -m unittest discover`.

## Dagor MPI

Read the object reference starting with a little-endian `u16 r` at `B[0]`. Consume one additional ULEB128 value only when `(r & 0x7FF) == 0x7FF` and `r != 0xFFFF`. Read the next `u16` as the message ID. Parameters follow the ID.

The following layout is verified for `0xF058`, `0xF056` and `0xF157` with reference bytes `02 58`, and for `0xF0BD` after decoding its variable-length reference.

1. At parameter offset 0, read a `u16` offset to the size table, relative to the parameter start.
2. At offset 2, read a ULEB128 mask. Visit set bits from low to high. Each bit index is a field ID with one size entry.
3. Read a 3-bit code per entry. Codes 1–7 map to 1, 8, 16, 32, 64, 96 and 128 bits respectively. Code 0 introduces a variable-length width.
4. Read field bits after the mask in the same order. Rounding the end of the data up to a byte boundary must yield the size table offset.
