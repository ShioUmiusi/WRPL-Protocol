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

The ECS `torpedo` template inherits `shell`. Resolve the platform from the launcher and preset, then track the torpedo entity. Compare `torpedo__syncWaterEntryTime` and `torpedo__syncCourseDistTraveled` across platforms. Launch depth limits and underwater launch effects belong to vehicle and preset configuration. Submarine initialization and replication layouts await replay verification.
