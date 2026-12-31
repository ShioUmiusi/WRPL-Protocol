---
title: MPI members and defaults
---

Unmarked entries use client 2.63.0.50. Entries marked 2.63.0.54 add evidence from that build. Script reference: Datamine 2.63.0.47. Read fields using the [message catalog](../catalog/). Constructor defaults describe a fresh object. Do not reset existing state when a message is absent. Member names come from native registration. Message titles are descriptive.

## Associated messages

### B040 · Air hit statistics submission

2.63.0.54 · Sender operation air_hit_stat. The generic writer is a stub. The producer writes two 32-bit words per node to a buffer before submission. The formula describes one record only. Count, framing and component meanings remain open.

### B042 · Air position statistics submission

2.63.0.54 · Sender operation air_pos_stat. Submission depends on a successful preparation step. A nearby timer value of 30.0 is not a confirmed payload field. Internal layout unresolved.

### B072 · Relayed preset voice message

209 field bits. #1 is a sender index from the incoming envelope widened to 32 bits. #2 through #8 correspond to B088 fields #1 through #7, with the ID processed before relay. The consumer checks mute state and uses voice prompt resources.

### B088 · Preset voice message request

177 field bits. #1 is a flag, #2 a category from 1 to 4, #3 a flagged command ID, #4 a selector from 0 to 3, and #5 a 16-bit object handle with 0xFFFF for null. #6 and #7 are 32 bits each. The receiver separates bit 16 of #3 and checks the ID range. See B072.

### B0A2 · Request respawn base resynchronization

No additional payload. The sender logs a request for respawn base resynchronization and sets a local request flag. The receiving path remains unresolved. This does not prove completion.

### D002 · Infantry member position

#1 selects a member and #2 holds three f32 position components. During cleanup, if finite squared distance from the object reference exceeds 10000, rebuild position as reference plus member offset. This correction is separate from reception.

### D007 · Infantry member slot cleanup

2.63.0.54 · #1 is a u32 member index and #2 is a branch bit. One producer clears part of the record first. The receiver selects a member by index and branches on #2. Death and evacuation labels are unverified.

### D008 · Infantry member state transition

#1 selects a member and #2 supplies a signed 32-bit input. Both state slots receive the result. A later cleanup path selects states of at least 12. Input 1 yields 7 from state 7 and 1 from state 2. Enum labels unresolved.

### D009 · Infantry object phase and cleanup gate

#1 replaces an object-level phase code. A later cleanup path clears a 20-byte state block including that code when the signed phase is at least 12. This gate is independent of per-member filtering in D008.

### D00A · Infantry member reference position

#1 selects a member. #2 is a three-component f32 vector distinct from D002. One producer adds the member offset to the input vector for signed states below 12. Copy it directly on receipt without adding the offset twice. Exact use unresolved.

### D044 · Camera control list slot synchronization

2.63.0.54 · The FlightCameraControl path caches 32-bit list slot #1 and sets a valid flag. Application requires readiness, synchronization enabled and a different current slot. The cache resets to −1. The precise slot type remains open.

### D045 · Set local player number

#1 supplies the local player number as a signed 32-bit value. #2 is a separate 32-bit companion value with unresolved meaning. A player number alone does not identify a unit.

### D079 · Asynchronous unit change notification

2.63.0.54 · One Unit::changeUnitAsyncImpl producer zero-extends a 16-bit unit identifier to 32-bit #1 and sets #2. Generic construction can initialize both to zero. Receive effects remain open. Do not require #2 to be set.

### F010 · Leave mission request

2.63.0.54 · The guiMission binding leave_mp_session constructs LeaveMissionClientRequest. There are no additional fields. A receive path reads the envelope index separately. A request does not establish completion.

### F07E · Aircraft radio speech request

2.63.0.54 · FlightModelWrap__sendSpeakRadio sends one 8-bit argument. The receiver derives an additional condition from unit state. The speech ID table remains unresolved.

### F092 · Base destroyed

No additional payload. Set bit 0x10 in the base state.

### F094 · Base restored

No additional payload. Clear bit 0x10 in the base state.

### F095 · Base reset

