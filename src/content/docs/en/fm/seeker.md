---
title: Seeker state
---

[Type 2 · FM](../) / First group, steps 15–16

After the target block comes the separate optional item in step 15: one guard bit, followed by two `u16()` values when the guard is one. Step 16 then reads the seeker block. The 32-bit content in step 15 is outside the seeker length word.

For build `2.63.0.50`, the paired writer and readback path establish an optional seeker block. Its first bit is a guard derived from the slot array: one when at least one slot entry is non-empty, zero when all slots are empty. A zero guard ends the block. A one guard is followed by a 32-bit unsigned bit length for the complete slot payload. The length excludes the guard bit and the length word itself.

Each slot begins with one presence bit. An empty slot consumes only that bit. A present slot then contains a 32-bit word followed by a variable-length state body written through the carried object's virtual method. The body width and interpretation depend on that object. No slot count is written inside the payload, and there is no fixed per-slot wire size or alignment between slots. Readers that skip the block use the enclosing bit length to find the payload end.

## Candidate key and category

Count from the presence bit of an occupied slot. In this build `[1,33)` holds a little-endian key matched against the slot’s candidate table. Its identifier namespace is open. `[33,41)` holds the guidance category registration index. In checked 101404 and 101421 records, three zero bytes in the middle make the 1+4 and 4+1 splits numerically indistinguishable.

`0 optical`, `1 opticalFlow`, `2 laser`, `3 radar`, `4 sonar`, `5 sns`, `6 saclos`, `7 mclos`

## Occupied slots by category

These layouts follow the FM slot methods in build 2.63.0.50. Start at the presence bit. An occupied slot consumes 41 bits for presence, key and tag (1 + 32 + 8). The body column starts at bit 41. Totals include the 41 bits. An empty slot consumes one bit. All widths are in bits, with no alignment between fields.

| ID | Category | Read order after the tag | Occupied slot length |
| ---: | --- | --- | --- |
| 0 | optical | State, conditional word, fixed word, flag, optional byte, shared substate, optical object, final bit | Variable |
| 1 | opticalFlow | State, conditional word, fixed word, shared substate, vector block, 96 bits | At least 467 on the raw FM path |
| 2 | laser | State, conditional word, fixed word, shared substate, vector block | At least 371 on the raw FM path |
| 3 | radar | State, fixed word, shared substate, radar object, final bit | Variable |
| 4 | sonar | 1, 32, 32, 96, 32, 96, 128, 32, 32 | 522 |
| 5 | sns | 8, 32, 96, 96, 8 | 281 |
| 6 | saclos | Designation uid (v14), u8 | 49 |
| 7 | mclos | Compression bit, then 96 bits or three i16 values | 138 or 90 |

## How SACLOS retrieves a designation

In 2.63.0.54, category 6 has separate carrier slot and projectile runtime states. Each reads and writes one u8 after the category tag. It stores the **designation uid (v14)**. Keep it distinct from the entity ID, trigger number and lock result. The initial zero can match uid zero. Runtime creation copies this byte. Verify older slot boundaries independently.

### Two lookups

The runtime update requires a valid carrier interface and a channel comparison value below `channelsMax` (default 1000000). With `aimFromBody` enabled (default off), it constructs a sight line from the carrier transform and bypasses record lookup. Otherwise intersect each group with the configured mask. Try the next group only if the current one has no eligible record.

| Condition | Slot preparation | Projectile update |
|---|---|---|
| Default | All | All |
| First-only option, branch value zero | All | Tracking → camera |
| First-only option, branch value nonzero | Tracking → all | Camera → tracking |

All means 0x64, camera means 0x04 (CAMERA), and tracking means 0x60 (SENSOR and RADAR). The branch value comes from the update context. Its mapping to launch order remains unresolved. `opticAimForFirstMissileOnly` defaults off. The option name alone cannot determine priority.

