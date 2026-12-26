---
title: Weapon creation and position batches
---

Join creation, position batches and direct updates by full EID within a lifetime. Packet order resolves events at equal timestamps.

## Creation prefix

In bomb, rocket and torpedo components, read a variable-length weapon ID, two server EIDs, one flag byte and a 99-byte block. The first reference can identify the source. Offsets start at the block.

| Offset | Encoding | Meaning |
| --- | --- | --- |
| +4, +6 | u16 each | Candidate loadout index and category |
| +8 | 3 × f32 | Initial XYZ position in metres |
| +20 | 4 × f32 | Orientation quaternion |
| +36 | 3 × f32 | Candidate velocity in metres per second |

### Three nested streams

After the 99-byte block, the component value continues with three nested streams and then a fixed 112-bit tail. Read each stream in order:

1. Read a little-endian `u16` bit count `n`.
2. Consume `ceil(n / 8)` payload bytes, equivalently `((n + 7) & ~7)` bits.
3. Continue at the next stream's length prefix.

`n` counts payload bits only. Check that unused low bits of the last payload byte are zero, and resolve every length before interpreting the next stream. Padding was zero throughout this experiment. Jettisoned values have an entirely nonzero 112-bit tail, so an all-zero tail is not a general rule.

### Sentinel candidates

Keep value meanings unresolved until an independent state or event confirms them.

- The second Bomb stream is a 32-bit little-endian `000080bf`, or `-1.0f`, with no exception in this experiment. This fixed value is a sentinel candidate only. Preserve the stream and do not extend the value or width to other types.
- In long third streams, start 32-bit words after the leading `n mod 32` bits. Recurring words `ffffff0f`, `00000000`, `ffff0fff`, `000001ff`, `fffffe1e`, `0d90ea1b`, and `0d90e800` are sentinel-word candidates. Their meanings are unproven, and `00000000` is only one of several observed patterns.

### Reference candidates and counterexamples

An entity-looking bit pattern is only a reference candidate. Verify field boundaries, stable decoding, lifetime at the event timestamp, and agreement with independent identity evidence.

- Decoding an 18-bit third stream as an EID from bit 1 can yield an index that was not constructed in the current replay. A syntactically valid reference therefore does not guarantee an active entity, and the resolved index need not equal the source or the weapon.
- Long third streams contain constant 16-bit windows that naive EID scans resolve to live entities. In this experiment these occur at bit offsets `287` and `296` for length `455`, `405` and `413` for `453`, `761` and `801` for `817`, and `763` and `803` for `819`. Each window has a single bit pattern across its group. A live match from such a fixed window is a false positive and cannot be called a target reference.
- For a `Rocket` whose category candidate is `19` and whose third-stream length is `819`, the first six 32-bit records begin after the leading `n mod 32` bits. A 14-bit index candidate can be read at `+13` bits in each record as `u16 >>> 2`. It carries an index only and no generation. Its constructed-index and live-index match rates exceed a random-index baseline, but its live-aircraft rate is only modestly above a wrong-time baseline and its live-projectile rate is nearly indistinguishable from that baseline. It also does not consistently equal the source or weapon entity. Treat it as an index candidate with unresolved target semantics, and compare against wrong-time and lifetime-controlled baselines before using it.

No independent message has been identified for these values. Their absence from other channels does not establish that an asset is missing.

## F0DB position batches

For type 4 payloads starting with `02 58 DB F0`, open the bit-length-prefixed stream. Read three groups in order. The first two correspond to rocket and bomb, the third is unresolved. Each starts with a u8 count. Each record begins with one branch bit, one omitTail bit, an unaligned u32 entity reference and one raw bit.

Use `entity >>> 10` for the index and `entity & 1023` for the generation. If raw is set, read three f32 values. Otherwise read two little-endian u32 values.

```js
const ix = c1 >>> 10;
const iy = ((c1 & 1023) << 10) + (c2 >>> 22);
const iz = c2 & 4194303;
const x = (ix / 2097152 - 1) * 15000;
const y = (iy / 524288 - 1) * 15000;
const z = (iz / 2097152 - 1) * 15000;
```

If omitTail is clear, read a variable-length scalar, three u32 values, six u16 values and a bit that gates an extra u16. Read a u8 flag byte. Scan its four low bits from least significant upward and consume a variable-length scalar per set bit.

- For branch zero, read a u32 and one bit, then a u16 bit count and skip that many bits.
- For branch one, read one more bit. If set, quarantine the packet pending identification of the extension.

## Torpedoes and launch platforms

