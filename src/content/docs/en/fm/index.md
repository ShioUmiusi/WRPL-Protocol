---
title: FM dictionary and record order
---

Start at bit 0 of the [type 2 frame body](../frames/). The first group is a sequence of UID entries ending at 0x7FF. The [second group](./second-group/) is optional. These layouts cover versions 101404, 101421 and 101431.

[Engine slots](./engines/) · [Sensor records](./sensors/) · [Byte pairs](./byte-pairs/) · [Target designation](./designation/) · [Seeker state](./seeker/) · [Second group and padding](./second-group/)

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

### How the writer produces the marker

The Unit script bindings in client 2.63.0.50 name the inputs. A is `isFarAway`, the general far-away flag. B is `isFarAwayForSensors`, the sensor-specific far-away flag. With `sensorsSeparateServerSideDetection` enabled, the writer preserves both inputs in that order. With it disabled, the writer emits their logical AND twice.

| A | B | Enabled | Disabled |
|---|---|---|---|
| 0 | 0 | `00` | `00` |
| 0 | 1 | `01` | `00` |
| 1 | 0 | `10` | `00` |
| 1 | 1 | `11` | `11` |

The table assumes canonical Boolean values 0 and 1 for B. With separation disabled, `00` cannot distinguish the first three inputs. Only `11` skips the entry in either mode. Decoding requires no preset information.

For example, `10` sets only the general flag. The entry still carries position. In Datamine 2.63.0.47, `reactivegui/hud/sensorviewindicator.das` checks `!A || !B` when drawing unit information, alongside delay, rendering and distance checks. When choosing the target position for the tactical view, it separately requires `!A`. Thus `10` passes the first far-away check and fails the second. The flags alone establish neither radar lock nor visual contact and encode no specific distance.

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
| 11 | [Engine slots](./engines/) | u8 count, then one record per slot |
| 12 | [Sensor records](./sensors/) | u8 count, then bit-packed records and a conditional byte |
| 13 | [Byte pairs](./byte-pairs/) | u8 count, then pairs and a conditional byte |
| 14 | [Target designation](./designation/) | 4-bit count, then v1–v15 and the versioned tail |
| 15 | [`gate = bit()`](./seeker/) | If `gate` is one, read two `u16()` values. |
| 16 | [Seeker state](./seeker/) | Presence bit, then u32 bit length and slot data if present |

After step 16, continue with the next UID entry. A complete first-group parse reaches the `0x7FF` terminator with every preceding entry consumed cleanly. After the terminator, check the [second group and padding](./second-group/).

## Unknown bits and observation limits

In version 101431, the extra bit in step 10 was zero in every checked record. Its exact meaning is undetermined, and zero is an observation rather than a required value. Omitting the bit shifts every following field. A failure caused by that shift cannot be used to infer that an entry or second group is absent. Versions 101404 and 101421 keep the earlier layout without this bit.

Several consumed fields have no established meaning. These include the opaque prefix bits, the gated raw block, the signed-varint lists, the seven-byte tail, the extra version bit, the per-engine fields, the opaque byte-pair block, the remaining nested seeker fields. Their bit positions are reproducible. Their semantics remain open.

The `noData` and `skip` labels mean that the entry carries no position in this first-group snapshot. They do not establish why it is absent or whether another packet contains it. A spatial association for a target vector does not prove lock state, hostile identity or radar ownership.
