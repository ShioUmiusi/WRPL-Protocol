---
title: ECS replication components
---
Type 6 · `ecs.control.0x22` and `ecs.control.0x23`. The block layout is **verified** for the documented recordings. Names are **observed** matches. Recheck the template and type when the build changes.

## Reading an update

1. Count from the control byte. At `+5`, read plain bytes for `0x22` or decompress the LZ4 block for `0x23`. Read the 16-bit sequence number.
2. A zero bit ends the entity stream. On one, read the server EID and ULEB128 byte count `n`. Check that `end = currentBit + 8*n` fits the parent stream.
3. Inside the block, each one bit introduces a ULEB128 server component index. Resolve it against the active EID’s [template](../templates/) and read the typed value. Repeat until a zero bit. Allow fewer than eight padding bits.
4. Resume at `end` without aligning. A block can contain several updates. If a value fails, record the failure and skip to the validated end. An invalid outer length requires stopping that stream.

## Name lookup

Use the `ecs.component` namespace. Compute FNV-1a over the exact UTF-8 spelling, starting at `2166136261`. XOR each byte, then multiply by `16777619` modulo `2^32`. Compare with the recorded definition. The server index only selects that definition within the match.

| Hash | Candidate name | Template | Type |
| --- | --- | --- | --- |
| `0x9EAD41DB` | `equip_storage__repairTimer` | `fortification` | `float` |
| `0x477495E4` | `equip_storage__current` | `fortification` | `float` |
| `0x1AD73F9A` | `equip_storage__relHp` | `fortification` | `float` |
| `0xCC4034FA` | `tank_factory__spawnPoints` | `fortification` | `float` |
| `0x96B0BD40` | `ri_extra__riSyncDesc` | `ammo_box_primary` | `rendinst::RendInstDesc` |
| `0x302A80C9` | `nuclear_escalation_awacs__isActive` | `nuclear_escalation_awacs` | `bool` |
| `0xA697C5DC` | `nuclear_escalation_awacs__detectedUnits` | `nuclear_escalation_awacs` | `ecs::EidList` |
| `0x43F23139` | `aps__rearmState` | `unit_aps` | `int` |
| `0x07477738` | `aps__timeToRearm` | `unit_aps` | `float` |
| `0x893DE59E` | `aps__shotCountRemain` | `unit_aps` | `ecs::IntList` |
| `0x175F954E` | `aps__timeToReady` | `unit_aps` | `ecs::FloatList` |
| `0x34BD8C00` | `aps__demandAngles` | `unit_aps` | `ecs::Int16List` |
| `0x67AA31B4` | `aps__engaged` | `unit_aps` | `ecs::BoolList` |

The radar and APS fields match both name and type hashes in 101421 construction templates. See [Datamine matching](../../datamine/).

## Aircraft lists for ground-based long-range radar

The full receiver template is `tank+unit_death_substract_team_tickets+nuclear_escalation_awacs`. The suffix `awacs` belongs to the mission template. Read `unit__className` at construction to identify the ground radar model. Observed classes include `tankModels/ussr_ai_aew_radar_55j6` (55J6) / `tankModels/us_ai_aew_radar_tps_59` (TPS-59). Maintain separate state for each receiver lifetime in packet order.

- Read `0x302A80C9` as one bit. Typical intervals are about 30 seconds from 1 to 0 and 60 seconds from 0 to 1. Repeated writes of the same value occur. Use observed updates for timing.
- For `0xA697C5DC`, read a compressed element count followed by server EIDs including generations. Zero denotes an empty list. Resolved members were live aircraft. Aircraft can remain alive after removal. Process destruction independently.
- Both empty and populated updates followed a flag value of 1. Shifting lookup times by 30 seconds in either direction placed bracketed observations in state 0. This supports an association with an active phase. Single-target lock, team filtering and the precise trigger remain unresolved.

## Active protection template

For `tank+unit_aps+player_unit`, read `aps__demandAngles` as a compressed count and signed 16-bit elements. Angle units, scaling and channel order remain open. The template declares `aps__engaged` as a boolean list. Its element mapping remains unresolved. Remaining rounds use `aps__shotCountRemain`.

**Sync descriptor.** For `0x96B0BD40` on `ammo_box_primary`, read two compressed integers and a third if the second is nonzero. The observed encoding consumed 64 bits. Verify the component terminator and block end after decoding the variable-length values.

## Declaration tags and replication lists

In template declarations, `_tags` and `_replicated` describe different things. `_tags` is a load-time filter. An untagged declaration always loads. A tagged declaration loads only when every listed tag is present in the active tag set of the build reading the configuration. A server build includes the `server` tag and an ordinary client does not, so `_tags: server` marks a declaration for server-side loading. A `_tags` value on a nearer group or component replaces the inherited one.

`_replicated` is a replication list, not a tag. It names components that take part in replication and is read separately from `_tags`. The `_replicate: true` boolean is a third marker with its own scope and is not the same as the `_replicated` list. A template can carry both a server tag and a replication list, and either marker can also appear without the other. Components skipped by tag filtering are left out when the replication list is built.

These are declaration-layer facts. They show which declarations a build loads and which names a list contains. A component absent from a particular replay is not thereby proven to be never sent. Runtime behaviour, the effective merged declarations and the specific recording still need their own checks.
