---
title: Target designation
---

[Type 2 · FM](../) / First group, step 14

Read a four-bit count (0–8). Each record starts at the current bit cursor. After its version-specific tail, read the next record or continue to the [two-word gate and seeker block](../seeker/).

## Array source and HUD selection

In client 2.63.0.50, the FM and common ground-model writers both emit a four-bit count for `unit.targetingSystem.targetDesignations` and call the same per-record writer. The enclosing formats determine where the array appears. Use the table only after the relevant branch reaches this count.

In Datamine 2.63.0.47, `getWeaponTarget` in `ilsvhud_common.das` constructs the designation through the guidance lock object if one exists. Otherwise it uses the array directly. This HUD function returns success only when the resulting source is neither `INVALID` nor `HELMET`. A helmet designation remains a valid replay entry even if this function returns false. Preserve it when decoding.

## Wire order

| Order | Read | Branch |
| ---: | --- | --- |
| 1 | `v1 sourceType`, `v2 guidanceMask` | u8 × 2 |
| 2 | `v3 hasAimPos` | One bit. If set, read `v4 aimPos` as three f32 values. |
| 3 | `hasDist` | One bit. If set, read `v6 pos` (3 × f32) and `v9 relVel` (3 × i16). Otherwise read `v7 dir` and `v9 relVel` (3 × f32 each). |
| 4 | `v5 time` | f32 in seconds |
| 5 | `v8 hasDopplerSpeed`, `v10 laserIllumination`, `hasAngle` | One bit each. The third bit gates the u8 code for `v11 laserBeamMaxAngle`. The absent angle defaults to −1. |
| 6 | `d = v12 radarIllumination`, `e = hasUid`, `f = v13 isSelected` | One bit each. After f, read `v14 uid` as u8 if e is set. |
| 7 | `g = bit()` | If set, read `v15` (u32), the input to the result’s targetId. |

In the paired writer and reader and reflection table of `2.63.0.50`, row 6 uses `d` for `radarIllumination`, `e` for the `uid` presence bit and `f` for `isSelected`; `uid` defaults to `0`. The 32-bit tail word in row 7 defaults to `-1`. The writer emits a zero presence bit for `-1`, and a one presence bit followed by the raw 32-bit value for every other value. The current class member table registers no separate name for this tail word.

The `101431` target record in the current `2.63.0.50` writer and reader adds one optional integer after these fields. Read a presence bit first. Zero leaves the integer at its default `-1`. One starts a one-to-three-byte encoding: byte `b0` carries a continuation bit in its most significant bit and value bits `0:6` in its low seven bits; if the continuation bit is one, `b1` supplies value bits `7:13`; if it continues again, `b2` supplies value bits `14:15`. The canonical writer emits only the low 16 bits of a nonnegative 32-bit source value. The canonical ranges are `0..127` in 8 payload bits, `128..16383` in 16 payload bits and `16384..65535` in 24 payload bits, or `9`, `17` and `25` bits including the presence bit. The native reflection name is `triggerNo`. This trailing item belongs to the current `101431` layout. The earlier layouts for `101404` and `101421` are not rewritten from it.

## Source and trigger groups

`v1` and `v2` are community aliases for the two bytes in step 1 above. The current client's reflected names are `sourceType` and `guidanceMask`. Each target entry carries its own values in the aircraft's FM snapshot. Read both bytes at the current bit cursor and preserve unknown values and bits.

### v1 · DesignationSourceType

| Code | Native name | Meaning |
| ---: | --- | --- |
| 0 | `DUMMY` | Placeholder |
| 1 | `CROSSHAIR` | Crosshair |
| 2 | `CAMERA` | Camera or sight |
| 3 | `HELMET` | Helmet |
| 4 | `INS` | Inertial navigation |
| 5 | `SENSOR` | Sensor |
| 6 | `RADAR` | Radar |
| 7 | `RADAR_SS` | Radar subtype, mode unresolved |
| 8 | `ESM` | Electronic support |
| 9 | `SHELL_FPV` | Projectile first-person view |
| 10 | `MAX` | Enum bound |
| 255 | `INVALID` | Invalid source |

