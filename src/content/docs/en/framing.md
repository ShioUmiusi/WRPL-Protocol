---
title: MPI body framing
---

Offsets begin after the object reference and opcode. Bound reads by the outer packet and preserve packet order and the full reference.

## Reflection batches

| Opcode | Before reading the batch |
| --- | --- |
| F02D | Read one flag byte. Zero leads directly to a batch; checked value 1 selects compression. Other values remain undetermined. |
| F0AA | Read a batch at +0. Observed batches have one record. |
| D136 | In the [101431 sequence](../versions/), checked flag 1 precedes a compressed batch. Other values remain undetermined. |

The compression envelope holds ULEB128 compressed byte count C, ULEB128 decoded byte count U and a C-byte Zstandard frame. Check the remaining length and cap output before decompression. Verify exactly U decoded bytes.

Read a little-endian u16 record count. Each record starts with a little-endian u16 length L excluding the length word. Bound a child reader to the next L bytes. Read its [object reference](../wire/) including any extension. The remaining bytes are object data. Resume at the child boundary. The final record must end at the batch boundary.

D136 can contain multiple records for the same entity. Preserve their order. Resolve extended references against full EIDs and lifetimes. Handle short references separately.

## Bit-length prefix

F073, F074, F09A, F0AB, F0DB and F122 start with a ULEB128 bit count N followed by exactly `ceil(N / 8)` bytes. Consume only N bits. Unused bits in the last byte of F073, F0AB and F0DB can be nonzero.

- **F09A** uses the signed length below.
- **F122** begins the child with a flag byte. Zero precedes plain data. One precedes C, U and a Zstandard frame. Other flag values remain undetermined. Validate each branch separately.
- **F0DB** groups are documented under [weapon positions](../weapons/).

## F09A plain and LZ4 branches

The outer ULEB128 count N includes the inner length word. Observed child streams end on a byte boundary. Read a signed little-endian i32 S at the child start and treat the remaining bytes as a single block.

| Condition | Read | Check |
| --- | --- | --- |
| S < 0 | Plain bytes | `−S = N − 32` |
| S > 0 | Raw LZ4 block with output size derived from S | `8 × decoded bytes = S` |
| S = 0 | Preserve the unresolved branch | Pending verification |

Check that N is at least 32 and fits in the parent. Bound decompression output and require a multiple of eight for the absolute value of S in these layouts. Equal body lengths can select different branches. The decoded fields remain under study.

Recomputation gives a fixed 12-byte tail. Let `i` be the decoded body length minus 12, `L` the signed little-endian i32 at the start of the tail, and `A` and `B` the next two little-endian u32 values. The following constraints are verified:

- For `S > 0`, `L = 8i`; for `S < 0`, `L = ~(8i)`, the 32-bit signed bitwise complement (`−8i−1` when `i > 0`, and `−1` when `i = 0`).
- `B > A`. Across adjacent packets for the same object, `B` stays unchanged or increases by one; when `B` is unchanged, `i = 0`.
- For `S < 0`, the `i` bytes are 3-byte entries: a little-endian u16 index `x` followed by one value byte `v`. Verified: `i` is a multiple of three, `x` is strictly increasing, and `x` is less than the current baseline body length, which is set by the most recent `S > 0` branch.

Counterexamples and limits:

- Adjacent plain deltas with the same `A` do not always form a superset: a later delta can omit an index present in the earlier one. Equal `A` therefore does not establish monotonic accumulation.
- Applying a plain delta to the previous full snapshot (the body from the most recent `S > 0` branch) does not always move the result closer to the next full snapshot. Some bytes already matching the next snapshot are overwritten by the delta, while other bytes are corrected. A delta cannot be assumed to improve reconstruction, and its values cannot be treated directly as final field values.
- Treating a value byte as a bytewise complement, XORing it with the prior byte at the same index, or XORing it with a fixed mask does not establish a better reconstruction rule. These transforms leave exact snapshot recovery unchanged and agree with the next full snapshot on fewer bytes than leaving the prior snapshot untouched. Correcting an occasional changed byte does not offset the unchanged bytes they damage.
- Scattered hits from offset searches do not establish field semantics. The meanings of `A` and `B`, the fields addressed by the indices, and the interpretation of `v` remain guesses. Only the layout, formulas and constraints above are verified; the `S = 0` branch remains unresolved.

## D039 deferred creation

Read one flag byte and preserve the following two raw bytes. For the observed flag 1 branch, read C, U and the Zstandard frame from +3. With flag 0, the little-endian u16 at +1 sometimes equals the number of bytes remaining at +3. Counterexamples leave the inner record boundaries open.
