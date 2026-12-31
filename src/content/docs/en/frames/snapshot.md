---
title: 7 · Replay snapshot
---

Type 7 starts with a table of u32 pairs bracketed by two equal u32le byte lengths. A u16 counts entries in the first group. Each entry starts with a zero byte and an entity ID. For a nonempty snapshot read `ULEB128(ceil(bits / 8))` and that many bytes. Later groups require separate layouts.

Bound the table and each entity snapshot by the [outer frame](../../frames/). For a table of N pairs, both length words equal 8 × N, excluding the words themselves. A 17-bit inner snapshot occupies three bytes. Preserve remaining groups up to the frame end.
