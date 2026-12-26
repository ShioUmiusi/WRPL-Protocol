---
title: ECS entity templates
---
Type 6 · `ecs.control.0x24`, `ecs.control.0x25`, `ecs.control.0x26`. Record framing is **verified** for the documented layouts. Reset template IDs, server component indices and active EIDs at each match boundary.

## Construction order

| Field | Read rule |
| --- | --- |
| Body | Start at control offset `+1`. Use plain bytes for `0x24` and LZ4 block output for `0x25`. |
| Count | Read `u8 + 1` once per body. |
| Record | Read a [server EID](../../entities/) and a ULEB128 byte length. Bound the block before reading it. |
| Template | Read a ULEB128 ID at block start. On first use read the name, a little-endian `u16` count and that many component entries. |
| Entry | Read a ULEB128 server index. Only a new index consumes two additional raw `u32` words. Preserve both in order. |

A new template can reuse an existing component index. Reading two extra words there shifts the next entry. A known template reuses the entire list. Check that the next record starts at the declared end even when component values fail. Retain the creation and mark incomplete definitions unresolved.

At `0x26`, read `u8 + 1` at `+1` and server EIDs from `+2`. Close each matching `(index, generation)` in packet order. Keep historical entries for predecessor lookups. A three-byte EID uses `thirdByte + 2` for its generation.

## Observed template contexts

- **`aircraft`, `tank` with `player_unit`** — Keep `dummy_plane` as a placeholder in the predecessor chain. A `unit__changedFromEid` predecessor may already be destroyed or still active. Check creation order and ownership.
- **`sync_player`** — Follow `ownedByPlr` to this template. When [replication](../components/) clears the reference, close ownership only. Track `possessedByPlr` separately.
- **`bomb`, `rocket`** — The observed weapon data starts with a variable-length weapon ID, two server EIDs, a flag byte and a 99-byte region. The first reference may identify the source. A plain `rocket` leaves guidance **unknown**.
- **`msg_sink`** — Select the [message layout](../classes/) by recipient and raw header. The source may be another entity.

## Sources

WTACRP Wiki · ECS-Control · Vehicle-Lifecycle · Weapon-States · ECS-Messages. DagorEngine `dagor_2026_08_01` · `connection.cpp` 65–89 (server EID).
