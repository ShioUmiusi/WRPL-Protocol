---
title: WRPL protocol dictionary
---

Start with the [file header and compressed stream](./wire/), check the [version](./versions/), then read the [frame length, type and timestamp](./frames/). If you already have a frame, use its base type `ptype` below.

| ptype | Dictionary | Body |
| ---: | --- | --- |
| `0` | [End of stream](./frames/#control) | Empty body. Stop. |
| `1` | [Continue](./frames/#control) | Empty body. Read the next frame. |
| `2` | [FM dictionary](./fm/) | UID entries, state blocks and optional second group |
| `3` | [Chat and system messages](./frames/chat/) | Sender, text, control byte, two flags and a third string |
| `4` | [Dagor MPI](./mpi/encoding/) | Object reference → message ID → parameters |
| `5` | [Next segment](./frames/segment/) | Little-endian u16 segment ID |
| `6` | [ECS entities and messages](./entities/) | Control byte → replication or message data |
| `7` | [Replay snapshot](./frames/snapshot/) | Table → entity groups → length-bounded snapshots |
| `8` | [Opening record](./frames/#control) | Read to the declared frame boundary. |

## Look up a field

- **FM** · [Record order](./fm/) · [Engine slots](./fm/engines/) · [Sensors](./fm/sensors/) · [Designation fields v1–v15](./fm/designation/) · [Seeker state](./fm/seeker/)
- **MPI** · [Opcode index](./reference/mpi-index/) · [Body framing](./framing/)
- **ECS** · [Message classes](./ecs/classes/) · [Component hashes](./ecs/components/) · [Templates](./ecs/templates/)

## Common questions

- **How much ammunition remains?** [Stowage snapshots](./reference/ecs-event-0x68e53f5d/) distinguish empty, full and partial slots.
- **Where did a nearby explosion occur?** [Proximity damage visuals](./reference/ecs-event-0xb99f9703/) use the receiving unit’s local coordinates.
- **Where is a ship taking on water?** Compare the arrays in [flooding](./reference/ecs-event-0x93a6ec2c/) and [breach updates](./reference/ecs-event-0xba3383c0/).
- **How reliable is a field interpretation?** [F117](./reference/mpi-0xf117/) illustrates independent layout and meaning assessments.

## More topics

- [Weapon events](./systems/weapon-events/) — weapon event records and their fields.
- [Engines](./systems/engines/) — engine-related records and fields.
- [Component matching](./ecs/component-matching/) — how ECS components are matched to known definitions.

- [Python examples](https://github.com/ShioUmiusi/WRPL-Protocol/tree/main/examples/python) — standard-library entrypoints for [framing](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/framing.py), [reflection](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py), [ammunition](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/ammo.py), [naval events](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py), [D047](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d047.py), [F09A](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/f09a.py), [entity IDs](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/eid.py), and the **experimental** [F0AB](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/experimental_f0ab.py). Run `python -m unittest discover` from `examples/python`.

[Contributing and evidence requirements](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/CONTRIBUTING.md)
