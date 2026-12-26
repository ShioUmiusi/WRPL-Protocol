---
title: Ship flooding and breach reconstruction
---

Resolve the full recipient EID in replay packet order and verify a live `ship` at that point. In the decompressed `0x82` bitstream read little-endian `eventType:u32`, then `unitVersion:u8`. Preserve the version and track the two snapshot types independently within each lifetime. Packet order breaks timestamp ties.

Read a separate compressed integer count for each list using its actual encoded width. Check counts against available bits, require finite floats and verify the exact valid-bit endpoint before replacing the corresponding snapshot.

## Water components

`0x93A6EC2C` · `EventShipWaterNetSync`

The count gives an even number `2N` of little-endian `f32` elements. All x components precede all y components. Derive N for each snapshot and read section i as `(values[i], values[N+i])`. For example, the first pair in `[x0,x1,y0,y1]` is `(x0,y0)`.

## Breaches

`0xBA3383C0` · `EventShipBreachesNetSync`

Read each entire list in sequence, then join by index i. The first count measures vectors and the other two measure scalars.

|Count|Element|Fields for breach i in wire order|
|---|---|---|
|N|4 × f32|Position x, y, z and size|
|3N|i32|From 3i read breach ID, packed part ID and coverage area ID|
|3N|f32|From 3i read remaining repair amount, amount leaked in and depth coefficient|

Compare adjacent snapshots by breach ID within the ship lifetime. Establish a baseline on first observation, update recurring IDs and clear the breach set on three zero counts. Leave gaps unknown. Counting messages overcounts new breaches even when the list is empty.

With one byte per count, valid lengths including the event type are `48 + 64N` bits for water and `64 + 320N` for breaches. Adjust for the actual count widths otherwise.

## Sources

WTACRP Wiki · ECS-Events · WRPL-Recognition · `ship_events.das` 78–87 · `ship_breaches.das` 852–925
