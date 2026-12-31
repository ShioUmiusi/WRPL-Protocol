---
title: Second group and padding
---

[Type 2 · FM](../) / After the first group

Let `R` be the number of payload bits remaining immediately after the first-group `0x7FF` terminator. Apply these checks in order before reading any second-group identifier.

1. If `R < 96`, the packet is incomplete relative to the second-group format. Do not treat it as a complete second group. No valid checked record exercises this case; the classification rests on the format bound.
2. Otherwise skip exactly 96 opaque bits and let `T = R - 96`.
3. If `T < 8`, no second group is present. The `T` remaining bits are tail padding. Checked records show zero padding, which is not a mandatory zero rule.
4. If `8 <= T < 16`, the remainder cannot hold the 16-bit terminator. It is truncated relative to the second-group format and is not a successfully parsed second group. Whether it is a truncated second group or an unknown tail remains undetermined. No valid checked record exercises this interval; this is a format-based classification, not an observed outcome.
5. If `T >= 16`, read records until the terminator.

| Part | Width | Rule |
| --- | ---: | --- |
| Identifier | 16-bit little-endian | `0x7FFF` terminates the group and has no payload. |
| Non-terminal payload | 72 bits | Read after every other identifier. Each non-terminal record is 88 bits in total. |
| Tail padding | 0–7 bits | Remaining bits after the terminator. Checked records show zero values. A clean parse leaves no more than seven bits. Nonzero padding and more than seven remaining bits are unexercised by valid checked records and rest only on reader behavior. |

A terminator as the first identifier yields a terminal-only group. End of input before a complete identifier or payload is a truncated parse. More than seven bits after the terminator is not a clean group boundary. All of these cases remain distinct from a first-group parse failure. No valid checked record exercises a terminal-only group, identifier or payload truncation, nonzero padding or more than seven trailing bits; those cases rest on format bounds or reader behavior rather than replay observation.

Non-terminal identifiers observed in checked records fit in 11 bits. An identifier can equal a `position`, `noData` or `skip` UID from the same packet, or it can match none of them. A packet can contain multiple records. The second group is not a simple repetition of first-group UIDs, and set overlap alone does not establish ground, air or weapon ownership. The 72-bit payload remains opaque here.

Never infer that the second group is absent from a failed first-group parse. Conversely, a clean first-group parse and a valid terminator do not assign a semantic identity to second-group records or establish radar lock.