The ECS `torpedo` component value uses the same creation prefix. Resolve its first server reference by the complete EID, preserving both index and generation, then require a matching entity constructed earlier and not destroyed at the torpedo event. The verified surface-vessel instances resolve uniquely to `ship+player_unit`, while the second reference is null. An index-only match is insufficient: short EIDs carry a one-bit generation, medium EIDs carry an extra generation byte, and long EIDs carry a ten-bit generation. Keep the variable encoded width when recording raw references.

Offsets must name the representation they measure. The component-value offset is relative to the entity block. The weapon-ID offset follows its variable-length integer. The source-reference offset follows the weapon ID and has the EID's encoded bit width as its extent. A packet-absolute bit offset additionally requires the decompressed packet base, the payload header length and the entity-block start. Report an interval only after checking that its end coincides with the next field. Exact complete-EID joins and their lifetime checks establish the construction source, but they do not identify a particular tube or prove travel.

The `+8` position is spatially consistent with the source ship. In the verified surface-vessel records it stays near the ground-sync position of the same source ship sampled closest to the construction time. Replacing that ship with another ship, or moving the candidate position start to `+12`, does not preserve the local relationship. The independently decoded ship-construction transform fails this control and cannot substitute for a same-frame world position. This is a point-in-time spatial relation only. It does not establish travel, depth over time or a hit.

Evaluate a preset from its complete, unfiltered `Weapon` list. Establish whether the listed mounts belong to the torpedo group before selecting any subset. Filtering for `triggerGroup = torpedoes` and then checking that the filtered items have that same group is circular and proves nothing about omitted entries. Follow every selected `blk` reference into `gamedata/weapons/torpedoes/` and check `torpedoGun = true` and `torpedo.bulletType = torpedo` in the referenced configuration. These checks establish static compatibility with the current configuration snapshot, not that the snapshot matches the recording build or that a launch occurred.

| Platform | Preset | Torpedo configuration |
|---|---|---|
| Aircraft | `tbd_1_mk13_torpedo` | `us_mk13_torpedo` |
| Surface vessel | `it_p493_freccia_torpedoes` | `it_533mm_si270_tipo_l_torpedo` |
| Submarine | `us_sub_dolphin_default` | `us_533mm_21in_mark14_mod3_torpedo` |

The ECS `torpedo` template inherits `shell`. Resolve the platform from the launcher and preset, then track the torpedo entity. `torpedo__syncWaterEntryTime` and `torpedo__syncCourseDistTraveled` are candidate comparison points across platforms; their actual updates remain unverified. Launch depth limits and underwater launch effects belong to vehicle and preset configuration. Submarine initialization and replication layouts await replay verification. The complete-EID source join establishes a construction source only; it does not establish per-tube launch, continuous travel or a hit.

### Torpedo component boundary

Some construction records store the slot 0 `Torpedo` component value 16 bits longer than the generic rocket layout. With the standard walker, ordinary records yield slot 1 `active = false` and slot 2 `traceHandle = 1537`. In the longer records the walker finishes the first component too early, reads the following bits as the next component index, and fails with an out-of-range index. That failure is not an `active = false` result and must not be counted as one.

Measure both sides of the boundary. At the standard walker's end, the next 16 bits are zero in every observed longer record. Moving the first following component's start 16 bits later makes the declared list parse to its end with seven bits left over. Keep the decoded values from that conditional parse. Its slot 1 is a Boolean with `active = true` for those longer records, while the ordinary records decoded by the standard walker have `active = false`. The longer records also expose later slots according to their declared list length, including float and integer fields after slot 1. Therefore only the standard successes may be summarized as inactive, and only the corrected records as `active = true` under the shifted-boundary interpretation.

This correction applies only to the current torpedo case and remains conditional on the observed boundary. Do not add 16 bits uniformly to every rocket or bomb value, and do not infer a trigger condition, field meaning or tail extension from zero bits alone. A review must keep the failure position before the shift, the values read after it and the remaining bits rather than discarding values already decoded from the failing record. Some replays do not contain the `torpedo` template. The presence of the template, readable construction records or a successful walk does not prove an actual launch, a continuous trajectory or a hit, nor does it prove updates to `torpedo__syncWaterEntryTime` or `torpedo__syncCourseDistTraveled`.

The two construction forms also differ in their fixed-region initial kinematics. This associates the decoded `active` value with the construction-time sample only. It does not define a surface state. A single construction value has no time series behind it and cannot establish sustained surface motion, release or a hit.

Construction order is not a state history for one entity. Successive torpedo constructions attributed to the same ship are separate torpedo entities with their own complete EIDs. Comparing their `active` values compares the initial states of different entities. No change between adjacent constructions, or a difference between them, does not show that one torpedo switched state. Evidence of switching would require a later value for the same full EID, which this construction comparison does not supply.