#1 is an 8-bit team number and #2 is the signed 32-bit disableAfter value with unresolved time unit. For a destroyed base the reset path also constructs F094. Reset applies flags = flags & 0xFFD7.

### F097 · Capture-state reset

The handler clears conqTeam and mpTimeX100, both initialized to zero, and copies state snapshots. These are receiver effects. Do not consume two extra integers.

### F0A1 · Weapon reload schedule update

#1 is an i8 trigger group. #2 is a 32-bit reload time value used for scheduling and cancellation. For a valid index, store the time and increment the counter before continuing only if it exceeds a second time in the same group in signed comparison. F09F can reset this time to −1.

### F0A5 · Artillery target coordinates

#1 contains three f32 coordinates. A missing related object or zero superArtilleryCount ends this path early. F0A6 can contain perturbed coordinates. A gated branch sets nextUseArtilleryTime to f32(clock + interval), adding in double precision. A related superArtilleryCount is decremented only if nonzero. Neither clock nor count is #1.

### F0C0 · Personal mission result

Both fields are one bit. After mode and mission checks, add one to #2 to obtain the result argument. #1 selects the MissionResult notification when true or the personal-result path with MISSION_FAIL_OR_SUCCESS_PERSONAL when false.

### F0C4 · Request a kill streak reward

#1 is an 8-bit reward index. The handler obtains the player and availability list separately. Disabled rewards or an invalid index cause rejection. A request does not establish activation.

### F0C9 · Order request response

#1 is an 8-bit response code. OrderManager reports zero as accepted and nonzero as rejected. Specific rejection reasons remain unresolved.

### F0E0 · Select crew healing part and update healing time

No additional payload. After object checks and a matching record, healingCrewPart receives the selected 16-bit part ID, initially 0xFFFF. timeToHealingCrew starts at −1. Base b comes from an indexed table or a fallback. Coefficients u and v share a part row and m comes from the healing object. The formula applies only for b above f32(4e−19). Time unit unresolved.

### F100 · Separate engine controls

#1 is a bit copied to the control cache. A change updates isSeparatedEnginesControl. The bit does not select a particular engine.

### F108 · IR projector switch

#1 requests irProjectorEnabled in one bit, initially false. Unit and availability checks apply. Unchanged values skip notification. One sender inverts the old value, while the receiver assigns the transmitted value.

### F111 · Mission result notification

No additional payload. With mode value 7, a nonzero mission state and other guards met, the handler calls the MissionResult notification path with constant 4. The HUD onMissionResult consumes resultNum. Do not read 4 from the stream.

### F112 · Activate speed booster

No additional payload. Start only when speedBoosterActivated is false and speedBoosterCount is nonzero. Record speedBoosterStartTime, consume one charge and load speedBoosterTime from the object duration.

### F116 · Mission success or failure

#1 is a 32-bit input. This handler maps only 2 to MISSION_STATUS_SUCCESS and all other inputs to MISSION_STATUS_FAIL. A direct enum cast would be incorrect. Skip the update if unchanged.

### F12A · Sight distance setting

#1 is f32 sightDistance, initially 0. The receiver checks unit state and rejects NaN and unchanged values. See the producer threshold below. Physical units are unresolved.

### F139 · Ship primary and secondary trigger coupling

#1 assigns arePriSecTriggersCombined, initially false. Notify and store only on change. This flag describes coupling and does not establish firing.

### F14D · Periscope enable request

