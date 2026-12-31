---
title: FlightModel snapshots and second-group boundaries
---

Type 2 carries FlightModel snapshots as a bit-packed first group and an optional second group. The order below reproduces the checked layouts for versions 101404, 101421 and 101431. Related pages are [version differences](../../versions/), [layout checks and open questions](../../research/), [engine slots](../../systems/engines/), [entity identity](../identity/), [weapon trajectories](../trajectory/) and [sensor records and seeker blocks](../../systems/radar/).

## Reader conventions

- The cursor starts at the first bit of the Type-2 payload. `bits(n)` consumes `n` bits, most significant bit first within each byte. `byte()` is `bits(8)`.
- `u16()` and `u32()` consume 8-bit groups and assemble them little-endian. `f32()` consumes four groups as a little-endian binary32 value.
- `uleb()` consumes 8-bit groups at the current bit cursor, least significant group first. Within each group, bit 7 is the continuation flag and bits 6:0 are seven data bits: bit 7 set to 1 means another group follows, and bit 7 set to 0 ends the value. The first group supplies value bits 0:6, the next supplies bits 7:13, and so on. A value uses at most ten groups; a continuation bit set in the tenth group is a parse error. The cursor need not be byte-aligned.
- `zz32()` applies signed 32-bit ZigZag decoding to the value from `uleb()`: `u = uleb() mod 2^32; value = int32((u >>> 1) ^ -(u & 1))`. Here `>>>` is a logical right shift, and `int32(...)` interprets the 32-bit pattern as a two's-complement signed value.
- `bytes(n)` consumes `n` whole 8-bit groups. `align()` advances to the next multiple of eight bits and consumes nothing when already aligned.
- Reads have no implicit alignment. Optional fields are present only under the stated gate.

## First-group record order

The first group is a list of UID entries. The initial current UID is zero.

```text
repeat
  explicit = bit()
  uid = explicit ? (uleb() & 0x7FF) : uid + 1
  if uid == 0x7FF
    finish first group
  if bit() == 1
    emit entry(uid, noData)
    continue
  marker = bits(2)
  if marker == 0b11
    emit entry(uid, skip)
    continue
  read position-bearing fields
  emit entry(uid, position)
```

The terminator entry `0x7FF` has no payload. An explicit UID is masked before the test. An implicit UID increments the previous decoded value. Both `noData` and `skip` entries end immediately after their control bits and carry no position for that snapshot. Only the two-bit marker `11` selects `skip`. Markers `00`, `01` and `10` continue into the position-bearing fields with both bits already consumed.

### Position-bearing continuation

Read these fields in order after the non-`skip` marker.

| Step | Read | Branch and bound |
| ---: | --- | --- |
| 1 | `bit()` | Consumed without a branch. |
| 2 | `u32()` | Opaque 32-bit field. |
| 3 | `bit()` | Consumed without a branch. |
| 4 | `gate = bit()` | If `gate` is zero, the block ends. If it is one, read three bits, a four-bit count `L`, then `L` raw bits. |
| 5 | `n = zz32()` | A negative `n` is a parse error in the checked reader. No checked record reaches a negative `n`, so this failure branch rests only on reader implementation. |
| 6 | Repeated signed-varint lists | Repeat `n` times. Read one `zz32()` value, then `t = zz32()`, then `max(0, t)` further `zz32()` values. A negative `t` contributes an empty inner list. No valid checked record exercises a negative `t`, so this branch rests only on reader implementation. |
| 7 | `f32()` three times | 96 bits read as a coordinate triple. |
| 8 | `u32()` twice | Two opaque 32-bit fields. |
| 9 | `align()`, then `bytes(7)` | Skip zero to seven bits to the next byte boundary, then consume seven opaque bytes. Alignment bits are not value-checked. |
| 10 | Version 101431 only, `bit()` | One extra bit between the seven-byte tail and the engine count. Other versions consume nothing here. |
| 11 | Engine block | Defined below. |
| 12 | Sensor block | Defined below. |
| 13 | Byte-pair block | Defined below. |
| 14 | Target block | Defined below. |
| 15 | `gate = bit()` | If `gate` is one, read two `u16()` values. |
| 16 | Seeker block | Defined below. The reader first reads one guard bit. If it is one, read `L = u32()`, then skip `L` bits. `L` is a bit count. Reject a skip beyond the payload. |