### v2 · Weapon trigger groups

| Mask bit | Trigger number | Group |
| --- | ---: | --- |
| `001` | 7 | `AGM_TRIGGER` |
| `010` | 8 | `AAM_TRIGGER` |
| `100` | 9 | `GUIDED_BOMBS_TRIGGER` |

For each trigger number n from 7 to 9, apply `guidanceMask |= 1 << (n - 7)`. A mask of `101` assigns this aircraft designation to the AGM and guided bomb groups. Preserve zero and unknown high bits. The mask alone does not establish which weapons are installed or fired.

## Crosshair and camera producers

These paths were traced in 2.63.0.54. Use `hasDist` to select the payload. The source code alone identifies neither the branch nor an active missile command.

### Two point sources in the flight model

* `CROSSHAIR` (1) stores a ray query result in v6. Outside the direct-camera mode set with override other than 1, it uses the cached aim origin and normalized aim vector. Otherwise it starts with camera translation and the third camera axis. Subsequent view checks may retain that axis or, with the camera-axis test inactive, substitute the aim vector while retaining the camera origin.
* `CAMERA` (2) can copy an existing three-component point. Another path queries a ray from the cached aim origin along normalized aim. This can share the crosshair inputs. A separate FPV context changes this producer's source to `SHELL_FPV` (9).

The ordinary ray result is `P = O + s·D`, using world origin coordinates O, direction D and the distance s after the query. The initial distance is 30000 metres for the flight model and 20000 metres on the other ordinary path. Missing scene state returns the zero point on this path. A tank shortcut reads a separate cached point. Equal directions can give different P when origins or query results differ or a producer copies a cached point. Point records carry v6 and omit v7. Missing v4 does not place the ray at the world origin.

The crosshair path negates the supplied vehicle velocity for v9, clears selection and uses target ID −1. With a track entry and a nonnegative selection index, the camera path sets selection and uses `v9 = Dₜ·ṙ + r·Ḋₜ`. Dₜ and r denote track direction and range, with dots for their rate terms. Other ordinary camera cases can also use negative vehicle velocity. Track reference and selection are handled separately. Both producers can initially clear hasAimPos before laser postprocessing adds an aim position.

### Pod field of view, mechanical travel and commands

Each `targetingPodFov` angle θ in degrees gives projection scale `1/tan(θ·π/360)` if positive, otherwise −1, also the missing default. For example 6° and 0.5° give about 19.08 and 229.18. These do not directly limit mechanical travel. On the Belgian F-16A OCU the laser designator and infrared tracker share optic2_gun, with mount yaw and pitch each spanning ±90°. One node or contact reference can still yield points sampled at different times.

The client resolves `turretIndex` and `designationTurretIndex` separately, retaining −1 for absent or unresolved indices. `designationFromBody` defaults off. `aimForOperatedShell` defaults off and can short-circuit one weapon selection and aim cache update path. It cannot establish active SACLOS guidance alone. `laserBeamInAimLock` defaults on and participates in camera illumination gating. Read actual v10 separately. Comparing commands also requires the selected designation, trigger group and guidance consumer.

See [SACLOS lookup](../seeker/) for how the carrier slot and projectile use v14, v13 and triggerNo in different priority orders.

## Laser beam angle code

`laserBeamMaxAngle` uses a 1-bit presence flag and a u8 code, with −1.0 for absence. For finite positive angles the writer uses `q = clamp(trunc(float32(x × 255)), 0, 255)`, and a nonpositive angle is omitted. A positive angle too small for one step stays present with code 0, for example `0.001 → 0`, which differs from absence. The reader decodes `float32(q × float32(1/255))`, so `0.5 → 127 → about 0.498039`. The angle unit is not established. Interpolation between two positive endpoints is `a + (b − a) × t`. Otherwise `t ≤ 0.5` takes the left endpoint and `t > 0.5` the right one, and a chosen nonpositive endpoint yields −1.

