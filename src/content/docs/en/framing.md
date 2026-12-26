---
title: MPI body framing
---

Offsets begin after the object reference and opcode. Bound reads by the outer packet and preserve packet order and the full reference.

## Reflection batches

| Opcode | Before reading the batch |
| --- | --- |
| F02D | Read one flag byte. Zero leads directly to a batch. One selects compression. |
| F0AA | Read a batch at +0. Observed batches have one record. |
| D136 | In the [101431 sequence](../versions/), flag 1 precedes a compressed batch. |

The compression envelope holds ULEB128 compressed byte count C, ULEB128 decoded byte count U and a C-byte Zstandard frame. Check the remaining length and cap output before decompression. Verify exactly U decoded bytes.

Read a little-endian u16 record count. Each record starts with a little-endian u16 length L excluding the length word. Bound a child reader to the next L bytes. Read its [object reference](../wire/) including any extension. The remaining bytes are object data. Resume at the child boundary. The final record must end at the batch boundary.

D136 can contain multiple records for the same entity. Preserve their order. Resolve extended references against full EIDs and lifetimes. Handle short references separately.

## Bit-length prefix

F073, F074, F09A, F0AB, F0DB and F122 start with a ULEB128 bit count N followed by exactly `ceil(N / 8)` bytes. Consume only N bits. Unused bits in the last byte of F073, F0AB and F0DB can be nonzero.

- **F09A** uses the signed length below.
- **F122** begins the child with a flag byte. Zero precedes plain data. One precedes C, U and a Zstandard frame. Validate each branch separately.
- **F0DB** groups are documented under [weapon positions](../weapons/).

## F09A plain and LZ4 branches

The outer ULEB128 count N includes the inner length word. Observed child streams end on a byte boundary. Read a signed little-endian i32 S at the child start and treat the remaining bytes as a single block.

| Condition | Read | Check |
| --- | --- | --- |
| S < 0 | Plain bytes | `−S = N − 32` |
| S > 0 | Raw LZ4 block with output size derived from S | `8 × decoded bytes = S` |
| S = 0 | Preserve the unresolved branch | Pending verification |

Check that N is at least 32 and fits in the parent. Bound decompression output and require a multiple of eight for the absolute value of S in these layouts. Equal body lengths can select different branches. The decoded fields remain under study.

## D039 deferred creation

Read one flag byte and preserve the following two raw bytes. For the observed flag 1 branch, read C, U and the Zstandard frame from +3. With flag 0, the little-endian u16 at +1 sometimes equals the number of bytes remaining at +3. Counterexamples leave the inner record boundaries open.
