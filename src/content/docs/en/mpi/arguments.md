---
title: MPI arguments and receiver calculations
---

These entries use client 2.63.0.50 and Datamine 2.63.0.47. See the [type catalog](../catalog/) for layouts. Labels describe the data. A field-level finding alone leaves the message classified as unknown.

## Associated messages

### B00D · Player results processing

Player results and session statistics are processed subject to local-player and session checks. Preserve the custom block, two booleans and conditional block. Statistic key order does not establish wire order.

### B098 · Respawn information and slot refresh

#3 supplies the unit-name lookup text. The receiver publishes respawnInfoUpdated. With unitName and a controller, respawn.nut recalculates cost, refreshes button text and updates the matching crew slot if present. The refresh alone does not identify a cost field.

### D00F · Unit attachable configuration

#1 supplies a block to the attachable update path, which reads upgradedAttachables, defaultAttachables and attachables. These are configuration keys inside a block, not three MPI fields.

### F04F · Damage fragment version check

2.63.0.54 · The u8 fragment index uses the low byte or a fixed 1. The second u8 must match the unit version before the index is used. The third field narrows a global f64 to f32 and is unused on this route. Lost index bits cannot be recovered.

### F07F · Target selection and view update

In 2.63.0.54 setNewTarget encodes the target reference as 16-bit #1, with 0xFFFF for null. #2 comes from a direction block and #3 is a sender-side scale. This does not establish radar lock. The following receive rules are from 2.63.0.50. #2 contains three f32 values. For finite v with representable squared norm, reject dot(v,v) < 0.001 and otherwise use v / sqrt(dot(v,v)). Reject NaN for f32 #3 and store clamp(#3,0.5,4.0). Frame and purpose remain open.

### F093 · Unit version resynchronization

Table variant only. #1 is a 16-bit object lookup key. On successful resolution the receiver assigns #6 to the unit version byte. The logged uid comes from the resolved unit state. The stub writer does not establish the same layout.

### F0AC · Ground damage and destruction-model creation

The ground destruction path supplies #12 as a signed 32-bit damage type. Negative inputs are mapped to −1 before type checking. The raw input does not establish the validated enum.

### F117 · Hit feedback and event sequence

#1 contains a 16-bit lookup key and a 32-bit final sequence value E. #2 carries feedback flags. #3 is passed as f32 with unresolved units. The feedback argument is fixed at 10. See the shared formula below.

### F13C · Hit feedback and event sequence

#1 contains a 16-bit lookup key and a 32-bit final sequence value E. #2 carries feedback flags. #4 is passed as f32 with unresolved units. #3 supplies the 8-bit feedback argument. See the shared formula below.

### F176 · Ship torpedo hit notification

With the notification gate enabled and 32-bit #1 equal to 0, this path emits specialHitEvent with type torpedoHit. shiphitnotification.nut selects the effect by type. Its separate citadelHit branch does not identify any nonzero wire value.

### F179 · Radio detection HUD notification

A unit flag masked by 0x100 and an available HUD object gate onRadioDetected. The mask belongs to unit state, not the payload. No matching script subscription was verified.

### F17B · Weapon misfire and reload notification path

#1 indexes a weapon table as u8. Require index < count and a matching object type. #2 is read as f32. The addition branch stores base + #2 in one of two state-dependent destinations. Downstream notifications include misfire and reloadCommand. Units and unconditional playback remain unverified.

### F117 / F13C

In this build field 1 is written as little-endian u16 followed by u32. The reader consumes 16 and 32 bits separately. The ordinary feedback loop uses the second part as the final sequence value E. Preserve the all-ones suffix without resolving it as an entity. Bit 0x20 of field 2 skips this loop. Unit and UI gates also apply.

```text
n = min(8, max(1, flags & 15))
for i = 0 .. n-1
    sequence = (E + 1 - n + i) mod 2^32
    offset = float32(i * float32(0.04125))
    option = (flags >> 7) & 1
```

With E=100 and flags=0x83 the calls receive 98, 99 and 100 with offsets near 0, 0.04125 and 0.0825. Bit 0x10 is passed separately to a later feedback call. Bit 0x40 gates another branch. Offset units remain unresolved. The sequence count alone cannot establish actual hit count.

## Field evidence only

### F052 · Version, entry index and fixed-point pair

#1 is the unit version and #2 the entry index with index < count. For representable inputs #3 and #4 use q = trunc(float32(x × 64)), sign-extended as i16. Reconstruct q/64 with absolute truncation error below 1/64. The caller supplies implicit constant 0 for diagnostic label Amaranth. It consumes no payload bit. Quantity and units remain open.

### F061 · Version and five state switches

#1 is the unit version. Each of #2–#4 sets one of two state slots. Under the object-state gate #5 selects 0.0 or 1.0. #6 invokes an update when set and otherwise assigns directly. Decode five individual bits.

### F070 · Version, entry index and fixed-point pair

#1 is the unit version and #2 the entry index with index < count. For representable inputs #3 and #4 use q = trunc(float32(x × 64)), sign-extended as i16. Reconstruct q/64 with absolute truncation error below 1/64. The caller supplies implicit constant 1 for diagnostic label Daisy. It consumes no payload bit. Quantity and units remain open.

### F0D7 · First-field components

One producer adds the three components returned by the native unit__invulnerabilityOffset lookup to a unit vector component by component and writes three f32 values in #1. This does not establish a protection toggle.
