---
title: Field calculations and worked examples
description: Apply filterAlpha and filterBetta, construct a designation result, test a reference point projection and reconstruct a candidate direction from packed angles.
---

| Lookup | Inputs | Evidence |
| --- | --- | --- |
| [Filter gains](#filter-gains) | `filterAlpha`, `filterBetta`, prior state, observation and time step | Verified configuration and engine math. The weapon call site remains open. |
| [Designation result](#designation-result) | selected target record, caller position, velocity and time | Verified static path in 2.63.0.50 |
| [Reference point projection](#reference-point-projection) | `v2`, `v5`, `v6`, packet time, A and B | Sample hypothesis for a branch of version 101404 |
| [Direction](#direction) | `packedEuler`, relative yaw and pitch | Geometric hypothesis for version 101345 |
| [Current-build quantization](#current-build-quantization) | angle code, normalized channel values | Verified 2.63.0.50 writer and reader |

## Filter gains

In Datamine revision 2.63.0.47 the AS-30L and AGM-114K laser seeker blocks specify `filterAlpha = 0.85` and `filterBetta = 0.2`. Preserve the spelling of both keys. Read the relevant weapon revision before using these values. Dagor's generic filter uses dimensionless gains. Linking these weapon settings to that function still requires a caller. This filter does not participate in the designation result construction below.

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

## Designation result

This construction comes from the static selected-record path in 2.63.0.50. The caller supplies a position X, velocity U and time T. The ILS script passes `hero.pos`, `hero.vel` and `app.usefulTotalTime`. Times are in seconds and T and `v5` must share one time base. Substituting the packet time requires separate confirmation. When an input is missing, keep the raw record.

```text
G = seeker.designationLagCompensationMax
dt = clamp(T − v5, −G, +G)
O = (v4 if v3 else X) + U × dt
V = v9
```

`G` is a configuration parameter read by this path. Datamine `2.63.0.47` at `config/gameplay.blkx:8565` gives `0.2` seconds. The value loaded in a particular match is not confirmed. O is the output `from`. `v4` is an overridable sight origin, and the physical device that carries it is not established. `filterAlpha` and `filterBetta` do not participate here.

**Point branch** (`hasDist = 1`). `v6` is three little-endian binary32 values holding a reference point. `v9` is six bytes read as three little-endian signed int16 values, one per axis. For each axis the encoder uses `q = trunc(clamp(x, −4000, 4000) × 32767 / 4000)`, with each multiply and divide rounded as binary32 and truncation toward zero. The decoder computes `x = float32(q × (4000 / 32767))`. The encoder produces `[−32767, +32767]` and never emits `−32768`, while the decoder accepts any int16, so `−32768` decodes to `−4000.1220703125`. Full scale is ±4000 input units, and the physical unit of that scale is unresolved. V is the relative-velocity term in this branch.

```text
R = (U + V) × dt − O + v6
distance = max(‖R‖, 1)
los = R / distance
losOmega = (V × los) / distance
distanceRate = dot(los, V)
hasRange = true
```

The cross product `V × los` keeps V first. The distance floor is 1, so `los` can have a length below 1 at very close range. Over the reals, R simplifies to `v6 − (v4 if v3 else X) + V × dt`.

For the worked example, take X = (0, 0, 0), U = (10, 0, 0), `v3 = 0`, `v6 = (3, 4, 0)`, V = (0, 0, 0), T − `v5` = 1 s and G = 0.2 s. Then dt = 0.2 s, O = (2, 0, 0), R = (3, 4, 0), distance = 5, `los` = (0.6, 0.8, 0) and `point` = (5, 4, 0). The quantization maps +4000 to 32767 and back to +4000, +1 to 8 and back to about 0.9765923, and −1 to −8 and back to about −0.9765923.

**Direction branch** (`hasDist = 0`). `v7` and `v9` are three little-endian binary32 values each. V is a term that adds to the direction over time, and its physical origin is not established. If `v7` is dimensionless, the formula uses V per second.

```text
D = v7 + V × dt
los = D / ‖D‖   when ‖D‖ > float32(4e−19), otherwise zero vector
losOmega = V × los
hasRange = false
distance = distanceRate = 0
```

**Common outputs.** `v8` controls `hasDopplerSpeed`. When it is set, `dopplerSpeed = −dot(los, V)`, otherwise the value is zero. In the point branch, a closing target has negative `distanceRate` and positive `dopplerSpeed`. A clear `v8` cannot be read as a measured zero speed. Both branches write `point = O + distance × los` and `vel = U + V`. Without a range, `point` equals O and must not be used as a target position. In the direction branch, `vel` only records the native addition. `v12` is the `radarIllumination` flag. The native reflection table names the record's `uid` field, while the adjacent target ID has no independent member entry in this class. `targetUid` and `targetId` are registered on `GuidanceDesc`. Preserve both identifiers' width and default without treating script names as a verified member mapping.

## Reference point projection

This calculation uses each entry's `v2` to select an input within the aircraft snapshot. A zero-valued entry can still supply a reference point. Reconstructing a projectile in flight requires its own identity and time series.

**Hypothesis.** For the Belgian F-16A branch in 101404, first parse the [FlightModel target block](../flight/). Local aliases `v2`, `v5` and `v6` mean the second byte of target step 1, the step 4 word reinterpreted as little-endian binary32 seconds, and the step 3 point on the hasDist = 1 branch, respectively. Read P from that point as three little-endian binary32 values. This is a historical 101404 layout check. The current 2.63.0.50 writer emits header version 101431 and appends a further optional target tail field, so the check is not a per-frame record of the designation result constructor.

Restrict this check to the observed `v1 = 2` entries (first byte), a shared time origin and the 1176-bit step 16 payload. Count bits from zero, MSB first, excluding the length word. Require prefix `100`, bit 81 set and bits [39,48) equal to `100011000`. Read A at [82,178) and B at [178,274) as three little-endian binary32 values each. Use the same entry for P and v5. Select mask 7 from {7} or {7,0}, and mask 0 from {1,6,0}. Leave other combinations unresolved.

```text
age       = packet_ms / 1000 − v5
horizon   = clamp(age, 0, 0.2)
A_est     = P + B × horizon
error     = norm(A − A_est)
```

For a synthetic single axis with P = 100 and B = 10, ages of 0.15 s and 0.50 s give 101.5 and 102.0. This historical check covers positive ages only. The separate designation constructor uses symmetric limits. The dimensionless gain `filterBetta` has a different role. Keep A as recorded. This approximation fails during a held target table and subsequent updates with bits `100100000`, and does not transfer reliably to the AH-64A in 101345.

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

## Current-build quantization

These rules come from the paired writer and reader code in 2.63.0.50. The wire layout of the fields is on the [FlightModel target block](../flight/) page. Quantized codes do not by themselves establish physical units or field semantics.

### Laser beam angle code

`laserBeamMaxAngle` uses a 1-bit presence flag and a u8 code, with −1.0 for absence. For finite positive angles the writer uses `q = clamp(trunc(float32(x × 255)), 0, 255)`, and a nonpositive angle is omitted. A positive angle too small for one step stays present with code 0, for example `0.001 → 0`, which differs from absence. The reader decodes `float32(q × float32(1/255))`, so `0.5 → 127 → about 0.498039`. The angle unit is not established. Interpolation between two positive endpoints is `a + (b − a) × t`. Otherwise `t ≤ 0.5` takes the left endpoint and `t > 0.5` the right one, and a chosen nonpositive endpoint yields −1.

### Normalized channel codes

When no slot is enabled, the VR hand sub-stream emits no `0xd146` payload: the writer skips the 8-bit mask, and the caller sees zero bits and omits the event, so the on-wire length is 0 bytes. With an enabled slot it starts with a nonzero u8 slot mask, and each enabled slot copies two 384-bit blocks, then writes three normalized u8 values. A finite input encodes as `trunc(float32(clamp(x, 0, 1) × 255))`, so 0.5 gives 127 and both 1 and larger values give 255. For `p = popcount(mask & 3) > 0`, the bit length is `8 + 792 × p` and the byte length is `1 + 99 × p`: masks 1 and 2 give 100 bytes each, mask 3 gives 199 bytes, and the zero mask has on-wire length 0. The reader's initial 8-bit mask read applies only after a `0xd146` event exists. Bit 0 selects the left hand and bit 1 the right. Process left before right. Each slot carries two 4×3 affine transforms followed by index finger, squeeze and thumb values.