After step 16, continue with the next UID entry. A complete first-group parse reaches the `0x7FF` terminator with every preceding entry consumed cleanly.

### Engine block

```text
n = byte()
require n <= 0x0F
repeat n
  has = bit()
  byte()
  if has
    u16()
  flag = bit()
  if flag
    byte()
  byte()
  byte()
```

The checked reader's code accepts counts from zero through fifteen and rejects larger values. Counts zero and five through fifteen, and rejection above fifteen, have no observed valid case in the checked corpus and rest only on that reader code path. The count is described as allocated propulsion slots under [engine slots](../../systems/engines/), a mapping not established by this bit-order walk. The per-slot fields are consumed in the order shown, and their individual meanings are not settled by this walk.

### Sensor block

Read a count byte `c`. The checked reader's code accepts zero through four and rejects larger values. Rejection above four has no observed valid case and rests only on that reader code path. Then read `c` sensor records back to back with no alignment between them. When `c` is nonzero, read one extra trailing byte after the last sensor record.

Every sensor record starts with a one-bit `first` value and a status byte `st`. In the paired writer and reader implementations of `2.63.0.50`, `first` is an independent boolean, the high nibble of `st` is `kind`, and the low nibble is `slot`. The writer fills the low nibble from a separate slot field, while the reader branches only on the high nibble. The table below keeps the reader notation `type = st >> 4`. For `kind = 1`, the next bit `A` is a serialization gate derived from optional state fields. This bit alone does not establish tracking or lock.

| `type` | Condition | Remaining reads |
| ---: | --- | --- |
| 1 | Next bit `A = 0` | Return from this sensor immediately. The common tail is absent for this record. |
| 1 | `A = 1` | Read `q = u16()`, `u32()`, three `u16()` values, one `byte()` if `q >= 0x8000`, then `B = bit()` and one `byte()` if `B` is one. Continue to the common tail. |
| 2 | `first = 0` | Return from this sensor immediately. The common tail is absent for this record. |
| 2 | `first = 1` | Read one bit without a branch, `u16()`, 12 bytes, 12 bytes and `u32()`. Continue to the common tail. |
| 3 | `first` | In 101431, return immediately for zero. For one, read a flag and its optional 96 bits, then 96, 128, 32 and 32 bits. Continue to the common tail. |
| 4 | `D = bit()` | Read 96 bits if D is set. In 101431 read a second flag that gates a bit and a 16-bit value. Continue to the common tail. |
| 0 or 5–15 | Any | No type-specific body. Continue to the common tail. No valid checked record has these types, so this row rests only on reader implementation. |

For records that reach the common tail, read `C = bit()`. If `C` is zero, the sensor record ends. If `C` is one, read a six-bit count `n`, then `n` values of `u32()`, then six more bits. The final six bits are consumed without a value check.

An early return leaves later fields of that sensor unread. Their values are unknown and must not be recorded as zero or as missing fields. The next sensor, when present, starts at the current bit cursor. The type, gates and lists above describe layout branches. They do not establish sensor type, tracking state, radar model or lock state. The record header, slot field and seeker boundary are also described under [sensor records and seeker blocks](../../systems/radar/).

### Byte-pair block

Read `m = byte()`. Then read `m` pairs of two bytes, for `16 * m` bits. If `m` is nonzero, read one extra trailing byte. The pairs and the trailing byte are opaque. No valid checked record has a nonzero `m`; the nonzero pair payload and its trailing byte are unexercised and rest only on reader implementation.

