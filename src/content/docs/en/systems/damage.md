---
title: Part damage, repairs and fire
---

## Part state and restoration

Identify the replay’s header pair `A0/AA` or `A6/AC` for recipients whose first template segment is `tank`. Count offsets and lengths from the decompressed raw header, inclusive. Use little-endian scalars. The same `AA/A6` headers on `msg_sink` have other layouts. Direct outer dispatch can bypass the inner `82` hash registry.

|Header|Bytes|Offsets and fields|
|---|---|---|
|`A0/A6`|7|`+1 u32 packedPartId`, `+5 u16 hpFixed`|
|`AA/AC`|9|`+1 u32 packedPartId`, `+5 f32 hp`|
|`88`|14|`+1 i32 toolkitCount`, `+5 f32 delayToRepair`, `+9 f32 remainingRepiarTime`, `+13 bit 1 repairWithoutModsOnly`|
|`8E`|33|Fire fields below|

Group by replay, full recipient EID, lifetime and raw part key. Preserve every update in packet order at equal timestamps. Low and high `u16` halves are candidate `partId/globalId` values. A low half of 266 would truncate in a byte. The seven-byte layout supports an estimate of remaining durability as `raw / 65535`. Preserve raw values and leave missing observations unknown. This layout lacks room for both HP values and the source of a full `EventUnitDamage`.

For consecutive states at distinct milliseconds, use only the last same-key nine-byte restoration strictly between their timestamps. The layout matches `EventDamagePartRestored`, emitted for partial recovery and completed repairs. Compare against an upper bound of `ceil(65535 × hp)`. Exact rounding remains unresolved. The later value may fall below the bound or show no net increase. Leave rises without a matching restoration unexplained.

Read only the first bit of the final `88` byte and skip padding. Preserve the declared spelling and negative timers. Check positive vehicle countdowns against elapsed seconds. Negative values cannot date completion, and vehicle timers cannot quantify part recovery.

## Fire, extinguishers and overheating

For `8E` read the packed key at `+1 u32` and preserve two unknown bytes at `+5`. Read fire parameters at `+7 i32` and a possible effect ID at `+11 i32`. Preserve the entire candidate source short ID at `+15 u16`. Split the possible projectile key at `+17 u32` into index `key >>> 10` and generation `key & 1023`. The three `f32` values at `+21` lack a verified coordinate frame.

Match the packed key and parameter ID in the same recipient’s fire list within ±60 ms. Check a constructed weapon’s key and low 11 source bits, then look for destruction and an `F133` with the same key and full raw short ID in that window. Preserve ambiguity. Timing alone cannot identify the attacker.

For these `82` events count offsets from the little-endian `u32` type.

- `0x589C510A` · `EventFireSystemNetSync` reads `isBurning:bool` followed immediately by an unaligned variable count of `i32` elements. Each triple holds packed key, parameter ID and attached effect ID (−1 allowed). Trust the flag even when burning with an empty list.
- `0xCC8B46CA` · `EventExtinguishSystemNetSync` carries crew busy time remaining, extinguishing time remaining and wait until next use as `f32` at +4, +8 and +12, then remaining count as `i32` at +16. Preserve negative timers.
- `0xC3125684` · `EventEngineOverheatDamage` carries only `start:bool`. Zero radiator HP can trigger onset. Multiple zero keys on the vehicle within ±60 ms prevent unique identification. Respawn, vehicle repair or radiator recovery can trigger cessation.

## Proximity visual points

In `82`, `0xB99F9703` (`EventProximityVisualDamageNetSync`) gives a local explosion point at +4 (`3 × f32`) and a property ID `projectilePropsId:u32` at +16. It cannot identify a projectile EID. At +20 read an unsigned variable bit length and align. Expect `directionsCount:i32` then N pairs of `partId:i16` and `pos:3 × f32`. Verify `32 + 112N` valid child bits.

Transform both points with the recipient pose at event time including translation. Use `normalize(P − E)` only for distinct points. Keep local points if pose is missing. Resolve id against the recipient part table and preserve duplicates and order. Visual points may be shuffled and truncated. Limits by globalId cannot be applied to wire id. The points cannot establish full penetration paths or damage amounts.

## Sources

WTACRP Wiki · Part-Damage-and-Repair · ECS-Events · Damage-and-Ammo · `dm_events.das` 5–9 · `repair_system_events.das` 24–30 · `fire_system.das` 181–218, 282–296 · `tank_engine.das` 99–173
