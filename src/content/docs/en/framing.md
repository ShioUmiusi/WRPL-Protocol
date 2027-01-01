---
title: MPI body framing
---

<a id="wrpl-outer-frames"></a>

For type 4, first read the [object reference and message ID](../mpi/encoding/). See [outer frames](../frames/) for the shared packet header.

Offsets begin after the object reference and opcode. Bound reads by the outer packet and preserve packet order and the full reference.

## Reflection batches

| Opcode | Before reading the batch |
| --- | --- |
| F02D | Read one flag byte. Zero leads directly to a batch; checked value 1 selects compression. Other values remain undetermined. |
| F0AA | Read a batch at +0. Observed batches have one record. |
| D136 | In the [101431 sequence](../versions/), checked flag 1 precedes a compressed batch. Other values remain undetermined. |

The compression envelope holds ULEB128 compressed byte count C, ULEB128 decoded byte count U and a C-byte Zstandard frame. Check the remaining length and cap output before decompression. Verify exactly U decoded bytes.

Read a little-endian u16 record count. Each record starts with a little-endian u16 length L excluding the length word. Bound a child reader to the next L bytes. Read its [object reference](../mpi/encoding/) including any extension. The remaining bytes are object data. Resume at the child boundary. The final record must end at the batch boundary.

D136 can contain multiple records for the same entity. Preserve their order. Resolve extended references against full EIDs and lifetimes. Handle short references separately.

## MPI bit-length prefix

F073, F074, F09A, F0AB, F0DB and F122 start with a ULEB128 bit count N followed by exactly `ceil(N / 8)` bytes. Consume only N bits. Unused bits in the last byte of F073, F0AB and F0DB can be nonzero.

- **F09A** uses the signed length below.
- **F122** begins the child with a flag byte. Zero precedes plain data. One precedes C, U and a Zstandard frame. Other flag values remain undetermined. Validate each branch separately.
- **F0DB** groups are documented under [weapon positions](../weapons/).

## F0AB candidate record framing

The following record rule is one candidate that was found by searching the current corpus. Other tail-width rules close the same observed packets, so the boundaries are not uniquely identified. It has not been validated on a fresh set of replays held out before the rule was chosen. Treat it as a reproducible working hypothesis, not as a confirmed protocol requirement.

After the outer bit-length prefix, start a bit cursor at 0 and read records until the cursor reaches N bits:

1. Read a ULEB128 value `A` from the current bit position; let `k` be its ULEB128 byte count.
2. Read 32 raw bits `W`. Let `t` be the fourth byte of `W` in stream order.
3. For `t = 0x00`, read no extra bytes. For `t` in `0x40`–`0x7f`, read two 8-bit values `x` and `y`. Other `t` values remain unresolved.
4. Read one bit `z`. Only `z = 0` has been observed. A nonzero value is untested, not a defined rejection rule.

The candidate record length is `8k + 32 + 1` bits or `8k + 32 + 16 + 1` bits. The final record must end exactly at bit N. A reader must bound every variable-width read by the parent packet and by N, and reject truncation or overflow instead of reading past them. The outer byte may contain bits above N in its final byte, and those unused bits can be nonzero. They lie outside the bit-length prefix and must not be required to be zero or interpreted as record data. Likewise, the observed zero terminator and the observed `t` ranges do not establish mandatory reserved-bit rules or rejection of all other values. The operational meanings of `A`, `W`, `x`, `y` and `z` remain unresolved.

The **experimental** Python reader `experimental_f0ab.py` parses one complete candidate message body, including the outer ULEB128 bit-length prefix and excluding the F0AB opcode. It implements only the fitted rule above. The synthetic message below has one short record with `A = 1`, `W = 0xA1B2C300` and `z = 0`; the fields are kept as opaque numbers:

```python
from experimental_f0ab import parse_message

# Synthetic candidate message: one short record, A = 1, W = 0xA1B2C300, z = 0.
message = bytes.fromhex("29 01 A1 B2 C3 00 00")
parsed = parse_message(message)
print(parsed["record_count"], parsed["short_records"], parsed["long_records"])  # 1 1 0
record = parsed["records"][0]
print(record["a"], hex(record["w"]), record["z"])  # 1 0xa1b2c300 0
```

## F09A plain and LZ4 branches