## Designation result

This construction comes from the static selected-record path in 2.63.0.50. The caller supplies a position X, velocity U and time T. The ILS script passes `hero.pos`, `hero.vel` and `app.usefulTotalTime`. Times are in seconds and T and `v5` must share one time base. Substituting the packet time requires separate confirmation. When an input is missing, keep the raw record.

```text
G = seeker.designationLagCompensationMax
dt = clamp(T − v5, −G, +G)
O = (v4 if v3 else X) + U × dt
V = v9
```

`G` is a configuration parameter read by this path. Datamine `2.63.0.47` at `config/gameplay.blkx:8565` gives `0.2` seconds. O is the output `from`. `v4` is an overridable sight origin, and the physical device that carries it is not established. `filterAlpha` and `filterBetta` do not participate here.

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

### Camera axis, aim and helmet designation

One HELMET (`sourceType=3`) producer in 2.63.0.54 selects between two inputs. These conditions apply only after entering that selector. Controller mode codes are separate from the source enum and D043 #6.

* **Camera input.** Modes 2, 5, 11–15, 24 and 31 take the third camera basis vector Z directly. Other modes also take Z if an additional predicate succeeds or if the override flag equals 1 and the mode differs from 1. D043 #1 encodes the same matrix as a quaternion. For unit (x,y,z,w), `Z = (2(xz+yw), 2(yz−xw), 2(z²+w²)−1)`.
* **Aim input.** Otherwise take A/|A| when the length exceeds binary32 4e−19, or zero below or at that threshold. One update stores both A=(X,Y,Z) and angles in radians `a=−atan2(Z,X)`, `b=atan2(Y,hypot(X,Z))`. Set a to zero when both |X| and |Z| are below binary32 1e−7. With angle output enabled, D043 #5 emits `(cos(a)cos(b), sin(b), −sin(a)cos(b))`. For the same update, away from degeneracy and the polar guard, this reproduces the normalized input to floating-point precision. The fallback (1,0,0) can also be a real direction.

Both paths copy the input to dir first. An empty constraint list preserves it. A nonempty list can replace it. Sampling times may also differ. Only hasDist=0 carries v7. The point branch omits it. Compare raw directions before applying v9 time compensation. Neither the source code alone nor angular agreement identifies the selected path.

### Camera modes and helmet input selection

The table follows the 2.63.0.54 `FlightCameraType` registration. Controller mode is independent of designation source and D043 #6. Apply these rules only after entering this HELMET selector. A mode alone does not activate helmet designation.

| Mode and native name | Initial input |
|---|---|
| -1 `UNSET` | Conditional |
| 0 `NONE` | Conditional |
| 1 `TPS` | Conditional |
| 2 `FPS` | Camera axis |
| 3 `LOOSE` | Conditional |
| 4 `TARGET_TPS` | Conditional |
| 5 `TARGET_FPS` | Camera axis |
| 6 `TARGET_TPS_REPLAY` | Conditional |
| 7 `TARGET_TPS_REPLAY_DIARY` | Conditional |
| 8 `TARGET_TPS_REPLAY_NEAR_HERO` | Conditional |
| 9 `TURRET` | Conditional |
| 10 `SPECTATOR` | Conditional |
| 11 `BOMBERVIEW` | Camera axis |
| 12 `VIRTUAL_FPS` | Camera axis |
| 13 `VIRTUAL_TARGET_FPS` | Camera axis |
| 14 `TURRET_FPS` | Camera axis |
| 15 `TURRET_VIRTUAL_FPS` | Camera axis |
| 16 `KILLER` | Conditional |
| 17 `TARGET_TPS_CUTSCENE` | Conditional |
| 18 `FOLLOW_OBJECT` | Conditional |
| 19 `AIM_WEAPON` | Conditional |
| 20 `ARTILLERY_VIEW` | Conditional |
| 21 `DRIVER_MECHANIC_VIEW` | Conditional |
| 22 `XRAY_SHOT` | Conditional |
| 23 `FIXED` | Conditional |
| 24 `COMMANDER_VIEW` | Camera axis |
| 25 `GUN` | Conditional |
| 26 `WORM_EAT` | Conditional |
| 27 `HUMAN` | Conditional |
| 28 `STRATEGY_VIEW` | Conditional |
| 29 `STATIC` | Conditional |
| 30 `PARATROOPER` | Conditional |
| 31 `DEAD_FPS` | Camera axis |
| 32 `RESPAWN` | Conditional |

