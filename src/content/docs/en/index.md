---
title: War Thunder Replay Protocol Reference
---
Start at a file offset or look up a single message. Press **Ctrl + K** to find a hex identifier, event name or field.

[Datamine matching](./datamine/) · [MPI index](./reference/mpi-index/) · [ECS classes](./ecs/classes/) · [Component hashes](./ecs/components/) · [Reconstruction](./reconstruction/identity/) · [Research fields](./research-fields/) · [Open questions](./research/)

## Reading a replay

1. [File format and framing](./wire/) — locate the compressed stream, recover timestamps and read packet types.
2. [MPI messages](./mpi/) — read type 4 object references and field tables, then check the evidence for each interpretation.
3. [ECS entities and messages](./entities/) — track full EIDs and dispatch replication blocks and independent messages.

## Common questions

- **How much ammunition remains?** [Stowage snapshots](./reference/ecs-event-0x68e53f5d/) distinguish empty, full and partial slots.
- **Where did a nearby explosion occur?** [Proximity damage visuals](./reference/ecs-event-0xb99f9703/) use the receiving unit’s local coordinates.
- **Where is a ship taking on water?** Compare the arrays in [flooding](./reference/ecs-event-0x93a6ec2c/) and [breach updates](./reference/ecs-event-0xba3383c0/).
- **How reliable is a field interpretation?** [F117](./reference/mpi-0xf117/) illustrates independent layout and meaning assessments.

## More topics

- [Weapon events](./systems/weapon-events/) — weapon event records and their fields.
- [Engines](./systems/engines/) — engine-related records and fields.
- [Component matching](./ecs/component-matching/) — how ECS components are matched to known definitions.
- [FlightModel snapshots](./reconstruction/flight/) — bit-packed FlightModel records and optional second-group boundaries.
- [Python examples](https://github.com/ShioUmiusi/WRPL-Protocol/tree/main/examples/python) — standard-library entrypoints for [framing](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/framing.py), [reflection](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py), [ammunition](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/ammo.py), [naval events](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py), [D047](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d047.py), [F09A](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/f09a.py), [entity IDs](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/eid.py), and the **experimental** [F0AB](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/experimental_f0ab.py). Run `python -m unittest discover` from `examples/python`.

[Contributing and evidence requirements](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/CONTRIBUTING.md)
