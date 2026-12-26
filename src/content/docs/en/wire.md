---
title: WRPL container, framing and MPI encoding
---

## File layout

For versions `101404` and `101421`, offsets are absolute and ranges are half-open. Read fixed-width integers in little-endian order.

| Offset | Content |
| --- | --- |
| 684 | `u32 R` gives the results offset |
| 748 | `u16 S` gives the settings length in bytes. Bytes 750 and 751 must both be zero for this layout |
| 1234 | Settings FAT BLK, `S` bytes |
| `1234 + S` | One Zstandard frame ending just before `R`. Decompress it into a continuous packet stream |
| `R` | Results FAT BLK through EOF |

Check `1234 + S ≤ R ≤ file size`.

Both FAT BLKs start with `0x01`. Counts, byte lengths and indices use ULEB128. Each byte contributes seven low bits, least significant group first. Bit 7 signals another byte.

1. Read the name count, name area length and zero-separated names.
2. Read the block count, parameter count and parameter data length.
3. Read that many data bytes, then one 8-byte descriptor per parameter.
4. For each block, read the name index, parameter count and child count. If the child count is positive, read the first child index.

## Packet stream

At frame offset `p`, read prefix bytes `f`, `b1`, `b2` as needed. Length `N` counts the header and body only.

| First byte | Prefix bytes `w` | `N` |
| --- | ---: | --- |
| `1xxxxxxx` | 1 | `f & 127` |
| `01xxxxxx` | 2 | `(f & 63) × 256 + b1` |
| `001xxxxx` | 3 | `(f & 31) × 65536 + b1 × 256 + b2` |

Reject unknown or truncated prefixes. Set `start = p + w` and `end = start + N`. Check that the packet fits in the stream and has at least two bytes. Read `t` at `start` and compute `ptype = t & 0xEF`.

- If `t & 0x10` is zero, require a 6-byte header. Read the replay time in milliseconds as a little-endian `u32` at `start + 2`.
- Otherwise the header is 2 bytes. Inherit the previous frame’s time across packet types. Time is unknown until the first explicit timestamp.

Resolve time before filtering. For header length `h`, require `N ≥ h`. The body `B` spans `[start + h, end)` and may be empty. The next frame starts at `end`.

| `ptype` | Body |
| ---: | --- |
| 0 | Empty, end of stream |
| 1 | Empty, continue reading |
| 2 | Motion records grouped in a bitstream. Preserve the bit cursor across groups |
| 3 | Chat, two strings each prefixed by a `u8` byte length, then a variable tail |
| 4 | Dagor MPI |
| 6 | ECS, control code at `B[0]` |
| 8 | Opening packet, use the body length derived from the frame |

## Dagor MPI

Read the object reference starting with a little-endian `u16 r` at `B[0]`. Consume one additional ULEB128 value only when `(r & 0x7FF) == 0x7FF` and `r != 0xFFFF`. Read the next `u16` as the message ID. Parameters follow the ID.

The following layout is verified for `0xF058`, `0xF056` and `0xF157` with reference bytes `02 58`, and for `0xF0BD` after decoding its variable-length reference.

1. At parameter offset 0, read a `u16` offset to the size table, relative to the parameter start.
2. At offset 2, read a ULEB128 mask. Visit set bits from low to high. Each bit index is a field ID with one size entry.
3. Read a 3-bit code per entry. Codes 1–7 map to 1, 8, 16, 32, 64, 96 and 128 bits respectively. Code 0 introduces a variable-length width.
4. Read field bits after the mask in the same order. Rounding the end of the data up to a byte boundary must yield the size table offset.

Sources in the WTACRP — *File-Container*, *Packet-Framing*, *Packet-Types*, *Dagor-MPI*.