After object checks, isPeriscopeEnabled = bool(#1) AND periscopeCanBeEnabled. Both start false. shipPeriscopeCanBeEnabledUpdate supplies the permission to the HUD and does not establish activation.

### F14F · Strategy order node insertion with slot

2.63.0.54 · Nonnegative slot branch of nodeInsert. #1 slot, #2 flag, #3 order code, #4 extra parameter, #5 position vector, #6 node parameter, #7 sequence. For a valid slot the second component comes from the slot record. This path clears the flag and uses the sequence before increment. See the order mapping below.

### F150 · Strategy order node cleanup with slot

2.63.0.54 · Nonnegative slot branch. #1 slot, #2 flag, #3 node parameter. nodeEdit calls the cleanup function after the insertion function with the flag clear. Cleanup alone does not identify an edit.

### F15B · Ship electronic warfare state update

The gated branch sets isElectronicWarfareActive = true and isCapturedByAsm = false. Both start false. These effects consume no extra payload bits and do not prove successful interference.

### F15D · Fuse mode index

Sign-extend #1 as i8 and accept 0 through 3. fuseModeIndex starts at 0. Skip unchanged values and cases lacking the required objects. The ship HUD uses shipFuseModeUpdate to update shipState.fuseMode. Individual mode names remain open.

### F164 · Strategy order node insertion without slot prefix

2.63.0.54 · Negative slot branch of nodeInsert. #1 flag, #2 order code, #3 position vector, #4 node parameter, #5 sequence. This path clears the flag and uses the sequence before increment. See the order mapping below.

### F165 · Strategy order node cleanup without slot prefix

2.63.0.54 · Negative slot branch. #1 flag, #2 node parameter. nodeEdit calls the cleanup function after the insertion function with the flag clear. Cleanup alone does not identify an edit.

### F167 · Strategy mode ship action state

2.63.0.54 · The guiStrategyMode closeStrategyMode path emits #1=0 and launchShip emits #1=1. The receiver forwards the bit after object checks. These paths do not establish a universal strategy UI toggle.

### F168 · Deactivate smoke screen

No additional payload. smokeScreenActived starts false. A gated F130 path sets it. F168 clears it without notifying again if already false. F030 can also clear it on respawn.

### F16C · Alternative tank control mode

#1 assigns isEnableAlternativeTankControl. Its constructor initializes it to true. An equal value skips the write. The initializer does not identify the user preference.

### F172 · Target reference relay

2.63.0.54 · #1 is a 16-bit object reference with 0xFFFF for null. The receiver updates a reference and conditionally forwards that object to setNewTarget. One path can produce F07F. This does not establish radar lock.

### F173 · Depth charge explosion depth setting

#1 is f32 dcExplosionDepth, initialized to −1. The receiver rejects NaN and stores changed values directly. One adjustment path steps by 5 and wraps between the bounds. Depth units remain open.

### F177 · FPV shell camera control

fpvShellCameraControlEnabled starts false. It takes #1 when the capability check passes and false otherwise. planeShellFPVModeEnabledUpdate uses a separate view-mode comparison. Permission alone does not establish that the view is displayed.

### F17A · Weapon object cache update

#1 indexes the weapon table. Check bounds, object presence and type. #2 is the cache key and #3 the result. Reuse only for a matching key other than 255 and a nonzero result. Otherwise recompute. The single 16-bit store copies two bytes. Result labels remain open.

### F17D · Apply or remove a weapon slot selection record

#1 is a key and #2 selects apply or remove. On apply, the upper nibble of #3 is a match value and the lower nibble selects the slot. Convert #4 from u16 to float without scaling. One branch adds the current time base. Removal uses only #1. Still consume #3 and #4 according to the mask.

## Field evidence only

### D006 · Infantry member phase transition

2.63.0.54 · #1 is a member index. When both signed states are at most 11, this path updates both slots using the old state and an internal sequence. Phase labels unresolved.

### D00B · Infantry member float

#1 selects a member. #2 is stored directly as f32 with unresolved units. It shares the width of D008 but differs in type.

### D03F · Companion state for list synchronization

#1 overwrites a one-bit state. One camera update path checks the D044 slot only if this state or a separate internal condition is set. Other uses unresolved.

### F015 · Conditional explosion and damage effects

Interpret #1 as i32. #2 combines a 16-bit selector and 32 data bits. Only zero in #1 can request fullExploded. The nonnegative path can also request deathEffectDamaged if (flags & 0x18008) == 0x18008. Both start false and have additional state gates.

### F0BF · Three inputs to a related object

#1 is a u8 record index, #2 a u16 range selector and #3 an f32 increment. One accepted path computes f32(record value + #3). Skip the call for a missing object or a finite negative #3. Units unresolved.

### F0CC · View direction vectors and bounded scalar

One branch adds #2 to a reference vector and subtracts unit position, normalizes #3 as a direction, sign-extends #4 as i16 and clamps finite #5 to [0.01,100]. The scalar shares a destination with F07F but the bounds differ. A later view-direction update writes the shared scalar s as u16 using `q = trunc(f32(clamp(s,0.01,100) * f32(655.35)))`. This does not establish the wire width of #5 or any field-of-view unit.

### F0E7 · Three blocks and a damage effect

Consume three 96-bit blocks in order. This path uses #1 as three f32 values, copies #2 into an event and does not inspect #3. Requesting deathEffectDamaged requires (flags & 0x18020) == 0x18020 and further state checks. Still consume all of #3.

### F0EF · Record index and signed sequence

#1 is a u8 record index. #2 is a nested bitstream read in 16-bit increments. Successful reads sign-extend i16 to i32. The receiving object supplies the loop bound.

### F0FB · Event argument override

A nonzero #1 selects −1 for a downstream argument. Otherwise the value comes from a related record. Argument meaning unresolved.

### F0FF · Four-byte state slot

#1 overwrites a 32-bit state slot. It starts at 4 and other paths can write values from 0 through 4. Enum meanings unresolved.

### F113 · Request direction calculation by player slot

No extra payload. The envelope supplies the player slot. After slot and unit checks, one producer normalizes a difference of two positions and can send F114. The precise purpose is unresolved.

### F114 · Direction component conversion

#1 contains three f32 components x, y, z. The handler computes horizontal length sqrt(x*x + z*z) and passes y and this length to an angle calculation. Coordinate frame and use unresolved.

### F115 · Reset a related float

No additional payload. Set an f32 member of a related object to 5.0 if that object exists. Unit and purpose unresolved.

### F16A · Reference point and auxiliary state for direction calculation

#1 is f32 with an initial value of 10 and is output separately. #2 occupies one wire bit expanded into a byte. #3 is a three-f32 reference point on one path. The internal point-selection gate is separate from #2. See the formula below.

### F174 · Indexed state relay

2.63.0.54 · #1 is u32. This branch maps 0, 1, 4, 7, 8 and 9 to slots 0 through 5 respectively. A gated relay retains the original value, not the slot. Enum labels unresolved.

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

### F114

Direction angles in radians for finite inputs. Set the first angle to zero if both horizontal components are near zero.

```text
eps = f32(1e-7)
a = 0 if max(abs(x), abs(z)) < eps else -atan2(z, x)
b = atan2(y, sqrt(x*x + z*z))
```

### B088

Field transformation for accepted inputs only. The ID must be signed positive and other gates still apply.

```text
lane = (field3 >> 16) & 1
id = field3 & 0x7ffeffff
B072 = (sender, field1, field2, id, field4, field5, field6, field7)
```

### F112

State changes after activation guards pass.

```text
speedBoosterActivated = true
speedBoosterStartTime = f32(clock)
speedBoosterCount = speedBoosterCount - 1
speedBoosterTime = duration
```

### F116

Mission status mapping for this receiver.

```text
status = 2 if field1 == 2 else 3
```

### F14F / F164

Apply only to nodeInsert inputs 1 through 6. NODE_INVALID and NODE_SELF do not enter this conversion.

```text
script   order                wire
1        NODE_ORDER_RETURN      5
2        NODE_ORDER_POINT       0
3        NODE_ORDER_ATTACK      1
4        NODE_ORDER_DEFEND      3
5        NODE_ORDER_HUNT        2
6        NODE_ORDER_ORBIT       4
```

### B040

Each statistics node pairs low 24-bit values a and b with high bytes h0 and h1.

```text
w0 = (a & 0xffffff) | ((h0 & 255) << 24)
w1 = (b & 0xffffff) | ((h1 & 255) << 24)
```

### D006

Only when both signed states are at most 11. s is the old primary state and seed is the previous sequence value. u32 keeps the low 32 bits.

```text
seed = u32(seed + 0x9e3779b9)
t = u32((seed ^ (seed >> 16)) * 0x21f0aaad)
nextState = 14 - (t >> 31) if s in (7, 8) else 12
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
