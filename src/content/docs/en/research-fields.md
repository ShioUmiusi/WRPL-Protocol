---
title: Research fields and counterexamples
---

## 2 · D020, D044, D045 and D11B

- `D020` uses an extended entity reference that can resolve to a live ECS object. Its four 32-bit fields do not make the first field Boolean, and the final three floats are not established as coordinates, Euler angles, units or axes. Ground, static and naval targets counter the claim that it only controls the player's tank.
- `D044`, `D045` and `D11B` share the fixed reference `0x5803`, which does not resolve to an ordinary constructed ECS entity. Only zero was observed in the one-bit `D11B` field, so its other value has no established meaning.

## 10 · F04D, F04E, F04F and F052

- `F04D` exposes three 96-bit fields that can be read as three little-endian floats. Field 4 is a statistical candidate associated with the source aircraft's near-current position and weakens under time shifts, but it is not a deterministic or bit-exact live coordinate. Field 3 is not a constant unit vector. Field 5 is neither always zero nor always near the source, and field 2 does not consistently resolve to a live object reference.
- The outer references of `F04E`, `F04F` and `F052` resolve to aircraft, without proving their inner meanings. `F052` is not established as source world velocity, and its leading byte is not reliably a target UID.

## 11 · F061, F070, F07A and F07C

- `F061` has eight-bit field 1 followed by five one-bit fields and zero padding. Repeated records for one object change the first field, so it is not a stable object state. `F070` has widths 8/16/16/16; one aircraft can receive different values in one millisecond, and equal width does not merge it with `F052`.
- `F07A` has widths 8/8/880 and is addressed to fixed object `0x5802`; its inner 864 bits are all zero. `F07C` has widths 8/72 and the same fixed target; its inner 64 bits are zero. These zero payloads do not establish mission progress, objectives, timer units or text, despite community names.

[Update on the F09F, F159 and F15E consumers and formulas](../mpi/consumers/). The observations below describe the limits of replay evidence alone.

## 12 · F093 and F09F

- `F093` has widths 16/32/96/128/96/8/1/1. Its 96-bit groups are candidate position, unit-quaternion and velocity triples, but field 1 only partially agrees with kill-report UIDs and field 2 does not bind to ECS EIDs. The complete identity semantics remain open.
- `F09F` carries `u16/u16/u32` and is followed by an `F0BD` for the same object in the same millisecond. That directional pairing does not turn its group into a trigger ID or its ordinal into a weapon slot, because the field is confounded with vehicle type and the paired ordinal differs in some records.

## 16 · F0BD, F0BC and F0D7

- `F0BD` has widths 8/8/32 and references an active ground, naval or aircraft entity. Field 3 behaves as remaining ammunition and repeats, increases and decreases, so one packet is neither a shot nor a resupply event. The first two fields are candidate indices whose weapon mapping remains unproved.
- `F0BC` contains a 16-bit value and a large variable-width bit block and occurs close to combat reports. This supports a damage-response candidate only; the 16-bit value is not directly the reported victim UID and the block grammar is unresolved.
- `F0D7` is addressed directly to global object `0x5802` and has widths 96/32/8/8/32/8/8/32/32. Its first 96 bits are finite floats compatible with a spatial triple, but no entity reference or position-stream alignment establishes their coordinate system. Its power-of-two constants and all-ones value remain raw patterns, not named states.

## 18 · F117

- Field 3 is a finite non-negative little-endian binary32 value, but its physical quantity, unit and possible squared-distance meaning are unproved.
- In the ordinary branch, the 48-bit field 1 is a stream of compressed unsigned varints. Its final four bytes are a suffix of that stream, not a separate 32-bit vehicle, entity or instance ID. An aircraft sentinel branch with the receiver `uid` prefix and `FFFFFFFF` suffix must be parsed separately.

## 21 · F129, F13A, F13C and F13E

- `F129` has widths 1/32/32/1/32. Its two one-bit fields are flags only as a hypothesis; no field-change evidence proves them change bits.
- `F13A` has widths 16/8 and `F13C` has widths 48/8/8/32; neither contains a one-bit field. Their integer fields do not establish active ECS entity references or bitmask meanings.
- `F13E` has widths 1/32/32/96. A zero-then-one sequence for field 1 on otherwise identical payloads does not prove a change bit, and field 2 does not directly identify an active ECS entity.

## 23 · F142, F144, F14B and F14C

- `F142` exposes widths 96/32/1. The 96 bits are finite as three little-endian floats, while the unresolved fixed reference prevents vehicle assignment.
- `F144` exposes four bytes; the fourth uses only low six bits in observation, but zero also occurs for ships and tanks and therefore does not classify aircraft.
- `F14B` exposes widths 1/1/1/32/32/48. Its three-bit enum is shared by aircraft and tanks, so value 4 is not a vehicle discriminator. `F14C` exposes widths 8/1/1/1; its observed tank-only reference and enum values are sample limits, not protocol restrictions or class-exclusive branches.

## 24 · F156, F159, F15E, F15F and F16A

- `F156` and `F15F` contain variable-width bit strings whose widths come from bit-position ULEB128 entries in the width table. Fixed-width parsing is a counterexample to the observed wire format. For `F15F`, recipients span multiple vehicle templates, so ship-only wording is not a constraint.
- `F159`, `F15E` and `F16A` have verified widths 16/32/32, 32/32 and 32/1/96. Finite float or vector-like values do not establish coordinates, velocity or function. `F16A` has no independent transform comparison, and small values read from the `F159` or `F15E` words do not make them floats.

## D0AD and D048

- `D0AD` has a one-bit field: its width descriptor is at the declared offset and its data bits follow the mask. Zero, one and transitions do not establish a delayed-status meaning, polarity or unit subject.
- `D048` has an outer count byte `b` and a body of `1 + 24 × b` bytes. This boundary constrains only the envelope; it does not attribute individual 24-byte records or establish their field types or semantics.