1. `designationSourceTypeMask` defaults to 0x64. If `designationSourceType` supplies valid names, OR their `1 << sourceType` values to replace the numeric mask. Intersect with the group. For example crosshair and camera produce 0x06, leaving only CAMERA within 0x64.
2. Reject unequal trigger numbers only when both are nonnegative. Negative values are wildcards. This path does not inspect v2 guidanceMask. Keep the source mask, trigger number and carrier allocation mask separate.
3. Within a group the slot takes the first selected record (v13) or the first eligible one. Success stores v14 and writes state 0x50. No match writes 0x30 without refreshing the uid. Body input can set 0x50 directly.
4. Within each group runtime first tries the stored uid, then v13, then any eligible record. Preserve array order at each priority. An ordinary match in an earlier group can beat a uid match in a later group.

### Command sources and tracking conditions

* **View and buttons.** Upstream CAMERA input can come from a view or an existing point. Weapon heading and pitch use axes 28 and 29, or 88 and 89 for helicopters. The controls support relative button input. The category 6 uid cannot identify a physical key. Category 7 (MCLOS) has a separate state and update path. A key press alone does not establish a category change.
* **Tracking.** Apply the [designation calculation](../designation/) after selection. Direction uses `safeNormalize(v7 + v9·dt)`. Both branches use origin `(v3 ? v4 : X) + U·dt`, with position X and velocity U supplied by the input state and `dt = clamp(T−v5,−G,G)`. The point path uses v6. The observed lead branch requires range and `leading` enabled, subject to other mode and state checks. v13 alone cannot establish automatic tracking.
* **Beam riding.** `beamRider` defaults off. Enabling it skips a beacon and interference check. A negative beaconBand also skips that block. Both continue to common visibility, angle and distance checks. This branch does not select another designation. Laser illumination v10 is separate from beam riding.

The game checks displacement R from the designation origin to the projectile and the current, possibly corrected sight line L. Let s=dot(R,L), b=dot(R,R) and c=cos(controlConeFov·π/360). Continuing requires a passing cached visibility check, `s·abs(s) > b·c·abs(c)` and `b < controlRangeMax²`. Defaults are 10° and 15000 metres respectively. The range residual is `abs(distance−s)` with range or −1 without it. These are runtime calculations. Do not consume extra slot bits for them.

The [offline lookup example](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/saclos_lookup.py) returns the original array index. Supply resolved trigger numbers and source mask.

## State and conditional word

Categories 0–3 read a signed state byte at `[41,49)`. Both words are 32 bits wide. Only categories 0–2 with state exactly `0x21` read the conditional word before the fixed word. State `0x31` and the radar branch go directly to the fixed word. Preserve the low bits when testing the state.

### Using the timestamp in 0x21

In client 2.63.0.50, optical, optical-flow and laser slots store a float32 timestamp in seconds on entry to this state. Compute elapsed time with `GuidancePosition.time` on the same clock. This example uses the setting in Datamine 2.63.0.47 `gameplay.blkx`.

```js
const elapsed = Math.fround(Math.fround(time) - Math.fround(savedTime))
const timedOut = elapsed > Math.fround(0.5) // postArretTimeOut
```

For a saved time of 12 seconds, 12.5 seconds still fails the timeout test and 12.625 seconds passes it. Other state conditions also apply. Decode the conditional word using the state byte alone. The threshold occupies no replay bits.

### Separate optical acquisition check

An optical branch also tests `t > float32(base + extra)`. The internal acquisition baseline has no established mapping to the conditional word above. In `gameparams.blkx`, the `difficulty_settings.opticalAgmArcadeControl.on` preset sets `agmOpticalGuidanceExtraAcquisitionTime` to 10 seconds and disables `agmOpticalSeekerTrackSurfaceAsTarget`. Missing keys on this load path fall back to zero seconds and enabled, respectively. Apply preset values only when the active preset is known.

## Shared substate

Read one bit. Zero ends the substate after one bit. Otherwise read a second bit. Zero here ends it after two bits. For one, read three 96-bit blocks, then a bit gating an optional u8. The total including flags is 291 or 299 bits. The three blocks account for 288 bits. Their physical meaning needs separate evidence.

## OpticalGuidanceLock

After the fixed word read one bit, then a presence bit gating a u8 (default `0xFF`). Next come the shared substate, a nested optical object and a final bit. Radar has a separate nested object. If an object layout is unknown, use the enclosing bit length to skip to the end of the entire seeker block. Individual slots have no length field.

## Vector block and compression bit

