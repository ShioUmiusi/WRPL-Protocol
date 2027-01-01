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

## Decode the actual mask

The [Python table reader](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/mpi_table.py) starts `read_table(body)` after the ID and checks both descriptor and data endpoints. Use it only for confirmed table branches. Raw values preserve stream order. For unaligned multibyte integers, recover consecutive bytes MSB first and then interpret them as little endian.

| ID | Layout | Read rule |
|---|---|---|
| F126 | 0x02 / 0x06 | 0x02 carries just the request bit. With 0x06, read the i32 trigger at bit 25. |
| D08E | 0x0E / 0x1E | Only 0x1E carries direction #4. Distinguish omission from an explicit zero vector. |
| F030 | 0x3FE / 0xFFE | Ends at #9 or #11 respectively. |
| F058 | 0x3FE, 0x7FE, 0xFFE, 0x1FFE, 0x1FFFE | Ends at #9, #10, #11, #12 or #16 respectively. |

These layouts span versions. Omission consumes no data bits and does not imply a zero reset. When a reader skips a write, the destination retains its value. Consult the field table for fresh object defaults. Historical consumer behavior needs separate verification.
