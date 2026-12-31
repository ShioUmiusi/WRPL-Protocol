---
title: Ground radar, sensor records and seeker blocks
---

The 55J6 and TPS-59 ground radars share the Nuclear Escalation [template](../../ecs/templates/) suffix `nuclear_escalation_awacs`. Read `unit__className` at creation to identify each model.

## Reconstruct the list

1. Track the full EID, lifetime and `team` of each radar and aircraft in packet order. Apply team updates after creation.
2. Maintain [0x302A80C9 and 0xA697C5DC](../../ecs/components/) per radar. The former is a bit and the latter is a server EID list. Preserve order and compare membership across adjacent snapshots for additions and removals.
3. Resolve references within each lifetime. An empty list explicitly clears membership. State before the first snapshot is unknown. Continue tracking removed aircraft according to their own lifetimes.

## Teams and rotation

Both models listed opposing aircraft at update time. An aircraft can appear on different stations in succession. Keep station–aircraft pairs when reconstructing team visibility.

Grouping writes of 1 by team gives a typical interval of about 30 seconds. An individual station commonly spends about 30 seconds at 1 and 60 seconds at 0. Repeated writes and changes in station order occur. Use actual packet order.

## Range and altitude counterexamples

Decode the complete ground stream in packet order before filtering by UID and lifetime to preserve delta baselines. Station positions stayed fixed in ground updates. Some differed from their construction position by a constant offset of about five metres. Record the position source for precise distances.

Use the translation of the radar creation transform as the station location. For each active aircraft with a unique UID, take its most recent valid type 2 position. Compare straight-line distances to opposing aircraft at the same station update.

Both models admitted a farther aircraft while a closer, higher aircraft remained outside the list. To select counterexamples, require positions at most 250 ms old and less than 50 ms apart, with a range difference over 2 km and altitude difference over 200 m. Maximum range, terrain masking, scan direction and map visibility remain open questions.

## Server rotation logic

In Datamine `2.63.0.47`, a change in `nuclear_escalation_awacs__isActive` triggers a sensor power update. Deactivation clears `nuclear_escalation_awacs__detectedUnits`, the detected unit list. Target eligibility and map visibility remain open.

Each team has a roster of live stations outside delayed status. Multiple stations rotate through 30-second work windows. A lone station alternates 30 seconds of work with 10 seconds of rest. In a three-station rotation the other two work windows account for a 60-second wait. The HUD sweep period of 10 seconds is a rendering parameter.

Earlier replays support the observable multi-station rotation. The controller fields belong to the server group. The single-station rest rule comes from the newer declaration. Apply writes at each timestamp in packet order before measuring active intervals. Repeated values continue the existing interval.

## Aircraft sensor record header

For build `2.63.0.50`, the aircraft replay writer and the existing reader layout support the following record structure. An eight-bit list count precedes the records. Each record starts with one independent boolean bit stored from its own field and excluded from the following byte. The next eight bits pack `kind` in the high nibble and `slot` in the low nibble. Preserve the full byte and both nibbles. The reader branches on `kind` but not on `slot`; the writer still takes `slot` from a separate field, so the low nibble is not unused.

For `kind = 1`, the next bit is a serialization gate derived from optional state fields. The writer emits zero when the first boolean is zero and both signed optional fields are negative, and one otherwise. Zero ends the record before its state body. One introduces the body, which contains a packed 16-bit field, a 32-bit field, three quantized 16-bit fields and a conditional byte. A common conditional tail follows: its leading bit is zero when the tail is absent and one when a six-bit count, that many 32-bit values and a final six-bit field follow.

This gate is not an independently stored raw value, and its condition does not directly declare tracking or lock. Earlier reader descriptions remain compatible at the bit-consumption level: `type = st >> 4` names `kind`, and `A` is this derived gate for `kind = 1`. Other reader branches and the common tail do not by themselves assign meanings to `kind` values, `slot` numbers, state fields or list entries. Kind, slot and list presence do not establish sensor model, target identity, tracking or lock.

For kind 1, the top bit of the packed word gates the first optional byte. Then read one more flag and, if set, a second byte before entering the common tail.

The current writer dispatches the remaining `kind` values as follows. These widths describe encoding; the physical meaning of each value is still open.

| `kind` | Fields after the nine-bit header |
| ---: | --- |
| 2 | Only an active in-memory state writes more data: one flag, a quantized 16-bit value, two 96-bit blocks and a 32-bit value, then the common tail. |
| 3 | Only an active in-memory state writes more data: one flag and an optional 96-bit block, then 96, 128, 32 and 32 bits, followed by the common tail. |
| 4 | One flag and an optional 96-bit block. A second flag may introduce another bit and a 16-bit value encoding a number clipped to 0–10 with multiplier 6553.5. The common tail follows. |
| Other | The common tail only. |

The writer uses the full byte as the common tail's array count while storing six count bits on the wire. The count therefore needs an upstream bound of 63 for an exact round trip; that bound has not been established at this writer.

## Seeker block and slot boundaries

For build `2.63.0.50`, the paired writer and readback path establish an optional seeker block. Its first bit is a guard derived from the slot array: one when at least one slot entry is non-empty, zero when all slots are empty. A zero guard ends the block. A one guard is followed by a 32-bit unsigned bit length for the complete slot payload. The length excludes the guard bit and the length word itself.

Each slot begins with one presence bit. An empty slot consumes only that bit. A present slot then contains a 32-bit word followed by a variable-length state body written through the carried object's virtual method. The body width and interpretation depend on that object. No slot count is written inside the payload, and there is no fixed per-slot wire size or alignment between slots. Readers that skip the block use the enclosing bit length to find the payload end.

Count from the presence bit of an occupied slot. In this build `[1,33)` holds a little-endian key matched against the slot’s candidate table. Its identifier namespace is open. `[33,41)` holds the guidance category registration index. In checked 101404 and 101421 records, three zero bytes in the middle make the 1+4 and 4+1 splits numerically indistinguishable.

`0 optical`, `1 opticalFlow`, `2 laser`, `3 radar`, `4 sonar`, `5 sns`, `6 saclos`, `7 mclos`

One category can have multiple object layouts. For `OpticalGuidanceLock`, `[41,49)` is a signed state byte. Read an extra u32 only for `0x21`, followed by one unconditional u32. State `0x31` takes just the unconditional word. Next come one bit, a presence bit gating a u8 (default `0xFF`), a presence bit gating a substate, a nested object and a final bit. When the object layout is unknown, skip to the enclosing block end using its bit length.
