---
title: Vehicle identity and event attribution
---

Build one timeline per match and full entity ID (EID). Order events by replay time, packet order and order within the packet. Include construction and exclude destruction. Leave the end open if destruction is missing.

## Resolve references before joining events

Decode compressed server EIDs with the two-, three- or four-byte ECS rules first. Normalize each representation to the same pair.

| Representation | Index | Generation |
| --- | --- | --- |
| Unpacked 32-bit component | `value & 0x3fffff` | `value >>> 22` |
| Weapon batch reference | `entity >>> 10` | `entity & 1023` |

For a position or combat report carrying only a unit UID, select active entities with that UID at the event time in the same match. Attach the event only to a unique match. Keep unmatched events and ambiguous candidates for review. Zero can be a valid UID or slot. In `0xF058` fields 3 and 4, mask with `0x7ff` and treat `0x7ff` as absent.

## Track ownership and control

1. Follow `ownedByPlr` to `sync_player` and read `base_player_id`. Cross-check `unit__playerId` when present. Keep report player fields alongside the resolved owner.
2. Apply type 6 `22/23` replication changes in order. Clearing the reference ends the ownership interval. Keep tracking the vehicle. Record `possessed` and `possessedByPlr` independently and leave control unknown until supported.
3. Resolve `unit__changedFromEid` against the full match history. Verify earlier construction and matching owner. Keep separate tracks even when a destroyed predecessor shares the UID or both entities remain active. Create links only from explicit references.

Record construction, first position, changes to `grid_obj__hidden`, launch and takeover separately. If a player switches to a drone and returns, retain both vehicles and split the control intervals. A return invalidates an earlier proposed permanent loss of control.

## Close a sortie

Associate support with the match, full player EID and main-vehicle sortie number. Record a direct parent reference when available. Mark inferred parents as candidates. When combat permanently ends control of the main vehicle, close that sortie’s support rights and any active support control interval. Keep surviving support entities tied to their original sortie.

For playback, count a vehicle loss once at confirmed permanent combat loss of control. Preserve a time range if that is all the evidence supports. Continue plotting observed wreck positions. Record reports, score changes, ownership release and destruction at their own times.

At replay end, stop each track at its last observation. Leave unobserved destruction and uncertain loss times open. Settlement cleanup and gaps in position updates alone provide insufficient evidence of a combat loss.

## Sources

WTACRP Wiki · `Vehicle-Lifecycle` · `First-Position` · `ECS-Control` · `Dagor-MPI` · `Weapon-States`
