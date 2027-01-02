---
title: Object references and field encoding
---

[Look up MPI recording rules, playback dispatch and state writes](../replay/)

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

## Type 4 recording and playback

In client build 2.63.0.54, **encoding a message does not guarantee its inclusion in WRPL**. The recorder checks a per-message predicate, an object exclusion condition and writer availability. The internal source tag occupies no byte in the type 4 body.

| Recorder context | B065, B08B, B0CE, B0DC, B145 | F0DB |
| --- | --- | --- |
| No network context, ordinary mode | Pass the first check | 0xFF only |
| Network context, role flag clear, ordinary mode | All rejected | 0xFA or 0xFF |
| Network context, role flag set, ordinary mode | 0xFA passes directly, other tags require object checks | 0xFA or 0xFF |
| Replay mode check active | 0xFE only | 0xFE only |

Values in this table are internal source tags. In ordinary mode the local B065 and B0DC constructors use 0xFF without network context, 0xFA with the role flag set, or the local entry index with a fallback of 0xFF when the flag is clear. In the last case even a constructed input fails the second row. An absent message alone cannot identify the mode of an earlier recording.

With the role flag set, B0CE, B0DC and B145 can match the short object reference against either of two units associated with the source entry. B08B compares the resolved entry. B065 can perform another object lookup after a failed standard match. A null lookup can pass directly, while a successful lookup leads to another association comparison. After the first check, an enabled exclusion rule still skips objects whose valid nonzero extended identifier equals the excluded value.

### State restored during playback

- **Type 4** follows the frame clock. After decoding, the player sets source 0xFE in memory and dispatch time to frame milliseconds × 0.001 seconds. It resets dispatch time to −1 afterwards. Do not consume an extra source byte from the file.
- **Type 2** resolves the aircraft by unit index and applies motion state and a normalized attitude quaternion. The designation branch reads a four-bit count, rejects values above eight and reads the entries. This path provides no verified B065 weapon axes.
- **F0DB** applies motion and guidance state by projectile reference. A nested guidance block goes to an existing runtime object only when the incoming time is at least the stored time. Consumption must match the declared bit length. Otherwise the block is skipped. In the inspected clock update, a negative previous time gives float32(1/48) seconds. Otherwise the interval is float32(new time − previous time). This is not a universal integration step.
- **Automatic control** restores the four vectors only with the corresponding tail and an existing controller. When automatic aiming is enabled or the forced interval has not ended, the update can recompute two components from the vectors and projectile state. One operated branch also requires a valid carrier reference and active control and scales each component as command = f(axis × f(maxAxisValues / 128)), where f rounds to float32. This does not establish that a player sent those same manual commands.

Distinguish received inputs, receiver interpolation, snapshots and automatic calculations. Missing control messages leave manual input unknown.
