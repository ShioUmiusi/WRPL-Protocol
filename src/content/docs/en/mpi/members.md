---
title: MPI members and defaults
---

Client 2.63.0.50 with Datamine 2.63.0.47. Read fields using the [message catalog](../catalog/). Constructor defaults describe a fresh object. Do not reset existing state when a message is absent. Member names come from native registration. Message titles are descriptive.

## Associated messages

### D002 · Infantry member position

#1 selects a member and #2 holds three f32 position components. During cleanup, if finite squared distance from the object reference exceeds 10000, rebuild position as reference plus member offset. This correction is separate from reception.

### D008 · Infantry member state transition

#1 selects a member and #2 supplies a signed 32-bit input. Both state slots receive the result. A later cleanup path selects states of at least 12. Input 1 yields 7 from state 7 and 1 from state 2. Enum labels unresolved.

### D009 · Infantry object phase and cleanup gate

#1 replaces an object-level phase code. A later cleanup path clears a 20-byte state block including that code when the signed phase is at least 12. This gate is independent of per-member filtering in D008.

### D00A · Infantry member reference position

#1 selects a member. #2 is a three-component f32 vector distinct from D002. One producer adds the member offset to the input vector for signed states below 12. Copy it directly on receipt without adding the offset twice. Exact use unresolved.

### F097 · Capture-state reset

The handler clears conqTeam and mpTimeX100, both initialized to zero, and copies state snapshots. These are receiver effects. Do not consume two extra integers.

### F0A1 · Weapon reload schedule update

#1 is an i8 trigger group. #2 is a 32-bit reload time value used for scheduling and cancellation. For a valid index, store the time and increment the counter before continuing only if it exceeds a second time in the same group in signed comparison. F09F can reset this time to −1.

### F0A5 · Artillery target coordinates

#1 contains three f32 coordinates. A missing related object or zero superArtilleryCount ends this path early. F0A6 can contain perturbed coordinates. A gated branch sets nextUseArtilleryTime to f32(clock + interval), adding in double precision. A related superArtilleryCount is decremented only if nonzero. Neither clock nor count is #1.

### F0E0 · Select crew healing part and update healing time

No additional payload. After object checks and a matching record, healingCrewPart receives the selected 16-bit part ID, initially 0xFFFF. timeToHealingCrew starts at −1. Base b comes from an indexed table or a fallback. Coefficients u and v share a part row and m comes from the healing object. The formula applies only for b above f32(4e−19). Time unit unresolved.

### F108 · IR projector switch

#1 requests irProjectorEnabled in one bit, initially false. Unit and availability checks apply. Unchanged values skip notification. One sender inverts the old value, while the receiver assigns the transmitted value.

### F12A · Sight distance setting

#1 is f32 sightDistance, initially 0. The receiver checks unit state and rejects NaN and unchanged values. See the producer threshold below. Physical units are unresolved.

### F139 · Ship primary and secondary trigger coupling

#1 assigns arePriSecTriggersCombined, initially false. Notify and store only on change. This flag describes coupling and does not establish firing.

### F14D · Periscope enable request

