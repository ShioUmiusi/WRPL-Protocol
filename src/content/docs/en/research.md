---
title: Layout checks and open questions
---

## Width table validation

Look up the [MPI opcode](../reference/mpi-index/) and strip its object reference and opcode. Let L be the body length in bytes, P the bit cursor after the mask and T the byte offset of the table. Decode the widths in mask order. Let W be their sum and Q the absolute bit cursor after the final descriptor.

- The table starts after the mask and within the body.
- `ceil((P + W) / 8) == T` checks that the fields reach the byte immediately before the table.
- `ceil(Q / 8) == L` checks that the last descriptor reaches the final byte.

For [F117](../reference/mpi-0xf117/), P is 24, W is 48 + 8 + 32 = 88 and T is 14. The descriptors end at bit cursor 129. The seven remaining bits were zero in the observed layout. A mandatory padding rule remains unverified.

## Dedicated length rules

| Opcode | Body length given first byte b | Open question |
| --- | --- | --- |
| D047 | `1 + 2 × (b >> 4)`, low nibble observed as zero | [Slot-order mapping and exact units](../systems/engines/) remain open |
| D048 | `1 + 24 × b` | Ownership of each record |

## Sensors and weapon state

- **F126** carries a one-bit flag immediately followed by 32 bits. Flag resets cluster near launches on some air defence vehicles. The trailing value was zero. Weapon controls, target tracking and launch require separate evidence.
- **F09A** has a 21-byte layout on aircraft, tanks and ships. Match the source aircraft by full EID, lifetime and packet order, then compare time-shifted windows. Including rocket+arh_shell changes the population. Its sources lack corresponding messages, confounding source and template effects.
- [Ground radar lists](../systems/radar/) show opposing aircraft and range counterexamples. Scan direction, terrain masking and map visibility remain open.

## Type 2 target vectors

`readTarget` starts with two `u8` values and a one-bit `flagX`. When `flagX` is set, read three `f32` values as `x`; when clear, `x` is absent. Read a one-bit `flag2`, then always read the three-axis `f32` vector `y`. The next three-axis field has two branches selected by `flag2`. When `flag2` is set, read three `u16` values and interpret each as signed 16-bit for directional checks. When `flag2` is clear, read three `f32` values. Read one final `u32` afterward. Only `y` is used for the position comparison; the signed interpretation of the `u16` branch remains a working hypothesis.

Reconstruct full EIDs, lifetimes, teams and packet order together to rule out UID reuse and visual coincidence. In version 101431, the flight-model layout has one extra bit of unknown meaning after the seven-byte tail and before the engine-count byte. Omitting it shifts every following field.

Compare `y` with other aircraft positions in the same Type 2 packet. A qualifying same-frame match has exactly one nearby other aircraft within 100 m, and both the source and candidate map to one shared live lifetime. When such a unique match exists, `y` agrees closely with that aircraft's coordinates. For the time-shift control, compare the same vector against other-aircraft positions at −2 s, the reference instant and +2 s, using the nearest Type 2 frame within 300 ms of each shifted time. Require the source and candidate to keep the same lifetimes as at the reference instant, and accept only unique nearby candidates at each instant. The contrast between the reference instant and the shifted comparisons supports a same-frame position snapshot more strongly than an accidental static coordinate.

Matched aircraft include hostile and same-team cases, so hostility is not a hard rule. Counterexamples include a same-team aircraft as the unique nearby match, several nearby candidates, and a vector near the source aircraft itself. This vector therefore cannot determine team or hostile identity on its own.

The directional check is limited to the `flag2 = 1` branch. It requires the same-frame unique nearby candidate to remain in the same lifetime in the next Type 2 frame, with an interval from 10 to 500 ms, then compares the signed three-component values with the target's displacement divided by that interval. Direction agrees only for part of the matched pairs and has clear mismatches. The `flag2 = 0` branch is read as three `f32` values, but neither branch is established as a complete, stable target velocity or full track.

The relationship supports a strong association between the always-present vector and another aircraft position, and suggests that the record may carry target- or track-related state. The evidence does not close the link to a radar model, lock state or sensor source, so it does not establish radar lock.

### Target-speed candidate

For the `flag2 = 1` branch, the signed three-component `u16` value behaves like a fixed-point target-velocity candidate only within a conditional subset. Direction agrees with the target's short-interval displacement velocity in some hostile, uniquely matched records, and the magnitude is only roughly compatible with a `1/16 m/s` fixed-point scale. That scale is an approximate candidate rather than a fixed or unique constant: nearby scales fit comparably, and replay-held-out comparisons leave large errors over the full set. The better fit within the direction-consistent subset is selected using the same test output, so it is not an unbiased accuracy estimate. Same-team unique matches and direction mismatches remain counterexamples. Other live aircraft can also match or exceed the position-proxy target in directional agreement, so cosine agreement does not uniquely identify the target. The value follows the target displacement better than the source aircraft's own velocity, while shifted-time direction controls stay similar when the target heading is stable, so they do not resolve the timestamp. The `flag2 = 0` `f32` branch remains unverified. Neither branch is established as a complete, stable target velocity, full track, radar lock or sensor source.

### Sensor and target reference fields

In `readSensors`, the 32-bit `type1` field, the common `u32` list and the trailing `u32` of `readTarget` do not show a stable exact correspondence with live entity EIDs. The 16-bit `type1` field can coincide with EID encodings, but similar coincidences persist under shifted-time controls, so they do not establish a same-frame entity reference. The `type2` sensor branch returns early when its first flag is clear. Fields left unread by that return have unknown values and must not be treated as zero or missing. These results bound the reference interpretation and leave sensor type, tracking state and lock state open.

### Second group after the fixed gap

After the first group, a fixed 96-bit gap precedes optional second-group records. Each record contains a 16-bit identifier and a 72-bit payload, with `0x7FFF` terminating the list and zero padding afterward. The identifiers fit in 11 bits and overlap the value sets of ground UIDs and aircraft UIDs. Same-time matches show no consistent advantage over shifted-time controls, and adjacent-packet or half-sequence shifts remain similar, so set overlap alone does not establish identity or ownership. The identifiers also do not match the full `F0DB` key or its entity index. Overlap with the small generation value domain does not establish a weapon-batch reference. The second group is therefore an independent numbering field whose ground, air or weapon meaning remains undetermined.

These comparisons depend on the corrected layout. Version 101431 has an extra bit after the seven-byte tail and before the engine-count byte. Incomplete `F0DB` packets are isolated from batch comparisons, and an absent group or packet is not evidence that the field cannot occur. The second-group result is limited to observed records and does not establish ground or air ownership.
