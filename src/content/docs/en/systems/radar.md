---
title: Ground radar and aircraft lists
---

The 55J6 and TPS-59 ground radars share the Nuclear Escalation [template](../../ecs/templates/) suffix `nuclear_escalation_awacs`. Read `unit__className` at creation to identify each model.

## Reconstruct the list

1. Track the full EID, lifetime and `team` of each radar and aircraft in packet order. Apply team updates after creation.
2. Maintain [0x302A80C9 and 0xA697C5DC](../../ecs/components/) per radar. The former is a bit and the latter is a server EID list. Preserve order and compare membership across adjacent snapshots for additions and removals.
3. Resolve references within each lifetime. An empty list explicitly clears membership. State before the first snapshot is unknown. Continue tracking removed aircraft according to their own lifetimes.

## Teams and rotation

Both models listed opposing aircraft at update time. An aircraft can appear on different stations in succession. Keep station–aircraft pairs when reconstructing team visibility.

Grouping writes of 1 by team gives a typical interval of about 30 seconds. An individual station commonly spends about 30 seconds at 1 and 60 seconds at 0. Repeated writes and changes in station order occur. Use actual packet order.

## Range and altitude counterexamples

Decode the complete ground stream in packet order before filtering by UID and lifetime to preserve delta baselines. Station positions stayed fixed in ground updates. Some differed from their construction position by a constant offset of about five metres. Record the position source for precise distances.

Use the translation of the radar creation transform as the station location. For each active aircraft with a unique UID, take its most recent valid type 2 position. Compare straight-line distances to opposing aircraft at the same station update.

Both models admitted a farther aircraft while a closer, higher aircraft remained outside the list. To select counterexamples, require positions at most 250 ms old and less than 50 ms apart, with a range difference over 2 km and altitude difference over 200 m. Maximum range, terrain masking, scan direction and map visibility remain open questions.

## Server rotation logic

In Datamine `2.63.0.47`, a change in `nuclear_escalation_awacs__isActive` triggers a sensor power update. Deactivation clears `nuclear_escalation_awacs__detectedUnits`, the detected unit list. Target eligibility and map visibility remain open.

Each team has a roster of live stations outside delayed status. Multiple stations rotate through 30-second work windows. A lone station alternates 30 seconds of work with 10 seconds of rest. In a three-station rotation the other two work windows account for a 60-second wait. The HUD sweep period of 10 seconds is a rendering parameter.

Earlier replays support the observable multi-station rotation. The controller fields belong to the server group. The single-station rest rule comes from the newer declaration. Apply writes at each timestamp in packet order before measuring active intervals. Repeated values continue the existing interval.

## Aircraft sensor record header

[Type 2 · Sensor records](../../fm/sensors/)

## Seeker block and slot boundaries

[Type 2 · Seeker state](../../fm/seeker/)
