---
title: Ammo stowage, reloads and logistics
---

## Slot snapshots

Read little-endian `eventType:u32` inside `0x82`. Only one nested stream follows `0x68E53F5D` (`EventAmmoStowageNetSync`). Read its valid bit length as an unsigned varint, align and bound the child reader. Read bits MSB first and continue without alignment after each one-bit boolean. Decode inner counts and round quantities as signed ZigZag varints. Using the unsigned representation directly misreads list lengths.

1. Read the rack count. For each rack read `isReplenishing:bool` and only when true read remaining replenishment time as `f32`.
2. Read one slot count after all racks. For each slot read `isEmpty:bool`. If empty, record zero and advance to the next slot.
3. For occupied slots read the unit-local ammo type index `u8` and `isFull:bool`. Resolve full slots from the model and slot capacity, retaining “full” if unknown. Read an explicit round count only for partial loads.

Require nonnegative counts and exact consumption of valid bits. Update by replay, full recipient EID, lifetime and slot ordinal in packet order, including timestamp ties. Repeated snapshots cannot count shots or establish target lock from frequency.

## Reload and replenishment events

|Type and declaration|Fields after type|Bits including type|
|---|---|---|
|`0x0BB08A3B` · `CmdAmmoStowageForceReloadGun`|`stowageId:i32`|64|
|`0x41D8DEA8` · `EventAmmoStowageNetSyncReplanishmentReset`|`stowageId:i32`, `endTime:f32`|96|

Track commands and deadline resets by rack ID within the same entity lifetime. Preserve the declaration spelling. Store the end time separately from remaining duration. Check subsequent slot snapshots for the reload outcome.

## MPI logistics sequences

Group by replay and the full object header preceding the ID, in packet order. Body offsets start after the ID. The 8-byte `D046` reload body has width table offset 7, mask `06` and little-endian `u16` values at `+3/+5`, provisionally group and index. At an empty `F054` rearm notice collect all preceding same-object `D046` records in that millisecond. Check for adjacent same-group indices increasing by one. Multiple matches and missing matches are possible. Gun mapping, quantities and guaranteed rearm after reload remain unverified.

Pair empty `F075` with 5-byte `F077` across timestamps, allowing unrelated messages between them. Start and end roles follow from sequence order. For `F077` use width table offset 4 and mask `02`. Read `+3 u8` and check selected empty notices in ascending bit order.

- 0 · `F033` repair
- 1 · `F054` rearm
- 2 · `F0F9` refuel

An additional `F033` follows the selected actions before `F077`. Code 0 still has a trailing `F033`, and code 1 produces two. Codes 4 and 6 remain unverified. Repair and rearm notices also occur outside sequences. A notice alone cannot prove completed repairs, and sequence duration cannot establish actual servicing time or quantities.

## Sources

WTACRP Wiki · Damage-and-Ammo · ECS-Events · MPI-Logistics · WRPL-Recognition · `ammo_stowage_events.das` 119–128 · `ammo_stowage_common.das` 763–789 · `ammo_stowage_setup.das` 537–601