**Conditional selection.** Use camera forward when the camera-axis test succeeds or when the override equals 1 outside TPS. Otherwise use normalized aim. TPS still responds to the axis test. LOOSE, TURRET, AIM_WEAPON and GUN are conditional. FPS, TURRET_FPS and TURRET_VIRTUAL_FPS take the camera directly. Free-look input and LOOSE mode do not imply each other.

The override persists. One input-update path sets it for active entry type 5 or modes 9, 14, 15, 24 and 37. The registration above lacks 37. Control restart clears it. Mode alone cannot recover the flag.

**Camera-axis test.** Logical axes 8 and 9 are AXIS_CAMX and AXIS_CAMY. Vehicle remapping includes helicopter axes 76 and 77. Turret axes 10/11 and mouse aim 17/18 are separate. Check X then Y. Return the state of the first valid slot with type byte 1, even if zero. Otherwise read both axes. For indices 0–162 with a zero curve bypass byte, use `f(u,c)=sign(u)·|u|^(1+c)`. Else use u directly. Test `|fX+fY| ≥ 2⁻²³`. Opposite inputs can cancel.

**Helmet correction.** An empty table preserves the input. Read aircraft `helmetDesignatorZoneN` triples (a,b,c) in order, in degrees. Convert each to `(tan(aπ/180), sin(bπ/180), sin(cπ/180))`. The first column is the lookup key. Interpolate the converted lower and upper components.

~~~text
(x,y,z) = inverse(M) · V
n = length(V)
(L,H) = linear_lookup_with_clamped_endpoints(z/x)
Y = clamp(y, n·L, n·H)
if Y == y: return M · (x,y,z)
r = hypot(x,z)
k = sqrt(n² − Y²) / r  if r > 4e−19 else 0
return M · (k·x,Y,k·z)
~~~

M is the supplied local-to-world basis and V the initial world direction. A single node is constant. For multiple nodes use floating-point z/x. Signed infinities select endpoints. For 0/0 the first unordered comparison takes the first node. At key 0 a node (0,−15,50) limits local Y of a unit input to approximately [−0.258819,0.766044]. No fixed installation offset is added.

**Direction branch** (`hasDist = 0`). `v7` and `v9` are three little-endian binary32 values each. V is a term that adds to the direction over time, and its physical origin is not established. If `v7` is dimensionless, the formula uses V per second.

```text
D = v7 + V × dt
los = D / ‖D‖   when ‖D‖ > float32(4e−19), otherwise zero vector
losOmega = V × los
hasRange = false
distance = distanceRate = 0
```

**Common outputs.** `v8` controls `hasDopplerSpeed`. When it is set, `dopplerSpeed = −dot(los, V)`, otherwise the value is zero. In the point branch, a closing target has negative `distanceRate` and positive `dopplerSpeed`. A clear `v8` cannot be read as a measured zero speed. Both branches write `point = O + distance × los` and `vel = U + V`. Without a range, `point` equals O and must not be used as a target position. In the direction branch, `vel` only records the native addition. `v12` is the `radarIllumination` flag. The native reflection table names the record's `uid` field, while the adjacent target ID has no independent member entry in this class. `targetUid` and `targetId` are registered on `GuidanceDesc`. Preserve both identifiers' width and default without treating script names as a verified member mapping.

See the [historical projection example](../../reconstruction/calculations/#reference-point-projection) for version 101404.