For optical flow and laser, read a bit. Zero introduces 64, 96, 96 and 32 bits in order. One introduces eight 16-bit values followed by another 16-bit value. Optical flow adds a final 96 bits. MCLOS has its own bit selecting 96 bits for zero or three i16 values for one. The FM slot writer in this build passes zero to select raw widths.

For example, a laser slot with state `0x21`, the first substate bit clear and raw vector widths consumes `41 + 8 + 32 + 32 + 1 + 1 + 64 + 96 + 96 + 32 = 403` bits. Check the remaining payload length before each read.

## Nested radar object

Read a mode bit. Zero selects 64, 96 and 96 bits in order, with subsequent scalars 32 bits wide. One selects eight i16 values, with subsequent scalars 16 bits wide. Read one scalar, two booleans, two scalars, one boolean and two scalars. Next read one ZigZag variable integer and two unsigned variable integers. When the last integer is `0xFFFFFFFF`, the object ends. Otherwise read one more scalar. Read the final outer bit after the object.

## MCLOS component quantization

The compressed path encodes each axis as `trunc(float32(clamp(x, −1, 1) × 32767))`. For example, 0.5 encodes as 16383.

## Linking a seeker slot to designations and sensors

These slot updates apply to client 2.63.0.54. Resolve record selection, vector provenance and the serialized identifier separately.

Optical, optical flow, laser and radar scan in array order. Pass one requires v13 and a nonzero `M1 & (1 << v1)`. Only on failure, rescan all records using M2 without requiring v13. Both passes skip unequal nonnegative trigger numbers when both are specified. Take the first eligible record in each pass. There is no ranking by v2. Failure returns source 255 and target 0xffffffff. Ignore any residual UID on failure.

| Category | M1 and M2 | Optional shared byte |
| --- | --- | --- |
| Optical | Both use the base source mask plus extra sources when enabled | Supplies v14. Direct point copy requires the base mask and range |
| Optical flow and laser | Both use the respective configured mask | Supplies literal zero. Do not join it to v14 |
| Radar | M1 is the configured mask. M2 also applies the mode filter | Supplies v14. Direct point copy requires a valid source and range |
| MCLOS | Inline passes use 0x64 for CAMERA, SENSOR and RADAR | Stores LOS on success. Its vector block has no shared UID byte |

Radar mode values 1, 2 and all others apply 0xff1f, 0xfeff and 0xff9f respectively on the second pass only. Optical and radar also attempt an object lookup for a non-sentinel v15. Check resolution separately.

The first shared bit enables the block. The second marks vector availability. With both set, read A, B and C followed by a configuration-controlled presence bit and its optional u8. The update checks the tracking branch first (state 0x40 and the corresponding switch enabled). When that branch is inactive and designation copy is allowed, `A = origin + distance × los`, `B = U + v9` and `C = (0,0,0)`, with carrier velocity U. Tracking computes A and B separately and can still carry the designation UID. Equal UIDs do not guarantee equal points. See [designation calculations](../designation/).

Scope the join to one replay, carrier lifetime and FM sample. For optical and radar with a valid designation, match a present shared byte to every explicit v14. Match each valid v15 in full against the u32 [sensor contacts](../sensors/). Read the slot from the low nibble of the status byte. A contact index only gives array order in this sample. A persistent track number remains unresolved. Preserve duplicate matches and stop at missing fields. Older layouts can omit flags. Establish the format independently before decoding. Length or match rate alone cannot select a layout.

## Vectors during TRACKING takeover

The radar shared update uses these branches in state 0x40 with the tracking switch enabled. P and V are the supplied position and velocity. L and W are the slot direction and angular-rate vectors. r and q are range and range rate. Preserve cross-product order. C is cleared.

- With range, `D = r L`, `A = P + D` and `B = V + D × W + q L`.
- Without range, take height h from the supplied reference point. Use `k = (h - P.y) / L.y` when `abs(L.y) > 4e-19`, otherwise zero. Set `A = (P.x + k L.x, h, P.z + k L.z)`, then `B = V + (A - P) × W - L dot(V,L)`. The near-horizontal branch still writes h.

See [sensor track records](../sensors/) for the origin and wraparound of radar v14. Carrying a UID and using tracking vectors are independent conditions.

## Radar datalink lookup after launch

