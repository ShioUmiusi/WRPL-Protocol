---
title: Byte pairs
---

[Type 2 · FM](../) / First group, step 13

Read `m = byte()`. Then read `m` pairs of two bytes, for `16 * m` bits. If `m` is nonzero, read one extra trailing byte. The pairs and the trailing byte are opaque. No valid checked record has a nonzero `m`; the nonzero pair payload and its trailing byte are unexercised and rest only on reader implementation.

The block spans 8 bits for m = 0 and 16 + 16m bits otherwise. For example, m = 2 takes 48 bits including the count. Read the four-bit [target count](../designation/) immediately afterwards.
