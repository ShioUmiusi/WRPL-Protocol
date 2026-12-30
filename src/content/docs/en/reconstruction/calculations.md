---
title: Field calculations and worked examples
description: Apply filterAlpha and filterBetta, test a reference point projection and reconstruct a candidate direction from packed angles.
---

| Lookup | Inputs | Evidence |
| --- | --- | --- |
| [Filter gains](#filter-gains) | `filterAlpha`, `filterBetta`, prior state, observation and time step | Verified configuration and engine math. The weapon call site remains open. |
| [Reference point projection](#reference-point-projection) | `v2`, `v5`, `v6`, packet time, A and B | Hypothesis for a branch of version 101404 |
| [Direction](#direction) | `packedEuler`, relative yaw and pitch | Geometric hypothesis for version 101345 |

## Filter gains

In Datamine revision 2.63.0.47 the AS-30L and AGM-114K laser seeker blocks specify `filterAlpha = 0.85` and `filterBetta = 0.2`. Preserve the spelling of both keys. Read the relevant weapon revision before using these values. Dagor's generic filter uses dimensionless gains. Linking these weapon settings to that function still requires a caller.

[AS-30L](https://github.com/gszabi99/War-Thunder-Datamine/blob/3acfb7c4b6c7b0ca2b7b62928819c5145e095081/aces.vromfs.bin_u/gamedata/weapons/rocketguns/fr_as30l.blkx#L113-L126) · [AGM-114K](https://github.com/gszabi99/War-Thunder-Datamine/blob/3acfb7c4b6c7b0ca2b7b62928819c5145e095081/aces.vromfs.bin_u/gamedata/weapons/rocketguns/us_hellfire_agm_114_k.blkx#L121-L134) · [Dagor — simulate_ab_filter](https://github.com/GaijinEntertainment/DagorEngine/blob/9639942de5a8e5b01d91977f60ed82cda22d5f41/prog/dagorInclude/math/dag_control.h#L199-L255) · [safeinv](https://github.com/GaijinEntertainment/DagorEngine/blob/9639942de5a8e5b01d91977f60ed82cda22d5f41/prog/dagorInclude/math/dag_mathBase.h#L278-L324)

For one update, take the previous position X, velocity V and new measured position Z in a common frame. With positions in metres and the simulation step dt in seconds, V is in m/s. Both corrections use the **same prediction residual**. Carry the updated pair into the next step.

```text
predicted = X + V × dt
residual  = Z − predicted
X_next    = predicted + filterAlpha × residual
V_next    = V + filterBetta × residual × safeinv(dt)
```

For X = 100, V = 10, Z = 105 and dt = 0.25, the prediction is 102.5 and the residual is 2.5. The position correction is 2.125 and the velocity correction is 2. A single snapshot can leave both the prior state and the simulation step unknown. Substituting the packet interval needs independent validation.

The limited overload accepts both corrections only when the speed change is strictly below `accel_lim × dt` in magnitude and the resulting speed is strictly below `rate_lim`. For Point3, compare vector norms with nonnegative limits. On rejection the try function leaves the state intact and the outer update advances position using the old velocity. The example implements the outer function for a scalar. Dagor's safe reciprocal returns zero for magnitudes at or below its small-number threshold. Python precision suffices for these synthetic checks.

```python
def update(x, v, z, dt, alpha, betta, limits=None):
    predicted = x + v * dt
    residual = z - predicted
    inv_dt = 1.0 / dt if abs(dt) > 4e-19 else 0.0
    delta_v = residual * inv_dt * betta
    if limits is not None:
        rate_lim, accel_lim = limits
        if abs(delta_v) >= accel_lim * dt or abs(v + delta_v) >= rate_lim:
            return predicted, v
    return predicted + alpha * residual, v + delta_v


args = (100, 10, 105, 0.25, 0.85, 0.2)
assert update(*args) == (104.625, 12.0)
assert update(*args, limits=(20, 8)) == (102.5, 10)
assert update(*args, limits=(12, 20)) == (102.5, 10)
assert update(*args, limits=(20, 20)) == (104.625, 12.0)
assert update(100, 10, 105, 0, 0.85, 0.2) == (104.25, 10)
```

## Reference point projection

This calculation uses each entry's `v2` to select an input within the aircraft snapshot. A zero-valued entry can still supply a reference point. Reconstructing a projectile in flight requires its own identity and time series.

**Hypothesis.** For the Belgian F-16A branch in 101404, first parse the [FlightModel target block](../flight/). Local aliases `v2`, `v5` and `v6` mean the second byte of target step 1, the step 4 word reinterpreted as little-endian binary32 seconds, and the step 3 point on the V = 1 branch, respectively. Read P from that point as three little-endian binary32 values.

Restrict this check to the observed `v1 = 2` entries (first byte), a shared time origin and the 1176-bit step 16 payload. Count bits from zero, MSB first, excluding the length word. Require prefix `100`, bit 81 set and bits [39,48) equal to `100011000`. Read A at [82,178) and B at [178,274) as three little-endian binary32 values each. Use the same entry for P and v5. Select mask 7 from {7} or {7,0}, and mask 0 from {1,6,0}. Leave other combinations unresolved.

```text
age       = packet_ms / 1000 − v5
horizon   = min(max(age, 0), 0.2)
A_est     = P + B × horizon
error     = norm(A − A_est)
```

For a synthetic single axis with P = 100 and B = 10, ages of 0.15 s and 0.50 s give 101.5 and 102.0. The candidate cap has units of seconds. Its numerical equality to the gain `filterBetta` has no established causal link. Clamping negative ages is a defensive convention. Keep A as recorded. This approximation fails during a held target table and subsequent updates with bits `100100000`, and does not transfer reliably to the AH-64A in 101345.

## Direction

**Hypothesis.** In the 101345 helicopter branch with prefix `100`, the candidate direction starts at bit p = 147 for lengths 378 and 886 with bit 81 clear, or p = 435 for length 1174 with bit 81 set. Read two binary32 angles at p − 64 and p − 32, then a three-component direction at p. Use the same bit and byte conventions as above. This historical layout requires a separate reader.

The example treats the first 32-bit word after the FM position as `packedEuler`. All angles are radians. It applies roll, attitude and heading to a local direction. Compare the result with the recorded unit vector using the angle between them. A disagreement can falsify the candidate layout or frame convention. Retain the raw words for other versions.

```python
from math import cos, sin, pi


def direction(packed, yaw=0.0, pitch=0.0):
    h = ((packed >> 19) & 1023) * pi / 1023
    a = ((packed >> 10) & 511) * pi / 1022
    r = (packed & 1023) * pi / 1023
    if packed & (1 << 31):
        h = -h
    if packed & (1 << 30):
        a = -a
    if packed & (1 << 29):
        r = -r
    x, u, w = cos(yaw) * cos(pitch), sin(pitch), sin(yaw) * cos(pitch)
    u, w = u * cos(r) + w * sin(r), w * cos(r) - u * sin(r)
    x, u = x * cos(a) - u * sin(a), x * sin(a) + u * cos(a)
    return x * cos(h) - w * sin(h), u, -x * sin(h) - w * cos(h)


assert direction(0) == (1.0, 0.0, 0.0)
assert abs(direction(511 << 10)[1] - 1.0) < 1e-12
assert abs(direction((511 << 10) | (1 << 30))[1] + 1.0) < 1e-12
```
