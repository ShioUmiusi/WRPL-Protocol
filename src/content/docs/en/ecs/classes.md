---
title: ECS message classes
---
Type 6 · `ecs.control.0x20` (plain) or `ecs.control.0x21` (LZ4). Read the recipient server EID at `+1`, then preserve the complete raw header byte. For `0x21` decompress only the bytes after it. Index `ecs.class` by build, direction, [recipient template](../templates/) and raw header.

Keep build, recipient template, raw header and encoding (plain or LZ4) separate when grouping observations. The same build and header can match different recipient templates, and a header can recur in another build. Do not mix plain and LZ4 observations when validating a layout. If the recipient template is unknown, keep it unknown; a matching build, header or encoding does not justify coercing it to a known template.

In [version 101431](../../versions/), header `0x88` can carry script events. The table below covers layouts in 101404 and 101421.

## Verified boundaries and observed meanings

Offsets and lengths include the raw header at `+0` and use decoded bytes. Scalars are little-endian. Layouts are **verified** within the documented contexts. Native class names remain **hypotheses**.

| Recipient | Raw header | Layout |
| --- | --- | --- |
| Various | `0x12`, `0x18`, `0x22`, `0x5A`, `0x6A`, `0x82` | Nested bitstream at `+1`. Unit `0x82` starts the child with `eventType`, consistent with `DasEventMsg`. |
| `bomb` | `0x14`, `0x30` | Keep five prefix bytes. Read the bitstream at `+6`. |
| `tank` | `0xA0`, `0xA6` | 7 B · `+1 u32` part key, `+5 u16` state (candidate alias `hpFixed`). |
| `tank` | `0xAA`, `0xAC` | 9 B · `+1 u32` part key, `+5 f32` relative recovery. |
| `tank` | `0x88` | 14 B · tool count, delay, time left and repair restrictions. |
| `tank` | `0x8E` | 33 B · part, fire parameters, possible source and position. |
| `msg_sink` | `0xAA`, `0xA6` | `02` or `03` starts the payload. Applying the tank part layout misreads this branch. |

Read a ULEB128 bit count `n`, align and reserve `ceil(n/8)` bytes. Limit the child to `n` bits, MSB first. Check the end and the inner schema. Shifting the start one byte can still give an exact end. At control offset zero, `0x22` selects [replication](../components/).

## Class table limits

Dagor sorts unsigned FNV-1 name hashes by direction and uses table indices. Inner script events use FNV-1a. Both six ID bits plus parity and padding, and seven plus parity fit the observed headers. The exact width is **unknown**. Parity equals the population count modulo two. Header parity alone does not distinguish the mapped class entries, so use it as a table constraint rather than a class selector.

The engine can send `u16 0xFFFF` on agreement or `u16 count`, `count × u32` hashes and `u16 incomingCnt`. Isolated `FF FF` or a single matching hash cannot establish that a replay contains this exchange.
