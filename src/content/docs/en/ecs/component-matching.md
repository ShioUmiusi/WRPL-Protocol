---
title: ECS component matching
---
An ECS component definition carries two raw 32-bit values, one for the field name and one for the runtime type name. A declaration is supported only when the name hash, the type hash and template membership all hold for the version being checked. Check each layer separately and keep contrary evidence as a conflict.

## Matching rule

- Compute FNV-1a 32-bit over the exact UTF-8 spelling of the field name and compare it with the first raw value. Independently compute FNV-1a 32-bit over the runtime type name and compare it with the second raw value. A candidate field name matching the first value confirms only the name layer.
- Compare hexadecimal values numerically. Runtime type tables may omit leading zeros, so normalize both sides to the same width before lookup. `ecs::Array` hashes to `0f66bd43`, which is the same value as the table key `0xf66bd43`. A lookup keyed as `0x0f66bd43` that misses an abbreviated `0xf66bd43` key does not make the type unknown. A hash that remains unresolved after normalization stays unknown and must not be guessed from the field name.
- Template membership requires the component pair, formed by the name hash and the type hash, to appear in the decoded template signature for the version under examination. A template label in a protocol table may be shorthand for a full receiver template. The full name for `nuclear_escalation_awacs` is `tank+unit_death_substract_team_tickets+nuclear_escalation_awacs`, and the full name for `unit_aps` is `tank+unit_aps+player_unit`.
- Template keys are hashes of template names. A name match or a type match does not establish template membership, and template membership does not validate the two hashes.

## Versions

The observed versions are 101404, 101421 and 101431. Template membership is version-specific. The same template name can declare different component sets in different versions, and one component pair can belong to different template sets in different versions. Do not carry a match or a non-match from one version to another. Absence in one version does not cancel a match in another version.

## Entries with all conditions satisfied

The following declarations satisfy the name hash, the type hash and membership in the declared template for the listed versions.

| Field | Name hash | Template | Runtime type | Matching versions |
| --- | --- | --- | --- | --- |
| `ri_extra__riSyncDesc` | `0x96B0BD40` | `ammo_box_primary` | `rendinst::RendInstDesc` | 101404, 101421 |
| `nuclear_escalation_awacs__isActive` | `0x302A80C9` | `nuclear_escalation_awacs` | `bool` | 101421 |
| `nuclear_escalation_awacs__detectedUnits` | `0xA697C5DC` | `nuclear_escalation_awacs` | `ecs::EidList` | 101421 |
| `aps__rearmState` | `0x43F23139` | `unit_aps` | `int` | 101421 |
| `aps__timeToRearm` | `0x07477738` | `unit_aps` | `float` | 101421 |
| `aps__shotCountRemain` | `0x893DE59E` | `unit_aps` | `ecs::IntList` | 101421 |
| `aps__timeToReady` | `0x175F954E` | `unit_aps` | `ecs::FloatList` | 101421 |
| `aps__demandAngles` | `0x34BD8C00` | `unit_aps` | `ecs::Int16List` | 101421 |
| `aps__engaged` | `0x67AA31B4` | `unit_aps` | `ecs::BoolList` | 101421 |

The `nuclear_escalation_awacs` and `unit_aps` rows match their full receiver templates given above. `ri_extra__riSyncDesc` matches `ammo_box_primary` in 101404 and 101421. The other listed rows match in 101421. A match listed for one version does not assert membership in another version.

## Conflicting evidence

### Template attribution conflict

The following declarations name `fortification` as their template:

| Field | Name hash | Declared template | Runtime type |
| --- | --- | --- | --- |
| `equip_storage__repairTimer` | `0x9EAD41DB` | `fortification` | `float` |
| `equip_storage__current` | `0x477495E4` | `fortification` | `float` |
| `equip_storage__relHp` | `0x1AD73F9A` | `fortification` | `float` |
| `tank_factory__spawnPoints` | `0xCC4034FA` | `fortification` | `float` |

Their declared name hashes and runtime type hashes agree with the raw definitions observed in 101421. Their component pairs, however, do not appear in the decoded signature of the template named `fortification` in any observed version. In 101421 the pairs appear in other decoded template signatures; they are not observed in 101404 or 101431. Template attribution to `fortification` is therefore unsupported. Retain this as a conflict between the declaration and the replay signature. Do not rewrite the raw definition, relabel the template, or treat successful name and type hashing as template membership.

### Old and new candidate sets

The old and new candidate-name sets differ for some component pairs, with candidates present on only one side. A single-side candidate confirms the name hash for that side only and does not establish a declaration shared across versions. Retain both sides and mark the difference as an evidence conflict. Candidate names on both sides recompute to the name hash of their row, so these differences are not name-hash mismatches.

## Counterexamples and limits

- A field-name match explains only the first raw value. The runtime type still has to reproduce the second value from its own spelling.
- Hash equality is numeric. Leading-zero formatting in a lookup table can produce a false unresolved type; `0f66bd43` resolves to `ecs::Array` once normalized.
- A template label is not proof of membership. The literal `fortification` template exists, yet the pairs declared under that label are absent from its signature.
- Membership is version-specific. A pair matched in one version can have a different template set in another, and an unobserved pair in one version does not refute a match in another.
- Hash agreement confirms string identity under FNV-1a only. It does not prove runtime semantics, field width, wire layout or gameplay behavior.