Client 2.63.0.54 copies the shared radar slot serial into projectile state. These rules cover the corresponding inertial update path. Configuration comes from inertialGuidance or the parent when that block is absent.

1. datalink defaults off. When enabled, keepDatalinkChannelsForLast chooses between two supplied counts. False (default) selects the first. Scan only if the chosen count is below datalinkChannelsMax (default 32).
2. Check source mask, triggerNo compatibility and hasDist in array order. With reconnectDatalink false (default), require v14 to equal the saved serial. With it enabled, require v12 radarIllumination instead. Take the first eligible record. Neither path requires v13 or automatically rebinds by v15.
3. A hit with hasAimPos can supply v4. A miss establishes only that this lookup found no eligible designation. It does not establish projectile destruction, loss of inertial navigation or autonomous acquisition.

For example, serials 37 and 42 refer to the same object with 42 selected. A default lookup holding 37 can still use unselected 37. If only 42 remains, that lookup misses. See [record marking and capacity](../sensors/).

## Track serial in projectile synchronization

Convert ECS index i and generation g into the projectile handle `(i << 10) | g` after checking their 22-bit and 10-bit ranges. Join on the whole handle within the creation and destruction interval. The handle identifies the projectile. The u8 below identifies a carrier track.

These offsets apply to one verified radar layout in 101404. Count from bit zero of each block, excluding the end. Read bits in stream order and each vector as three little-endian f32 values. Check the envelope, length and prefix first.

| Container | Prefix and state | A, B, C | Track serial |
| --- | --- | --- | --- |
| Third length-delimited block in rocket+arh_shell creation, 817 bits | First 13 bits equal `1000000011001` | [13,301) | [301,309) |
| Nested F0DB dynamic rocket record, 607 bits | u8 category 3, state 00 or 11 at [8,10), bit 10 set | [11,299) | [299,307) |

After the variable weapon number, two entity references, flag byte and 99 bytes, read three successive u16 bit lengths each followed by its content rounded up to whole bytes. The F0DB branch requires both positionOnly and flagA clear. After the dynamic u32 and flag bit, read the u16 bit length and that many bits. Preserve the remaining bits. Parse other layouts separately.

The 2.63.0.54 radar projectile writer uses conditional fields. It writes two state bits after the category and an extra 32 bits only for internal state 2. Inertial and shared state flags govern the vectors and optional serial. Do not reuse the historical fixed offsets here.

### Binding, update availability and autonomous tracking

- The saved serial can survive loss of the carrier designation. Look up v14 within the carrier lifetime, preserving duplicates and treating missing samples as unknown.
- In the current update path a successful datalink lookup sets mask bit 8 and failure writes zero on that branch. This result is stored separately from the two-bit state. A per-update receipt indicator remains unlocated in these payloads.
- The current initial state is `3 × (1 - lockAfterLaunch)`. A successful tracking path sets state 3 and can clear C. Other paths can also set 3. In historical records, a transition from 00 to 11 with C clearing is a candidate for autonomous tracking. Internal state 4 also exists, so two bits cannot recover every internal state.
- Bound changes by `(last old sample, first new sample]`. Time carrier designation loss, projectile mode changes and destruction separately.

## Datalink lookup and inertial drift C

On the 2.63.0.54 radar path, enabled datalink writes a separate result byte equal to `8 × int(lookup succeeded)`, using mask 0x08. Disabled datalink skips this write. The byte belongs to the returned update object. The examined radar writer does not directly serialize it. A hit indicates eligible input, without proving network receipt. Do not append a flag to the 607-bit layout.

### One update of A, B and C

A is the estimated point, B its velocity and C the accumulated position drift. P is projectile position, T current time and dt the step in seconds. The non-tracking cases assume valid inertial state and no other overriding input.

| Condition | Update |
| --- | --- |
| Ranged designation hit | Set `B = U + v9` and `A0 = v6 + B × clamp(T - v5, -G, G) + O`. U is reference velocity, O an internal position offset and G the designation lag limit |
| No eligible designation | Retain A as A0 and keep B |
| Both paths | `A_next = A0 + B × dt`. Update C below. The downstream point is `A_next + C_next` |
| Onboard tracking input takes over | Recompute A and B on the tracking path and clear C |

