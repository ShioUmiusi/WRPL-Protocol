---
title: Frame header and type index
---

Read each frame in the [decompressed stream](../wire/). The writer rules below apply to 101431 (2.63.0.50).

## WRPL outer frames

Each frame is `prefix + header + payload`. The prefix encodes byte count `N`, which includes the header and byte-aligned payload and excludes the prefix. The native writer rounds the written bit count up to whole bytes before emitting the prefix. `N` therefore does not preserve how many bits in the final payload byte are valid; the body framing must supply that boundary.

The native writer selects a 1–5 byte prefix by `N`:

| Writer `N` range | Prefix bytes | Prefix |
| --- | ---: | --- |
| `0..63` | 1 | `10xxxxxx`, `0x80 + N` |
| `64..8,191` | 2 | `01xxxxxx b1`, `0x40 + (N >> 8)`, `N & 0xff` |
| `8,192..1,048,575` | 3 | `001xxxxx b1 b2`, `0x20 + (N >> 16)`, `(N >> 8) & 0xff`, `N & 0xff` |
| `1,048,576..134,217,727` | 4 | `0001xxxx b1 b2 b3`, `0x10 + (N >> 24)` followed by three big-endian bytes |
| `134,217,728..268,435,456` | 5 | `00` followed by big-endian `u32` `N` |

The 2–4 byte bit patterns have greater numeric capacity than the ranges the native writer emits. The table states the writer's selection thresholds and does not by itself establish whether a reader rejects noncanonical encodings. The 4- and 5-byte branches exist in the native writer even though the packet-stream observations on the [file format and framing](../wire/) page use only 1–3 byte forms.

### Type and timestamp header

Immediately after the prefix, the native writer emits a little-endian 16-bit type word. Bit 4 (`0x10`) is the timestamp-inheritance flag. On the first record or when the timestamp differs from the previous emitted timestamp, it writes the low type byte, a zero high byte and a little-endian `u32` timestamp, giving a 6-byte header. When the timestamp is unchanged, it writes only `type | 0x10` in two bytes and inherits the previous timestamp, giving a 2-byte header. The base type is `word & ~0x10`, or `t & 0xEF` in the first header byte.

## Dispatch by ptype

| ptype | Dictionary | Body |
| ---: | --- | --- |
| `0` | [End of stream](../frames/#control) | Empty body. Stop. |
| `1` | [Continue](../frames/#control) | Empty body. Read the next frame. |
| `2` | [FM dictionary](../fm/) | UID entries, state blocks and optional second group |
| `3` | [Chat and system messages](../frames/chat/) | Sender, text, control byte, two flags and a third string |
| `4` | [Dagor MPI](../mpi/encoding/) | Object reference → message ID → parameters |
| `5` | [Next segment](../frames/segment/) | Little-endian u16 segment ID |
| `6` | [ECS entities and messages](../entities/) | Control byte → replication or message data |
| `7` | [Replay snapshot](../frames/snapshot/) | Table → entity groups → length-bounded snapshots |
| `8` | [Opening record](../frames/#control) | Read to the declared frame boundary. |

Other type values remain unassigned on this page and should be preserved as opaque.

<a id="control"></a>

## Control records · 0, 1 and 8

Types 0 and 1 have empty bodies. Stop at 0 and continue after 1. Type 8 comes from the recording start path. The file magic and version are in the [container header](../wire/). Use the declared frame length for the opening body.