After unpacking, split off the final 12 bytes before parsing the [delta and acknowledgement](../mpi/members/#f09a). The outer sign selects compression. A separate signed word in this trailer selects byte replacement or the full/XOR path.

The outer ULEB128 count N includes the inner length word. Observed child streams end on a byte boundary. Read a signed little-endian i32 S at the child start and treat the remaining bytes as a single block.

| Condition | Read | Check |
| --- | --- | --- |
| S < 0 | Plain bytes | `−S = N − 32` |
| S > 0 | Raw LZ4 block with output size derived from S | `8 × decoded bytes = S` |
| S = 0 | Preserve the unresolved branch | Pending verification |

Check that N is at least 32 and fits in the parent. Bound decompression output and require a multiple of eight for the absolute value of S in these layouts. Equal body lengths can select different branches. The decoded fields remain under study.

The public repository includes a dependency-free [Python reference decoder](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/f09a.py) and its [synthetic tests](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_f09a.py). The caller injects a bounded raw LZ4 callback:

```python
import struct
from f09a import parse_f09a

# Synthetic LZ4 branch: the callback stands in for a real raw-LZ4 decoder.
body = b"abcd" + struct.pack("<iII", 32, 10, 11)

def lz4_decode(block, expected_size, max_output):
    assert expected_size == len(body) <= max_output
    return body

payload = struct.pack("<i", 8 * len(body)) + b"\x00"
result = parse_f09a(bytes([8 * len(payload)]) + payload, lz4_decode, max_output=1 << 20)
print(result["branch"], result["body"][:4])  # lz4 b'abcd'
```

`lz4_decode(block, expected_size, max_output)` must enforce the supplied limit. Pass the most recent full body length as `baseline_size` to check plain delta indices. Run the tests from `examples/python` with `python -m unittest discover`. The `S = 0` branch stays unresolved by default and can be rejected with `allow_unresolved=False`.

Recomputation gives a fixed 12-byte tail. Let `i` be the decoded body length minus 12, `L` the signed little-endian i32 at the start of the tail, and `A` and `B` the next two little-endian u32 values. The following constraints are verified:

- For `S > 0`, `L = 8i`; for `S < 0`, `L = ~(8i)`, the 32-bit signed bitwise complement (`−8i−1` when `i > 0`, and `−1` when `i = 0`).
- `B > A`. Across adjacent packets for the same object, `B` stays unchanged or increases by one; when `B` is unchanged, `i = 0`.
- For `S < 0`, the `i` bytes are 3-byte entries: a little-endian u16 index `x` followed by one value byte `v`. Verified: `i` is a multiple of three, `x` is strictly increasing, and `x` is less than the current baseline body length, which is set by the most recent `S > 0` branch.

Counterexamples and limits:

- Adjacent plain deltas with the same `A` do not always form a superset: a later delta can omit an index present in the earlier one. Equal `A` therefore does not establish monotonic accumulation.
- Applying a plain delta to the previous full snapshot (the body from the most recent `S > 0` branch) does not always move the result closer to the next full snapshot. Some bytes already matching the next snapshot are overwritten by the delta, while other bytes are corrected. A delta cannot be assumed to improve reconstruction, and its values cannot be treated directly as final field values.
- Treating a value byte as a bytewise complement, XORing it with the prior byte at the same index, or XORing it with a fixed mask does not establish a better reconstruction rule. These transforms leave exact snapshot recovery unchanged and agree with the next full snapshot on fewer bytes than leaving the prior snapshot untouched. Correcting an occasional changed byte does not offset the unchanged bytes they damage.
- Scattered hits from offset searches do not establish field semantics. The meanings of `A` and `B`, the fields addressed by the indices, and the interpretation of `v` remain guesses. Only the layout, formulas and constraints above are verified; the `S = 0` branch remains unresolved.
- Cross-checks against ECS first-component indices and template slots do not establish that `x` names either one. A bit-clearing-mask interpretation of `v` is only a candidate: OR-accumulating `v` per index and clearing those bits in the previous full snapshot still corrupts some previously matching bytes and does not increase the number of fully exact intervals. `v` cannot be treated as a final field value.

## D039 deferred creation

Read one flag byte and preserve the following two raw bytes. For the observed flag 1 branch, read C, U and the Zstandard frame from +3. With flag 0, the little-endian u16 at +1 sometimes equals the number of bytes remaining at +3. Counterexamples leave the inner record boundaries open.