**Drift calculation.** Before overwriting A, use the previous state to compute `L = normalize(A + C - P)`. Use the forward axis from attitude for lengths at or below 1e-9. Keep C when gnss is enabled. Otherwise evaluate each axis.

```text
u = 0.3 × (T + 60 × L[i])
j = floor(u)
t = u - j
w = t² × (3 - 2t)
a = t × gradient(j)
b = (t - 1) × gradient(j + 1)
C_next[i] = C[i] + 20.293798446655273 × dt × driftSpeed × (a + w × (b - a))
```

The one-dimensional gradient table has period 256. Start with s = 0x42c5ffb1. Each draw updates `s = (1103515245 × s + 12345) mod 2³²` and returns `r = s >> 16`. Draw six times per entry in order for 256 entries, using only the first draw of each group for `g[i] = ((r mod 512) - 256) / 256`. Start with the identity permutation p. For i from 255 down to 1, draw once and swap p[i] with p[r mod 256]. Use `gradient(j) = g[p[j mod 256]]`. inertialNavigationDriftSpeed defaults to 0.5 and the AIM-54C+ configuration uses 2. When gnss is omitted its default tests whether the absolute drift speed is below approximately 4e-19. Exact reconstruction needs timing, position and intermediate state at every update.

**Replay interpretation.** Both correction and inertial extrapolation can accumulate C. A change in B rules out uninterrupted constant-B propagation. Equal B cannot exclude a refresh with the same velocity. Treat 00→11 with C clearing, 11→00 with renewed drift and a subsequent 00→11 as candidate acquisition, tracking exit and reacquisition. These fields alone cannot confirm the same target was reacquired.

## Projectile clock and velocity refresh

The 2.63.0.54 radar update uses the difference between successive physics clocks. Let f round to float32. The default step is h = f(1/48) seconds. An object can override h, including a branch using f(1/24). The sync time code still uses d = f(1/48) seconds.

```text
tick = trunc(f64(T) / f64(d)) + 1
Tnext = f(T + h)
dt = f(Tnext - T)
A_next[i] = f(A[i] + f(B[i] * dt))
```

The last line applies only to substeps that retain B without resetting A. Advance T at every step. A difference between quantized time codes can disagree with the number of steps. For the 101404 creation layout above, the little-endian f32 at byte offset 62 within the 99-byte fixed block is a candidate initial clock in seconds. Generate codes from that origin and compare only uniquely mapped endpoints. Preserve ambiguity if the step is unknown, the clock resets or codes repeat.

In the 607-bit layout above, when bit 307 is set, skip eight i16 values and one 16-bit scalar. Bits 452 and 453 are booleans. The second selects a calculation path once tracking input is present. A separate switch for directly replacing A and B is fixed to zero at this radar call site. Neither flag reports a datalink hit.

B can change between two 00 snapshots even while valid aircraft frames carry empty designation tables. This rules out constant-B propagation across the entire interval. A designation refresh and brief tracking between snapshots may yield identical endpoints. Leave the last reception and link loss times unresolved.

## Bounding drift between tracking samples

For adjacent gradients g and h in the table above, the degree-four Bernstein coefficients of the noise polynomial on [0,1] are `[0, g/4, (g-h)/2, -h/4, 0]`. Subdivide each of the 256 pairs, including wraparound, at the midpoint recursively six times. The largest absolute control coefficient is 0.45914697647094727. The convex hull property gives a per-axis bound of 0.46 with rounding margin.

Start with R = 0 at the left endpoint. For each recovered physics step, f rounds to float32 and up advances to the next larger float32.

```text
scale = abs(f(f(f(20.293798446655273) * dt) * driftSpeed))
R = up(f(R + f(scale * f(0.46))))
```

If `max(abs(C)) > R` at the right endpoint, even the entire interval cannot regenerate that much drift from zero. This excludes a tracking takeover that cleared C. The converse does not hold. If both states are 00 and B changes, a designation refresh remains the explanation in a model limited to retention, designation refresh and tracking with reset. This cannot identify packet reception time or target identity.

Require the applicable clock, gradient table and drift speed, continuous updates of the same entity and no external state replacement. Use speed 2 only for matching configurations. Tracking clears C, exit permits renewed accumulation, and another clear on entry to 11 suggests reacquisition. Interpolating missing positions is a diagnostic only. The exclusion test needs no interpolation.

