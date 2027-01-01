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

- **F126** The [lock command](../mpi/members/#f126) carries a request bit and weapon trigger. The original zero-trigger observation does not cover other vehicles. A reset near a launch cannot establish a target or prove that tracking succeeded.
- **F09A** has a 21-byte layout on aircraft, tanks and ships. Match the source aircraft by full EID, lifetime and packet order, then compare time-shifted windows. Including rocket+arh_shell changes the population. Its sources lack corresponding messages, confounding source and template effects.
- [Ground radar lists](../systems/radar/) show opposing aircraft and range counterexamples. Scan direction, terrain masking and map visibility remain open.

## Type 2 target vectors

`readTarget` starts with two `u8` values and a one-bit `flagX`. When `flagX` is set, read three `f32` values as `x`; when clear, `x` is absent. Read a one-bit `flag2`, then always read the three-axis `f32` vector `y`. The next three-axis field has two branches selected by `flag2`. When `flag2` is set, read three `u16` values and interpret each as signed 16-bit for directional checks. When `flag2` is clear, read three `f32` values. Read one final `u32` afterward. Only `y` is used for the position comparison; the signed interpretation of the `u16` branch remains a working hypothesis.

Reconstruct full EIDs, lifetimes, teams and packet order together to rule out UID reuse and visual coincidence. In version 101431, the flight-model layout has one extra bit of unknown meaning after the seven-byte tail and before the engine-count byte. Omitting it shifts every following field.

Compare `y` with other aircraft positions in the same Type 2 packet. A qualifying same-frame match has exactly one nearby other aircraft within 100 m, and both the source and candidate map to one shared live lifetime. When such a unique match exists, `y` agrees closely with that aircraft's coordinates. This is a spatial proxy for another aircraft's position, not a protocol target identifier. For the time-shift control, compare the same vector against other-aircraft positions at −2 s, the reference instant and +2 s, using the nearest Type 2 frame within 300 ms of each shifted time. Require the source and candidate to keep the same lifetimes as at the reference instant, and accept only unique nearby candidates at each instant. The contrast between the reference instant and the shifted comparisons supports a same-frame position snapshot more strongly than an accidental static coordinate.

Positive examples include both hostile and same-team unique matches, so the position association does not establish hostility. A same-team unique match is a counterexample to a hostile-only reading. Several nearby candidates, no nearby candidate, and a vector near the source aircraft itself remain exclusions or counterexamples to a unique other-aircraft interpretation and cannot be forced into a target classification. The position evidence alone therefore cannot determine team, target identity, radar lock or sensor source.

### Six-byte signed relative-velocity candidate

When `flag2 = 1`, the trailing three-axis field occupies six bytes, with each axis interpreted as a two's-complement signed `i16`; write `q = (q_x, q_y, q_z)`. Let `v_X ≈ (p_X(t_+) − p_X(t_−)) / (t_+ − t_−)` (`X = T, S`) be the central-difference velocity from positions at the endpoints before and after the reference instant, within one lifetime. The world-velocity model uses only `v_T` as its reference. The relative-velocity model uses `v_T − v_S`, subtracting the source aircraft's velocity from the target's world velocity. The reference vectors differ, and residuals are normalized by `||v_T||` and `||v_T − v_S||` respectively, so they are not same-denominator absolute errors. The older `1/16 m/s` world-velocity candidate used a forward difference and is not the same estimator as this central-difference check.

The candidate relation is `q ≈ S (v_T − v_S)`, giving `v̂_rel = q / S`. The projection fit `S = (q · (v_T − v_S)) / ||v_T − v_S||²` lies near `8.19 (m/s)/LSB`, close to the nominal `32768/4000 = 8.192` and away from an `8.0` interpretation. Here `8.192` is only a numerical candidate. The existence of generic signed fixed-point packing does not show that this six-byte branch calls it or fixes its maximum constant, and the observations do not justify writing `8.19` as an established exact protocol constant. The central-difference window, endpoint error and position proxy all affect the fit.

Same-team pairs also align with `v_T − v_S`, so the relation is not exclusive to hostile targets and is a counterexample to a hostile-only reading. Not every observation aligns, however, and direction mismatches remain. Direction agreement alone also fails to identify the target or timestamp uniquely: relative direction can remain highly aligned under time shifts, and other live aircraft can match or exceed the position-proxy target in relative-velocity agreement. The result therefore supports only a signed `i16` relative-velocity candidate on the six-byte branch. It does not establish target identity, hostility, lock, sensor source or a complete track. The `flag2 = 0` `f32` branch remains unverified.

The replay holdout fits `S` using hostile pairs from the other replays and then scores the held-out replay. The fitted scale retains small relative residuals on held-out records, and the directional advantage also persists, indicating that a scale near `8.19` is not carried by a single replay. This is still an internal holdout within the same corpus, not an independent external sample. Both fitting and scoring cover only the hostile subset, leaving same-team pairs untested, and the holdout does not cover replays without qualifying central differences or version 101431. Position-proxy, lifetime and endpoint filters exclude many `flag2 = 1` records, the held-out replays and pairs are limited and unevenly distributed, and no uncertainty interval is reported. Model selection was also already performed on this corpus. The holdout therefore supports conditional scale generalization only, not a protocol constant or a conclusion across all versions.

### First-two-byte continuity across frames

Treating the first two `u8` values as a candidate key `(u,v)`, consecutive Type 2 frames within a short horizon show high same-key agreement: when the key repeats for the same source lifetime and both frames have a unique nearby position proxy, the next frame's proxy usually remains the same aircraft. This descriptive continuity must be read together with its controls. The key is not sufficient, because the proxy can change to another aircraft while the key repeats. It is not necessary either, because the proxy can remain the same aircraft after the key changes. A source-lifetime-only control that ignores both bytes remains similarly high, and single-byte controls coincide with the full key on the qualifying pairs, so the bytes add little separable predictive power beyond short-horizon target continuity. A prefix-held-out check is weaker and still includes ambiguous next-frame candidates, while alternating time blocks behave similarly. The high same-key cross-frame hit rate therefore mainly reflects continuity of a nearby target under one source lifetime and the selection of eligible pairs, not a proven identity key, lock state or team label.

### Sensor and target reference fields

In `readSensors`, the 32-bit `type1` field, the common `u32` list and the trailing `u32` of `readTarget` do not show a stable exact correspondence with live entity EIDs. The 16-bit `type1` field can coincide with EID encodings, but similar coincidences persist under shifted-time controls, so they do not establish a same-frame entity reference. The `type2` sensor branch returns early when its first flag is clear. Fields left unread by that return have unknown values and must not be treated as zero or missing. These results bound the reference interpretation and leave sensor type, tracking state and lock state open.

### Second group after the fixed gap

After the first group, a fixed 96-bit gap precedes optional second-group records. Each record contains a 16-bit identifier and a 72-bit payload, with `0x7FFF` terminating the list and zero padding afterward. The identifiers fit in 11 bits and overlap the value sets of ground UIDs and aircraft UIDs. Same-time matches show no consistent advantage over shifted-time controls, and adjacent-packet or half-sequence shifts remain similar, so set overlap alone does not establish identity or ownership. The identifiers also do not match the full `F0DB` key or its entity index. Overlap with the small generation value domain does not establish a weapon-batch reference. The second group is therefore an independent numbering field whose ground, air or weapon meaning remains undetermined.

These comparisons depend on the corrected layout. Version 101431 has an extra bit after the seven-byte tail and before the engine-count byte. Incomplete `F0DB` packets are isolated from batch comparisons, and an absent group or packet is not evidence that the field cannot occur. The second-group result is limited to observed records and does not establish ground or air ownership.
