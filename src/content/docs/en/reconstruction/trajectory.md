---
title: Reconstructing weapon trajectories
---

Join construction, `0xF0DB` positions and direct states by match, full EID and lifetime. Keep packet order for equal timestamps. Store the construction position separately from the first observed update. Preserve the source and replay time of every point.

## Read direct bomb states

Remove compression and start offsets at the raw class header after the recipient EID. Read the nested bit length at `+6` and check the payload starting at `+8` against it. These layouts are candidates.

| Field | `0x14` | `0x30` |
| --- | --- | --- |
| Bytes from header | 125 | 78 |
| Payload bits | 930 | 553 |
| Step | `+8 u32` | `+2 u32`, `+72 u32` |
| Position | `+12 f64 × 3` | `+8 f64 × 3` |
| Orientation | `+36 f32 × 4` | `+32 f32 × 4` |
| Velocity | `+52 f32 × 3` | `+48 f64 × 3` |

Use both positions as absolute world coordinates. Check the repeated step in `0x30` and retain undecoded tail bits. Keep inconsistent records out of the motion model.

## Estimate a short gap

Start from a measured bomb position and velocity. Use metres and seconds with positive Y up. Advance velocity before position for each physics step.

```text
dt = 1 / 48
v_next = (v + [0, -9.81, 0] * dt) / (1 + 0.2 * dt)
p_next = p + v_next * dt
```

Use the difference in physics steps to reach the next state. Save the predicted point as an estimate and record the distance to the measured position as model error. Restart from the measured state. Keep replay time and physics step separately. The fitted drag term applies only to short intervals after a direct state. Leave unsupported free flight, collisions and other weapon types unmodelled.

## Match terminal events

For type 4 `FF 07 / FF 0F / FF 87 / FF 8F`, read a variable-length reference at payload offset `+4`, then a little-endian u16 message ID. Count the following offsets from the end of that ID.

- `0xF0E9` carries a short ID at `+5` and a weapon key at `+7`. Keep the short ID unresolved. Proximity to a state update alone cannot identify a collision target.
- `0xF133` carries a short ID at `+3` and a weapon key at `+5`. Decode both messages’ u32 keys like `0xF0DB`. Preserve repeated references and the original short ID.

For type 6 `msg_sink` headers `AA` or `A6`, read a variable-length weapon number, u16 short ID, one bit and three f32 components in branches `02` and `03`. For bomb branch `02`, compare weapon type and the low 11 bits of the `0xF133` short ID near destruction. For rocket branch `03`, filter by weapon number and source UID.

Require a unique match in both directions. Keep shared candidates unresolved during salvos. Plot candidate vectors separately from observations. Their timing alone cannot establish impact, fuse activation or a kill.

## Sources

WTACRP Wiki · `Weapon-Physics` · `Weapon-States` · `ECS-Messages` · `Vehicle-Lifecycle`
