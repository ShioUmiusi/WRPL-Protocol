---
title: Layout checks and open questions
---

## Width table validation

Look up the [MPI opcode](../reference/mpi-index/) and strip its object reference and opcode. Let L be the body length in bytes, P the bit cursor after the mask and T the byte offset of the table. Decode the widths in mask order. Let W be their sum and Q the absolute bit cursor after the final descriptor.

- The table starts after the mask and within the body.
- `ceil((P + W) / 8) == T` checks that the fields reach the byte immediately before the table.
- `ceil(Q / 8) == L` checks that the last descriptor reaches the final byte.

For [F117](../reference/mpi-0xf117/), P is 24, W is 48 + 8 + 32 = 88 and T is 14. The descriptors end at bit cursor 129. The seven remaining bits were zero in the observed layout. A mandatory padding rule remains unverified.

## Dedicated length rules

| Opcode | Body length given first byte b | Open question |
| --- | --- | --- |
| D047 | `1 + 2 × (b >> 4)`, low nibble observed as zero | Engine count and RPM units |
| D048 | `1 + 24 × b` | Ownership of each record |

## Sensors and weapon state

- **F126** carries a one-bit flag immediately followed by 32 bits. Flag resets cluster near launches on some air defence vehicles. The trailing value was zero. Weapon controls, target tracking and launch require separate evidence.
- **F09A** has a 21-byte layout on aircraft, tanks and ships. Match the source aircraft by full EID, lifetime and packet order, then compare time-shifted windows. Including rocket+arh_shell changes the population. Its sources lack corresponding messages, confounding source and template effects.
- **0xA697C5DC** carries an ecs::EidList. Compare membership changes against referenced templates and destruction times.

Sources include WTACRP WRPL-Recognition, MPI-Unit, MPI-Damage and ECS-Messages.