### Target block

`v1` and `v2` are community aliases for the two bytes in step 1 below. The current client's reflected names are `sourceType` and `guidanceMask`. Each target entry carries its own values in the aircraft's FM snapshot. Read both bytes at the current bit cursor and preserve unknown values and bits.

The native `DesignationSourceType` values are `0 DUMMY`, `1 CROSSHAIR`, `2 CAMERA`, `3 HELMET`, `4 INS`, `5 SENSOR`, `6 RADAR`, `7 RADAR_SS`, `8 ESM` and `9 SHELL_FPV`. `10 MAX` is an enum bound and `255 INVALID` marks an invalid source. The generator assigns `guidanceMask` by ORing `1 << (triggerNo - 7)` for trigger numbers 7–9. Thus bit `001` corresponds to `AGM_TRIGGER` (7), `010` to `AAM_TRIGGER` (8), and `100` to `GUIDED_BOMBS_TRIGGER` (9). A combined value, such as `101`, assigns the same designation to two trigger groups. The mask belongs to the aircraft record; it does not describe a projectile's own guidance. Zero and unrecognized high bits remain valid input to preserve.

See [field calculations](../calculations/) for a conditional projection check and its failure cases.

Read a four-bit target count `n`. The checked reader's code accepts zero through eight and rejects larger values. Count eight and rejection above eight have no observed valid case and rest only on that reader code path. Read each target as follows, then continue immediately with the next target or with step 15 above.

| Order | Read | Branch |
| ---: | --- | --- |
| 1 | `v1 sourceType`, `v2 guidanceMask` | u8 × 2 |
| 2 | `v3 hasAimPos` | One bit. If set, read `v4 aimPos` as three f32 values. |
| 3 | `hasDist` | One bit. If set, read `v6 pos` (3 × f32) and `v9 relVel` (3 × i16). Otherwise read `v7 dir` and `v9 relVel` (3 × f32 each). |
| 4 | `v5 time` | f32 in seconds |
| 5 | `v8 hasDopplerSpeed`, `v10 laserIllumination`, `hasAngle` | One bit each. The third bit gates the u8 code for `v11 laserBeamMaxAngle`. The absent angle defaults to −1. |
| 6 | `d = v12 radarIllumination`, `e = hasUid`, `f = v13 isSelected` | One bit each. After f, read `v14 uid` as u8 if e is set. |
| 7 | `g = bit()` | If set, read `v15` (u32), the input to the result’s targetId. |

In the paired writer and reader and reflection table of `2.63.0.50`, row 6 uses `d` for `radarIllumination`, `e` for the `uid` presence bit and `f` for `isSelected`; `uid` defaults to `0`. The 32-bit tail word in row 7 defaults to `-1`. The writer emits a zero presence bit for `-1`, and a one presence bit followed by the raw 32-bit value for every other value. The current class member table registers no separate name for this tail word.

The `101431` target record in the current `2.63.0.50` writer and reader adds one optional integer after these fields. Read a presence bit first. Zero leaves the integer at its default `-1`. One starts a one-to-three-byte encoding: byte `b0` carries a continuation bit in its most significant bit and value bits `0:6` in its low seven bits; if the continuation bit is one, `b1` supplies value bits `7:13`; if it continues again, `b2` supplies value bits `14:15`. The canonical writer emits only the low 16 bits of a nonnegative 32-bit source value. The canonical ranges are `0..127` in 8 payload bits, `128..16383` in 16 payload bits and `16384..65535` in 24 payload bits, or `9`, `17` and `25` bits including the presence bit. The native reflection name is `triggerNo`. This trailing item belongs to the current `101431` layout. The earlier layouts for `101404` and `101421` are not rewritten from it.

See [field calculations](../calculations/) for relative velocity quantization, time compensation and the Doppler sign, and [research notes](../../research/) for earlier directional checks.

### Seeker block

