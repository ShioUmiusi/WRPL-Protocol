---
title: Weapon creation and position batches
---

Join creation, position batches and direct updates by full EID within a lifetime. Packet order resolves events at equal timestamps.

## Creation prefix

In bomb and rocket components, read a variable-length weapon ID, two server EIDs, one flag byte and a 99-byte block. The first reference can identify the source. Offsets start at the block.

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
- For a `Rocket` whose category candidate is `19` and whose third-stream length is `819`, the first six 32-bit records begin after the leading `n mod 32` bits. A 14-bit index candidate can be read at `+13` bits in each record as `u16 >>> 2`. Its constructed-index and live-index match rates exceed a random-index baseline, yet it does not consistently equal the source or weapon entity. Treat it as an index candidate with unresolved target semantics, and compare against shuffled or lifetime-controlled baselines before using it.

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

Follow each preset’s `blk` reference into `gamedata/weapons/torpedoes/`. These configurations share `torpedoGun = true` and `torpedo.bulletType = torpedo`.

| Platform | Preset | Torpedo configuration |
|---|---|---|
| Aircraft | `tbd_1_mk13_torpedo` | `us_mk13_torpedo` |
| Surface vessel | `it_p493_freccia_torpedoes` | `it_533mm_si270_tipo_l_torpedo` |
| Submarine | `us_sub_dolphin_default` | `us_533mm_21in_mark14_mod3_torpedo` |

The ECS `torpedo` template inherits `shell`. Resolve the platform from the launcher and preset, then track the torpedo entity. `torpedo__syncWaterEntryTime` and `torpedo__syncCourseDistTraveled` are candidate comparison points across platforms; their actual updates remain unverified. Launch depth limits and underwater launch effects belong to vehicle and preset configuration. Submarine initialization and replication layouts await replay verification.

### Torpedo component boundary

Some construction records store the slot 0 `Torpedo` component value 16 bits longer than the generic rocket layout. The current walker consumes 16 bits too few, so the following component data is misread as a component index and the walk fails with an out-of-range index. In every observed failure the extra 16 bits are zero. Moving this component's end boundary 16 bits later allows the declared component list to parse to its end with seven bits left over.

Treat the correction as local to this Torpedo case and conditional on the observed boundary. Do not add 16 bits to every rocket or bomb value, and do not infer the trigger, field meaning, or whether the bits are a tail extension from zero values alone. To validate, compare the walker's end bit with the first following component, confirm the zero gap, parse the declared component count from the shifted boundary, and check the remaining bits. Successful walks in this experiment recover only the first three component slots, so the remaining template slots are not yet measured. Some replays contain no torpedo template. A template, a readable construction record, or a successful walk does not establish launch, ownership, a continuous trajectory, or updates of `torpedo__syncWaterEntryTime` and `torpedo__syncCourseDistTraveled`.
