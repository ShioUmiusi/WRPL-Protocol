---
title: MPI members and defaults
---

Client 2.63.0.50 with Datamine 2.63.0.47. Read fields using the [message catalog](../catalog/). Constructor defaults describe a fresh object. Do not reset existing state when a message is absent. Member names come from native registration. Message titles are descriptive.

## Associated messages

### F097 · Capture-state reset

The handler clears conqTeam and mpTimeX100, both initialized to zero, and copies state snapshots. These are receiver effects. Do not consume two extra integers.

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

### D002 · Infantry member data, first destination

#1 selects an infantry member. Copy the 12 bytes of #2 in 8- and 4-byte parts. D002 and D00A share a layout but write different slots. Position and velocity remain unproven.

### D008 · Infantry member state transition input

#1 selects a member. #2 enters state comparisons and transitions as a 32-bit integer. State labels remain open.

### D009 · Infantry object scalar

#1 overwrites a 32-bit value on the receiving object itself without indexing an infantry member. Purpose remains open.

### D00A · Infantry member data, second destination

#1 selects an infantry member. Copy the 12 bytes of #2 in 8- and 4-byte parts. D002 and D00A share a layout but write different slots. Position and velocity remain unproven.

### D00B · Infantry member float

#1 selects a member. #2 is stored directly as f32 with unresolved units. It shares the width of D008 but differs in type.

### F0A1 · Trigger-group state comparison

Interpret #1 as i8 and check the group index. #2 replaces a 32-bit group value. Further processing requires a signed greater-than comparison with a second group value. One F09F branch resets the same state to −1. Units are unresolved.

### F0A5 · Three-component input and conditional counter consumption

#1 has three 32-bit components. A gated branch decrements the related object’s superArtilleryCount only when nonzero. That count is not transmitted as #1.

### F0CC · View direction vectors and bounded scalar

One branch adds #2 to a reference vector and subtracts unit position, normalizes #3 as a direction, sign-extends #4 as i16 and clamps finite #5 to [0.01,100]. The scalar shares a destination with F07F but the bounds differ. A later view-direction update writes the shared scalar s as u16 using `q = trunc(f32(clamp(s,0.01,100) * f32(655.35)))`. This does not establish the wire width of #5 or any field-of-view unit.

### F16A · Reference point and auxiliary state for direction calculation

#1 is f32 with an initial value of 10 and is output separately. #2 occupies one wire bit expanded into a byte. #3 is a three-f32 reference point on one path. The internal point-selection gate is separate from #2. See the formula below.

## Calculation rules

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
