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
| `0x175F954E` | `aps__timeToReady` | `tank` | `ecs::FloatList` |
| `0x302A80C9` | unknown | `tank` + `nuclear_escalation_awacs` | `bool` |
| `0xA697C5DC` | unknown | `tank` + `nuclear_escalation_awacs` | `ecs::EidList` |
| `0x34BD8C00` | unknown | `tank` + `unit_aps+player_unit` | `ecs::Int16List` |

## Aircraft lists for ground-based long-range radar

The full receiver template is `tank+unit_death_substract_team_tickets+nuclear_escalation_awacs`. The suffix `awacs` belongs to the mission template. Read `unit__className` at construction to identify the ground radar model. Observed classes include `tankModels/ussr_ai_aew_radar_55j6` (55J6) / `tankModels/us_ai_aew_radar_tps_59` (TPS-59). Maintain separate state for each receiver lifetime in packet order.

- Read `0x302A80C9` as one bit. Typical intervals are about 30 seconds from 1 to 0 and 60 seconds from 0 to 1. Repeated writes of the same value occur. Use observed updates for timing.
- For `0xA697C5DC`, read a compressed element count followed by server EIDs including generations. Zero denotes an empty list. Resolved members were live aircraft. Aircraft can remain alive after removal. Process destruction independently.
- Both empty and populated updates followed a flag value of 1. Shifting lookup times by 30 seconds in either direction placed bracketed observations in state 0. This supports an association with an active phase. Single-target lock, team filtering and the precise trigger remain unresolved.

## Active protection template

`0x34BD8C00` appears on `tank+unit_aps+player_unit`. Read a compressed count and signed 16-bit elements. An all-zero list is valid. The name `aps__shotCountRemain` hashes to `0x893DE59E` under FNV-1a. The ammunition interpretation remains unresolved.

**Sync descriptor.** For `0x96B0BD40` on `ammo_box_primary`, read two compressed integers and a third if the second is nonzero. The observed encoding consumed 64 bits. Verify the component terminator and block end after decoding the variable-length values.
