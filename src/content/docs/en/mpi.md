---
title: MPI messages and key fields
---

For top-level **type 4** messages, read little-endian values. At the start of the packet body, read a `u16` object reference. If its low 11 bits equal `0x7FF` and the word differs from `0xFFFF`, consume a ULEB128 extension. The next `u16` is the hexadecimal message ID. **+0** starts immediately after that ID. Type 6 uses a separate dispatch table.

For layouts with a width table, read its relative offset at `+0` (`u16`) and the ULEB128 mask at `+2`. Visit set bits from low to high. `#n` denotes bit position n. Check that the packed fields end at the table after rounding up to a byte.

## Evidence and scope

Unmarked IDs have a functional association in both sources. **†** marks functions accepted by WRPL-Recognition but tentative in MPI-Index. **‡** marks the reverse case, pending review in WRPL-Recognition. Message names and individual field meanings can still be tentative.

## Combat and reports

| ID | Function and fields |
| --- | --- |
| `F058` | Kill report. #2 is a vehicle string with a `u8` byte length and may be empty. Mask #3 (victim) and #4 (killer) with `0x7FF` to get UIDs. The result `0x7FF` means no object. #10 and #12 may identify the weapon used and the weapon destroyed. |
| `F056` / `F157` | Critical hit / severe damage. Both carry victim UID (`+3 u16`), a role-unresolved `u32` at +5, vehicle byte length N at +9, N bytes, then attacker UID (`u16`). F056 ends with `is_fire` and `unitType` (one byte each), F157 with `unitType` alone. |
| `D0FE` / `F0C2` | Hit replay with both vehicle models, ammunition and instance keys / hit record with spatial references for both sides. |
| `F0E9` / `F133` | Hit effects / explosion notification. Match the full entity ID (EID) against weapon state. |
| `F078` † | Reward or streak. For object `0x5802`, read the token length at `+7 u8`, then the token (e.g. `hidden_kill`). Keep trailing bytes separate. |

MPI-Damage still treats `F09A` as tentative. Its width table remains unverified, so preserve the raw payload. Timing alone cannot establish HP changes, lock-on or launch.

## Units and weapons

- `F073` and `F074` share a ground movement reader. The ID alone cannot establish replay origin. `F0DB` batches weapon positions keyed by full EID.
- `F01B` † carries firing state (group and unknown value, both `u8`). Match `F01C` stop events by entity and group (`u8`). Refreshes and repeated stops make event counts unreliable for counting shots.
- `F0B1` records a single shot as three `u8` fields. The first may index the weapon configuration, the others are unresolved. Salvo timing alone cannot identify the barrel.
- `F04B` ‡ has an empty body. MPI-Unit associates it with death. Track entity destruction separately.

## Logistics

`D046` signals reload. The two `u16` fields at +3 and +5 may be group and index. Several reloads may precede one `F054` rearm notification. Ammunition quantity remains unknown.

Pair `F075` † (empty start) with `F077` † (end) by full object reference in packet order. Bits 0–2 of the end code (`+3 u8`) select empty notifications in order — `F033` repair, `F054` rearm, `F0F9` refuel. An extra `F033` precedes the end even for code zero. It cannot establish repair completion on its own.

## Mission

- `F0C3` carries start parameters. Read candidate seconds at `+3 f64`, N at `+11 u8`, then a compressed bit length of `32 × N` and `4 × N` bytes. Repeats can occur within a match. `F05D` is an optional empty end-stage notification. Fade and outcome remain unverified.
- `F028` runs a trigger action. Read a `u8`-length ASCII name, a parameter block prefixed by compressed byte count, then a `u16` array prefixed by compressed bit count. Select parameters by action name.
- `F0DF` carries weather and lighting keys such as `sunDir`, `wind` and `serverTime`. Units remain open. `F0EC` uses `name` and `action` to show or hide a hint (`show` / `hide`).

## Replay and replication

- `D039` carries deferred object construction data. The runway marker branch exposes model and direction. `D043` carries camera parameters. Read four `f32` values at +4 as a possible quaternion and three each at +20, +36 and +48 as vectors. Component order and frame remain open.
- `D04A` † batches properties on object `0x5803`. Read N at `+2 u16`, then N pairs from +4 (`u16` key and 32 raw bits). Cockpit attribution, names and units remain tentative.
- `F02D` on object `0x5802` begins with a compression byte. Zero leads directly to a reflection batch. Otherwise skip two ULEB128 values and decompress with Zstandard. `F0AA` starts directly with a single-record batch. Read a `u16` count, then a `u16` byte length per record excluding itself. Each record begins with an object reference. Slot records are one subtype.

## Sources

WTACRP · `MPI-Index`, `WRPL-Recognition` (type 4 and cross-check), `Dagor-MPI`, `MPI-Combat`, `MPI-Damage`, `MPI-Unit`, `MPI-Logistics`, `MPI-Mission`, `MPI-Replay`.