## Source of B during datalink refresh

On the examined 2.63.0.54 radar path, the launching vehicle supplies two references. One provides reference velocity U through a motion interface. The other points to the vehicle's published designation table descriptor. The projectile copies the references and reads the table pointer and count for lookup. This entry point does not select a separate onboard datalink table. The projectile can retain A, B and C across updates.

When onboard tracking has not taken over and a ranged designation matches, compute each component as follows. Here f rounds to float32 and q is a signed i16 from the compressed replay branch.

```text
U[i] = f(referenceVelocity64[i])
B[i] = f(U[i] + v9[i])
v9_replay[i] = f(q[i] * f(4000 / 32767))
v9_implied[i] = f(B[i] - U[i])
```

The native update uses the in-memory v9. Replay decoding loses precision through quantization, and reverse subtraction also incurs rounding. Use U from the same update for the inverse check. A miss without tracking takeover retains B. Tracking takeover instead uses the tracking solution and clears C.

Select the first entry passing the source mask, trigger, range and identifier or illumination checks. Read its v1 to identify the source. CAMERA and RADAR can share v14, v15 and compressed v9 while differing in v5. Compare B with entity velocity by explicit reference and lifetime, preserving sampling offsets. Without the matched record, similar velocities cannot identify the producer.

## Radar seeker datalink source mask

On the 2.63.0.54 radar seeker path, `guidance.radarSeeker` determines which designation sources qualify for datalink lookup. The separate `inertialGuidance.datalink` flag enables lookup. The configured u16 source mask is independent of the v2 weapon trigger group mask.

1. Read `visibilityType` as the fallback for `targetSignatureType`. If both are absent, use radar. The initial masks for radar, radarIntercept and other recognized types are respectively `0x0040` (RADAR), `0x0100` (ESM) and `0x0020` (SENSOR).
2. An integer `designationSourceTypeMask` overrides that initial value.
3. Read each `designationSourceType` entry. If any name is valid, replace the integer mask with the bitwise OR of the valid source bits. A missing key or only unknown names preserves the previous value. An explicit empty string activates the list without contributing a bit, so an empty string alone yields zero. Keep the low 16 bits.

```text
sourceAllowed = (sourceMask & (1 << v1)) != 0
```

The AIM-54C+ in Datamine 2.63.0.47 enables datalink and leaves these defaults intact. Only RADAR (v1 = 6) passes the source test. CAMERA (2) and RADAR_SS (7) fail. Even a selected CAMERA entry appearing first with the same identifier cannot substitute for RADAR. Without a qualifying RADAR entry, lookup misses.

Take the first array entry passing the source, trigger, range and identifier or illumination checks. With all other checks satisfied, a hypothetical mask of `0x0044` takes whichever of CAMERA and RADAR occurs first. There is no fixed source priority or sorting by v5 or v13. When a snapshot is missing, eligibility alone cannot establish a refresh.

## Radar slot transitions without a designation

In the 2.63.0.54 carrier radar seeker slot update, `radarSeeker.mandatoryDesignationSources` defaults to true. It checks the returned source byte after both selection passes. Disabling it retains the source filters and does not make a rejected entry eligible.

Let M1 be the configured source mask. Pass one requires v13. Pass two drops that requirement and narrows the mask by target signature. Both passes check trigger compatibility.

| Target signature | Second pass M2 |
| --- | --- |
| radar | `M1 & 0xFF1F` |
| radarIntercept | `M1 & 0xFEFF` |
| Other | `M1 & 0xFF9F` |

| Condition | Action at this check |
| --- | --- |
| Enabled, source 255 | Set both internal and output lock states to STANDBY (0) and return early |
| Enabled, valid source, permanentlyActivated true and previous state 0 | Initialize to `0x30 + 0x20 × int(lockAfterLaunch)` and continue |
| Otherwise | Skip this reset and initialization, then continue the state machine |

Both `permanentlyActivated` and `lockAfterLaunch` are guidance-level flags defaulting to false. The initial states are LOCKING (0x30) and LOCK_AFTER_LAUNCH (0x50), respectively. Continuing does not guarantee a lock.

