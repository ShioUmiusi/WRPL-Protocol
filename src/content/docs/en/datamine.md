---
title: Matching Datamine to replays
---

Configuration revision `2.63.0.47` corresponds to Datamine commit `3acfb7c4`. Record the replay header version separately. The aircraft and submarine settings below await verification against corresponding replays.

## Resolve a configuration

For laser seeker gains, see [field calculations and worked examples](../reconstruction/calculations/).

| Replay key | Lookup | Check |
| --- | --- | --- |
| Construction component `unit__className` | Select a directory by base template, then match the model | Require a unique file and preserve country and variant suffixes |
| Two u32 component identifiers | Apply 32-bit FNV-1a separately to the original component name and runtime type | Match both hashes and the receiving template |
| Script event `eventType` | Hash the declared event name using 32-bit FNV-1a | Verify direction, nested bit length, field order and endpoint |

Observed aircraft names resolve under `gamedata/flightmodels/`. Prefixes `tankModels/` and `ships/` map to `gamedata/units/tankmodels/` and `gamedata/units/ships/`. Append `.blkx` and retain ambiguity on case-folding collisions.

For example, `nuclear_escalation_awacs__detectedUnits` and `ecs::EidList` hash to `0xA697C5DC` and `0x5A0BA408`. The replay template and replicated values agree with the clearing operation in the newer script. See [radar lists](../systems/radar/) and [component definitions](../ecs/components/).

## Stealth aircraft · configuration only

Read the airframe multipliers with the prefix `radarCrossSectionAspectMult` and the three suffixes below. Keep each weapon slot’s `rcs` separately.

| Model | Front | Side | Rear |
|---|---:|---:|---:|
| `f_35a` | 0.006923 | 0.01384 | 0.069 |
| `j_35` | 0.006 | 0.012 | 0.06 |

Match the actual model and loadout at construction. A detection at a particular time requires sensor or contact-list evidence. Combining the multipliers, bay-door effects and detection ranges remain open questions.

## Submarines · configuration only

These models declare both `isSubmarine = true` and `type = typeSubmarine`. The columns preserve the configured values.

| Model | submergedDepth | periscopeDepth | maxSubmarineControlDepth |
|---|---:|---:|---:|
| `germ_sub_type_7` | 1.2 | 7.0 | 150.0 |
| `germ_sub_type_7b` | 1.5 | 8.0 | 200.0 |
| `germ_sub_type_7c_41` | 1.6 | 9.0 | 250.0 |
| `germ_sub_type_9c_40` | 1.2 | 9.0 | 200.0 |
| `us_sub_cachalot` | 2.8 | 12.0 | 100.0 |
| `us_sub_dolphin` | 3.5 | 10.0 | 100.0 |
| `us_sub_plunger` | 3.0 | 9.0 | 100.0 |
| `us_sub_porpoise` | 3.5 | 11.0 | 100.0 |

These models set `haveActiveSonar` to false and `haveEchoVision` to true. German and US configurations reference GHG and JT hydrophones respectively. Check hydrophones, sonar warnings, active emission and contact lists independently.

## Validate a new replay

Resolve the base template and model at construction. Track complete EID lifetimes and retain timestamps and coordinate frames. Establish the water surface, hull origin and orientation before comparing depth against periscope, ballast and acoustic state changes. Check [versioned class headers](../versions/) when dispatching events.

## Gun property migration

Starting with Datamine `2.62.0.35`, the `custom_gun_properties` template uses `custom_gun_properties__groups:array`. The earlier `custom_gun_properties__tiggerGroupNo` (original spelling) selected groups by integer list. Each new entry selects a group by its `triggerGroup` name.

The mission script reads the same five parameters inside each group after dropping the `custom_gun_properties__` prefix. Missing values default to `-1`.

- `aimMinDist`, `aimMaxDist`
- `attackMaxDist`, `attackMinHeight`, `attackMaxHeight`

Groups can now carry distinct settings. When normalizing legacy data, apply the shared settings to each selected group and preserve original group numbers. The array name hashes to `0xF34BDCFB`. Its replay encoding awaits verification.