After object checks, isPeriscopeEnabled = bool(#1) AND periscopeCanBeEnabled. Both start false. shipPeriscopeCanBeEnabledUpdate supplies the permission to the HUD and does not establish activation.

### F15B · Ship electronic warfare state update

The gated branch sets isElectronicWarfareActive = true and isCapturedByAsm = false. Both start false. These effects consume no extra payload bits and do not prove successful interference.

### F15D · Fuse mode index

Sign-extend #1 as i8 and accept 0 through 3. fuseModeIndex starts at 0. Skip unchanged values and cases lacking the required objects. The ship HUD uses shipFuseModeUpdate to update shipState.fuseMode. Individual mode names remain open.

### F168 · Deactivate smoke screen

No additional payload. smokeScreenActived starts false. A gated F130 path sets it. F168 clears it without notifying again if already false. F030 can also clear it on respawn.

### F16C · Alternative tank control mode

#1 assigns isEnableAlternativeTankControl. Its constructor initializes it to true. An equal value skips the write. The initializer does not identify the user preference.

### F173 · Depth charge explosion depth setting

#1 is f32 dcExplosionDepth, initialized to −1. The receiver rejects NaN and stores changed values directly. One adjustment path steps by 5 and wraps between the bounds. Depth units remain open.

### F177 · FPV shell camera control

fpvShellCameraControlEnabled starts false. It takes #1 when the capability check passes and false otherwise. planeShellFPVModeEnabledUpdate uses a separate view-mode comparison. Permission alone does not establish that the view is displayed.

### F17A · Weapon object cache update

#1 indexes the weapon table. Check bounds, object presence and type. #2 is the cache key and #3 the result. Reuse only for a matching key other than 255 and a nonzero result. Otherwise recompute. The single 16-bit store copies two bytes. Result labels remain open.

### F17D · Apply or remove a weapon slot selection record

#1 is a key and #2 selects apply or remove. On apply, the upper nibble of #3 is a match value and the lower nibble selects the slot. Convert #4 from u16 to float without scaling. One branch adds the current time base. Removal uses only #1. Still consume #3 and #4 according to the mask.

## Field evidence only

### D00B · Infantry member float

#1 selects a member. #2 is stored directly as f32 with unresolved units. It shares the width of D008 but differs in type.

### F015 · Conditional explosion and damage effects

Interpret #1 as i32. #2 combines a 16-bit selector and 32 data bits. Only zero in #1 can request fullExploded. The nonnegative path can also request deathEffectDamaged if (flags & 0x18008) == 0x18008. Both start false and have additional state gates.

### F0CC · View direction vectors and bounded scalar

One branch adds #2 to a reference vector and subtracts unit position, normalizes #3 as a direction, sign-extends #4 as i16 and clamps finite #5 to [0.01,100]. The scalar shares a destination with F07F but the bounds differ. A later view-direction update writes the shared scalar s as u16 using `q = trunc(f32(clamp(s,0.01,100) * f32(655.35)))`. This does not establish the wire width of #5 or any field-of-view unit.

### F0E7 · Three blocks and a damage effect

Consume three 96-bit blocks in order. This path uses #1 as three f32 values, copies #2 into an event and does not inspect #3. Requesting deathEffectDamaged requires (flags & 0x18020) == 0x18020 and further state checks. Still consume all of #3.

### F16A · Reference point and auxiliary state for direction calculation

#1 is f32 with an initial value of 10 and is output separately. #2 occupies one wire bit expanded into a byte. #3 is a three-f32 reference point on one path. The internal point-selection gate is separate from #2. See the formula below.

## Calculation rules

### F0A1

One scheduling path with duration inputs a and b and conversion step step. Assumes finite inputs, nonzero step and a representable quotient. Cancellation reuses an existing time.

```text
ticks = trunc(f64(min(f32(a), f32(b))) / f64(f32(step)))
field2 = (base + ticks) & 0xffffffff
```

### D008

s is the previous state and x the input. Compare both as i32.

```text
if s not in (7, 8): result = x
elif 4 <= x <= 6: result = 8
elif x >= 12: result = x
else: result = 7
```

### F0E0

Use single precision in order. Update the base time before applying the multiplier.

```text
baseTime = f32(f32(b * u) / v)
timeToHealingCrew = f32(m * baseTime)
```

### F12A

Necessary conditions on one sender path. a is the new distance and b the previous distance. Arithmetic uses f32. Further gates may apply.

```text
delta = abs(a - b)
changed = delta > 1e-5 AND delta > max(abs(a), abs(b)) * 2^-23
```

### F173

d is current depth and lo, hi are runtime bounds. Apply this step only on the adjustment path. With bounds 5 and 30, increasing 30 wraps to 5 and decreasing 5 wraps to 30.

```text
up   = lo if d >= hi else clamp(d + 5, lo, hi)
down = hi if d <= lo else clamp(d - 5, lo, hi)
```

### F17D

Interpret the selector only on apply. A set high bit in the key bypasses the first ID filter. Other checks remain. For example 0xA3 splits into 10 and 3.

```text
match = field3 >> 4
slot = field3 & 15
```

### F16A

O is a local reference point transformed into world coordinates. usePoint is a separate internal gate. The direction branch reuses the direction written by F07F.

```text
v = field3 - O if usePoint else storedDirection
L = sqrt(dot(v, v))
direction = v / L if L > float32(4e-19) else (0, 0, 0)
```
