---
title: ECS entities and messages
---

The class headers below apply to the layouts in `101404` and `101421`. In [version 101431](../versions/), `0x88` can carry script events.

After removing the type 6 packet header, read the control byte at offset `+0`. All offsets below are relative to that byte.

| Operation | Plain | LZ4 block starts at |
| --- | --- | --- |
| Create | `0x24` at `+1` (body) | `0x25` at `+1` |
| Replicate | `0x22` at `+5` (body) | `0x23` at `+5` |
| Standalone message | `0x20` | `0x21` immediately after the class header |

## Server EID

Read `f` as a little-endian u16. Use the first matching row. For four bytes, read the entire EID as a little-endian u32 `v`, including the first two bytes.

| Condition | Bytes | Index | Generation |
| --- | ---: | --- | --- |
| `f & 1` | 2 | `f >>> 2` | `(f >>> 1) & 1` |
| `f & 2` | 3 | `f >>> 2` | `thirdByte + 2` |
| Otherwise | 4 | `(v >>> 2) & 0xFFFFF` | `v >>> 22` |

## Lifecycle

Start each match with an empty active map keyed by `(index, generation)`. Process packets in recording order, including ties in timestamp.

- **Create** — Read `u8 + 1` records from the decoded body. Each contains an EID, a ULEB128 byte length and a block starting with a ULEB128 template ID. Register the EID and advance by the declared block length even if component decoding fails.
- **Templates** — On first use, read the name, a little-endian u16 component count and ULEB128 component indices. Keep the two raw u32 values following each new index. Reuse definitions within the match.
- **Destroy** — For `0x26`, read the count as `u8 + 1` at `+1`. Remove each full EID listed from `+2` onward.

## Replication

1. Read a 16-bit sequence number from the decoded body. A zero presence bit ends the stream. A one precedes a server EID and a ULEB128 byte length `n`.
2. Set `end = currentBit + 8 * n`. Within that limit, each one bit introduces a ULEB128 server component index and a typed value. Check the index against the active entity’s template. A zero flag ends the component list.
3. Allow fewer than eight trailing padding bits. If a value cannot be decoded, skip to the validated block end. Read the next entity flag at `end` without byte alignment. Reject lengths that exceed the parent stream.

## Standalone messages

Read the recipient EID at `+1`, then preserve the raw class byte, including parity and possible padding. Interpret the payload by recipient template and protocol version. The recipient can differ from the event source or target. At this position, `0x22` is a class header.

For raw headers `0x12`, `0x18`, `0x22`, `0x5A`, `0x6A` and `0x82`, a nested bitstream starts at the decoded payload start. For `bomb` headers `0x14` and `0x30`, preserve five payload bytes first.

Read the ULEB128 bit count `n`, align to a byte and advance the parent by `ceil(n / 8)` bytes. Limit the child to `n` bits. Read bits most significant first and fixed-width multibyte scalars little-endian.