For AIM-54C+ in Datamine 2.63.0.47, M1 = 0x0040 and M2 = 0. Mandatory designation and lock after launch are enabled, permanent activation is disabled. The carrier slot requires a selected RADAR entry. After launch, the separate projectile datalink lookup uses the saved identifier or illumination condition, checks source, range and trigger compatibility, and does not require v13. Changing the selection alone cannot establish link loss for an earlier launch.

## Datalink counters and release

On 2.63.0.54 the lookup result and inertial refresh use the same gate. E and L are descriptive names for internal projectile counters. E counts existing entries at creation. L accumulates later creations that count this projectile. Read configuration from inertialGuidance, falling back to the parent when the block is absent.

```text
N = datalinkChannelsMax           # default 32
k = L if keepDatalinkChannelsForLast else E
canScan = datalink and (k < N)
```

The signed comparison rejects equality. Passing still requires an eligible designation. Failure skips datalink refresh without forcing a reset of inertial history or triggering autonomous acquisition.

The traced creation branch clears L on the new projectile. It scans a vehicle list, ignoring unresolved handles and entries without a guidance runtime. Each qualifying entry increments E on the new projectile and L on that older projectile. The loop neither deduplicates target identifiers nor checks whether the older projectile's lookup succeeded.

Only if every projectile joins in sequence without removals, zero-based launch index i among m projectiles gives `E[i] = i` and `L[i] = m - 1 - i`. The default false keeps the earliest N eligible. True keeps the latest N eligible, displacing an older projectile when its L reaches N. With N = 2 and three sequential admissions, the default admits shots 1 and 2, while true admits shots 2 and 3.

**List and release.** The examined removal path deletes a handle, affecting future creation scans without renumbering survivors. The list has separate capacity eviction and age cleanup rules. Destruction, lock loss or autonomous tracking alone cannot establish renewed eligibility.

**Replay limits.** The traced admission path requires capability flag 0x20. The examined radar configuration flag getter does not produce it. Do not substitute all airborne radar missiles into the sequential admission formula. AIM-54C+ uses the default limit and ordering. Creation, destruction and track IDs alone cannot recover actual E and L or establish displacement.

## Admission to the vehicle remote guidance list

The 2.63.0.54 projectile creation path tests `flags & 0x20` on the guidance configuration result. This runtime capability flag is separate from WRPL lock states and designation source masks.

| Configuration | Admission bit | Counter use during updates |
| --- | --- | --- |
| SACLOS | Set | Requires `L < channelsMax` and uses E for first-missile selection |
| MCLOS | Set | No direct E or L read found in the examined update function |
| radar | Clear | Datalink checks E or L as described above |
| optical, opticalFlow, laser, sonar, sns | Clear | Excluded from this admission path |

SACLOS returns `0x20 + 8 × int(beamRider) + 1024 × int(distanceProximityFuse)`. Both options default to false. MCLOS returns 0x60. Both require a vehicle list object and positive capacity. The list stores generation-qualified entity handles. The confirmed append path removes stale handles first. In-place and reallocating appends share these rules.

1. Capacity `remotelyGuidedWeaponsMax` defaults to 2147483647. At exactly full capacity, clear the oldest entry's membership flag and remove it.
2. After the capacity check, even if an entry was evicted, when `maxMissileSalvoTimeInterval > 0`, clear and remove entries satisfying `oldTime + interval < newTime`. Equality retains the entry. The interval is in seconds and defaults to −1.
3. Append the new handle and mark it as admitted. For a projectile requiring membership, a cleared flag bypasses the normal guidance update path.

**Counting and admission have different gates.** A new projectile with a guidance configuration scans existing entries when it takes the creation counting branch. That scan does not require 0x20 on the new projectile. A radar projectile taking this branch with remote-controlled entries present can count them and increment their L without joining through this path. Airborne radar missile count does not give list length.

SACLOS `channelsMax` defaults to 1000000, separate from vehicle capacity and the radar datalink limit. In the normal designation path with `opticAimForFirstMissileOnly` enabled, E = 0 tries the tracking group before the camera group. Nonzero E reverses that order. The option defaults to false. E = 0 means no older entries counted at creation, independent of the overall launch number.