After the target block comes the separate optional item in step 15: one guard bit, followed by two `u16()` values when the guard is one. Step 16 then reads the seeker block. The 32-bit content in step 15 is outside the seeker length word.

In the paired writer and reader implementations of `2.63.0.50`, the seeker block starts with one guard bit. Zero ends the block. One is followed by a 32-bit unsigned bit length `L` covering the subsequent slot payload and excluding the guard bit and `L` itself. Each slot starts with one presence bit. An empty slot consumes only that bit. A present slot then contains one complete 32-bit word followed by a variable-length state body determined by the object in that slot. Slots carry no separate slot count, no alignment and no fixed wire length; use `L` to locate the end of the payload.

In 101431 the first 32-bit word matches a candidate object. Two different field splits give the same numbers in older samples. See [seeker blocks](../../systems/radar/) for the category registry and optical state branch.

## Unknown bits and observation limits

In version 101431, the extra bit in step 10 was zero in every checked record. Its exact meaning is undetermined, and zero is an observation rather than a required value. Omitting the bit shifts every following field. A failure caused by that shift cannot be used to infer that an entry or second group is absent. Versions 101404 and 101421 keep the earlier layout without this bit.

Several consumed fields have no established meaning. These include the opaque prefix bits, the gated raw block, the signed-varint lists, the seven-byte tail, the extra version bit, the per-engine fields, the opaque byte-pair block, the remaining nested seeker fields. Their bit positions are reproducible. Their semantics remain open.

The `noData` and `skip` labels mean that the entry carries no position in this first-group snapshot. They do not establish why it is absent or whether another packet contains it. A spatial association for a target vector does not prove lock state, hostile identity or radar ownership.

## Second-group boundary

Let `R` be the number of payload bits remaining immediately after the first-group `0x7FF` terminator. Apply these checks in order before reading any second-group identifier.

1. If `R < 96`, the packet is incomplete relative to the second-group format. Do not treat it as a complete second group. No valid checked record exercises this case; the classification rests on the format bound.
2. Otherwise skip exactly 96 opaque bits and let `T = R - 96`.
3. If `T < 8`, no second group is present. The `T` remaining bits are tail padding. Checked records show zero padding, which is not a mandatory zero rule.
4. If `8 <= T < 16`, the remainder cannot hold the 16-bit terminator. It is truncated relative to the second-group format and is not a successfully parsed second group. Whether it is a truncated second group or an unknown tail remains undetermined. No valid checked record exercises this interval; this is a format-based classification, not an observed outcome.
5. If `T >= 16`, read records until the terminator.

| Part | Width | Rule |
| --- | ---: | --- |
| Identifier | 16-bit little-endian | `0x7FFF` terminates the group and has no payload. |
| Non-terminal payload | 72 bits | Read after every other identifier. Each non-terminal record is 88 bits in total. |
| Tail padding | 0–7 bits | Remaining bits after the terminator. Checked records show zero values. A clean parse leaves no more than seven bits. Nonzero padding and more than seven remaining bits are unexercised by valid checked records and rest only on reader behavior. |

A terminator as the first identifier yields a terminal-only group. End of input before a complete identifier or payload is a truncated parse. More than seven bits after the terminator is not a clean group boundary. All of these cases remain distinct from a first-group parse failure. No valid checked record exercises a terminal-only group, identifier or payload truncation, nonzero padding or more than seven trailing bits; those cases rest on format bounds or reader behavior rather than replay observation.

Non-terminal identifiers observed in checked records fit in 11 bits. An identifier can equal a `position`, `noData` or `skip` UID from the same packet, or it can match none of them. A packet can contain multiple records. The second group is not a simple repetition of first-group UIDs, and set overlap alone does not establish ground, air or weapon ownership. The 72-bit payload remains opaque here.

Never infer that the second group is absent from a failed first-group parse. Conversely, a clean first-group parse and a valid terminator do not assign a semantic identity to second-group records or establish radar lock.
