---
title: Object references and field encoding
---

For type 4, B is the body after the [frame header](../../frames/). Look up the [message ID](../../reference/mpi-index/) before choosing the [body layout](../../framing/).

Read the object reference starting with a little-endian `u16 r` at `B[0]`. Consume one additional ULEB128 value only when `(r & 0x7FF) == 0x7FF` and `r != 0xFFFF`. Read the next `u16` as the message ID. Parameters follow the ID.

The following layout is verified for `0xF058`, `0xF056` and `0xF157` with reference bytes `02 58`, and for `0xF0BD` after decoding its variable-length reference.

1. At parameter offset 0, read a `u16` offset to the size table, relative to the parameter start.
2. At offset 2, read a ULEB128 mask. Visit set bits from low to high. Each bit index is a field ID with one size entry.
3. Read a 3-bit code per entry. Codes 1–7 map to 1, 8, 16, 32, 64, 96 and 128 bits respectively. Code 0 introduces a variable-length width.
4. Read field bits after the mask in the same order. Rounding the end of the data up to a byte boundary must yield the size table offset.
