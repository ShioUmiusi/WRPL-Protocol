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
| `0x302A80C9` | unknown | `tank` | `bool` |
| `0xA697C5DC` | unknown | `tank` | `ecs::EidList` |
| `0x34BD8C00` | unknown | `tank` | `ecs::Int16List` |

**Counterexamples.** A valid first index in `0x22` led to an incomplete `RendInstDesc` decode. Keep the value unresolved. An `EidList` establishes the element type only. Sensor ownership and gameplay triggers remain **unknown** from these fields alone.

## Sources

WTACRP Wiki · ECS-Messages · ECS-Control. DagorEngine · `Connection::readReplicationPacket`, `Object::deserializeComps`, `read_component_index`. War Thunder Datamine · `factory_equip.blkx` (storage), `factory_tank.blkx` (spawn points).
