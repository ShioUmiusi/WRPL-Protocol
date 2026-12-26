---
title: F0F7 and F0F8 object physics states
---

These type 4 messages carry long and short physics updates that can arrive independently. Object class and authority semantics remain open. Offsets start after the opcode. Read fixed-width scalars in little-endian order.

| Field | F0F7 long | F0F8 short |
| --- | --- | --- |
| Body bytes | 124 or 125 | 77 |
| Valid bits (ULEB128 at +5) | 930 or 937 | 553 or 560 |
| Physics step u32 | +7 | +1 repeated at +71 |
| Position 3 × f64 | +11 | +7 |
| Quaternion 4 × f32 | +35 | +31 |
| Candidate velocity | +51, 3 × f32 | +47, 3 × f64 |

Keep the first five bytes, then read bit length N. Its encoding occupies two bytes in these layouts, placing the child stream at +7. Check that `ceil(N / 8)` bytes remain. Both short variants occupy the same byte count, so retain the exact bit length. Tail semantics and the condition for seven additional bits remain open.

## Association and counterexamples

Match by replay, full raw short reference and physics step. Keep packet order and exclude ambiguous keys on either side. Observed short references have upper five bits equal to 24.

Position agreement, unit quaternions and the repeated step support the physics interpretation. Compare the [direct bomb states](../trajectory/). Check position deltas, absolute quaternion dot products and velocity deltas separately. Same-step records can differ, and stationary objects can share a position across steps. Preserve both updates when comparing them.
