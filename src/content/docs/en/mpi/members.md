---
title: MPI members and defaults
---

Unmarked entries use client 2.63.0.50. Entries marked 2.63.0.54 add evidence from that build. Script reference: Datamine 2.63.0.47. Read fields using the [message catalog](../catalog/). Constructor defaults describe a fresh object. Do not reset existing state when a message is absent. Member names come from native registration. Message titles are descriptive.

2.63.0.54 · A stub denotes an empty generic writer. A sender may already have populated the submitted stream or transferred a temporary buffer. For the common nested stream S, read the logical bit length L as unsigned LEB128, align to the next byte boundary and consume `(L + 7) // 8` bytes. Only L bits belong to the inner record.

## 2.63.0.54 · Inner readers

- **D04A** Read a u16 count and process at most 522 pairs of (u16 index, f32 value). Only indices 0 through 521 update the table. Later writes replace earlier values.
- **D146** Read u8 flags and test bit 0 then bit 1. Each set bit adds two 384-bit blocks and three u8 values. Decode each byte x as `f32(x * (1.0 / 255.0))`. The inner length is `8 + 792 * popcount(flags & 3)` bits. The layout alone does not establish VR use.
- **D178** The fuel stream starts with u8 n followed by `min(n, 16)` 32-bit words. Units remain unresolved.
- **D136 / D137** D136 starts with a u8 mode. Zero selects raw records and any nonzero value selects compression. D137 starts directly with compression. Read compressed and original byte lengths in that order as unsigned LEB128. Each must be below 1048576. Require sufficient compressed bytes and exact Zstandard output length. Decompressed D137 starts with a u16 record count.


## 2.63.0.54 · Field masks and V strings

Read the little-endian u16 table offset, then the unsigned low-first seven-bit groups of the mask. Keep field numbers even when a bit is absent. For example, mask bytes FE 0E give 0x77E. F0D7 selects 1 through 6 and 8 through 10, skipping 7. Inline flags use the most significant remaining bit of the current byte first.

For the V codec, the sender computes n = max(stored byte count − 1, 0), excluding the trailing terminator. The prefix encodes the low 16 bits of n in one to three groups, with continuation in the high bit of the first two bytes. The body uses n bytes without the terminator. For a consistent record require n at most 65535. At an unaligned position, continue at the current bit cursor. This is distinct from the byte alignment of nested S streams.

## 2.63.0.54 · Compound references

Read F015 field 2, F117 field 1, F133 field 1, F13C field 1 and F14B field 6 as two consecutive reads, `ref16` then `aux32`. These are descriptive labels. The nominal width is 48 bits. Keep the second word separate even when the first resolves to no object.

* `0xFFFF` resolves to null. Otherwise compute `group = ref16 >> 11` and `index = ref16 & 0x7FF`.
* Groups 0–2 share one lookup table. Groups 9 and 10 each select a separate table. This resolver returns null for other groups or an out-of-range index. For example, `0x4803` selects group 9, index 3. Retain the original word when the table is unavailable.
* The reconstruction step takes the resolved object and the second word separately. The meaning of that word remains open. If the first read fails, the native reader still attempts a 32-bit read and skips reconstruction. A decoder should flag the incomplete field.

This layout alone does not identify the event represented by F14B.

## Associated messages

### B001 · Infantry synchronization ring read cursor

2.63.0.54 · The envelope selects a synchronization slot. Field 1 is the u8 read cursor of its 256-entry ring. The consumer uses 0xff for empty and can skip zero at the initial check. This byte is not a Boolean.

### B00C · Infantry sync ring update and cursor reply

2.63.0.54 · Two u8 cursors followed by a nested stream. If the first is not 255 and the current cursor is zero, the handler returns 255 immediately. Otherwise it stores the second cursor before processing the stream. A nonzero result supplies the low byte for B001. Inner records remain open.

### B00E · Replicated object batch

2.63.0.54 · The message carries a direct stream. The full replication path emits a byte tag and a 16-bit count with the high bit set, using a rounded byte length for the body. A single-object path emits zero, one, a type byte and object data before buffer handoff. The stub does not mean empty payload.

### B013 · Airburst projectile reconstruction

2.63.0.54 · Position triple, u16 unit reference, u16 packed index and a projectile flag. Resolve the unit before selecting the gun with the high byte and a projectile entry in its active ammunition set with the low byte. The flag is copied to the new projectile. Its purpose remains open. The position feeds both creation position arguments. The high byte is signed for bounds checking.

### B01D · Aircraft and weapon change request

2.63.0.54 · The aircraft and weapon request path and the repair-result path share this sender. Its diagnostic identifies SemChangeAircraftRequest. There are 21 table fields. Fields 10 and 11 come from float registers. The last 96-bit block is copied in 8 and 4 byte pieces. Its meaning remains open. A request does not imply acceptance.

### B01E · Aircraft change result from host

2.63.0.54 · Field 1 is resultReason u8. Zero means accepted. Only then are selection strings 2 and 3 and a 32-bit value 4 copied into pending state. Nonzero reasons still reach the result handler. String subtypes and the unit of field 4 remain open. The mask controls wire presence.

### B02C · Mission time scale and trigger clock

2.63.0.54 · The missionSetTimeSpeed path sends its first float argument speed in field 1 and realtimeTriggers in field 2 (default false). This path falls back to zero without a valid float argument. For finite inputs the receiver stores both values when the global inhibit flag is clear and 0 ≤ speed < 10. Near zero, the clock flag affects trigger pausing. Example: 0.01 and true select one percent simulation speed with real-time triggers.

### B040 · Air hit statistics submission

2.63.0.54 · Sender operation air_hit_stat. The generic writer is a stub. The producer writes two 32-bit words per node to a buffer before submission. The formula describes one record only. Count, framing and component meanings remain open.

### B042 · Air position statistics submission

2.63.0.54 · air_pos_stat submits after successful preparation. Each 20-byte source record supplies u32 a, u16 b and u8 c at offsets 0, 4 and 6. Two u16 words precede 12 bytes copied from offset 8. Each record takes 128 bits. Lost and overlapping bits prevent unique inversion.

### B060 · Per-player model sync retry reset

2.63.0.54 · Read u8 H and u8 T followed by as many u16 entries as the low six bits of H specify. The top two bits select a table. Senders use modes 0 and 1. Removal requires a valid index and a matching timestamp byte. Time t is promoted from f32 to f64. Mode 0 shares a table with remote aircraft updates. Mode 1 shares another with ground model updates. A matching index and time tag disable the retry threshold and zero the counter while retaining the record and timestamp.

### B062 · Spectate request

2.63.0.54 · One 32-bit request value with distinct zero and nonzero paths. The failure diagnostic obtains unit, player and human status from context. The identifier namespace remains unresolved.

### B063 · Vehicle control history confirmation or reset

2.63.0.54 · In the B08B path, a leading one clears confirmation state and ends the nested stream. A zero precedes a 13-bit packet number, low byte first. A confirmation candidate must still be in the history window with a valid slot. The number alone cannot reconstruct missing history.

### B065 · Flight model control input

2.63.0.54 · Unit version u8 precedes a nested stream. It begins with u32 flags, two equally wide unsigned counters (loop count and incrementing sequence number) and one byte. Short words are zero-extended. Later, flags & 0x1000 gates two signed 8-bit FM axes scaled by 127. Omission clears both. A version mismatch can still decode into scratch storage, so decoding alone does not imply application.

#### FM axes and designation array

In 2.63.0.54, The writer sets 0x100 and uses 16 bits each if both the loop count and the incrementing sequence number are below 65536. Otherwise each takes 32 bits. The axis pair follows intervening optional fields and precedes the designation array. Its offset varies. Let f round to float32. Encode each normal finite FM component u and v as follows.

```text
q(a) = clamp(trunc(f(a × 127)), −127, 127)
present = (flags & 0x1000) != 0
present = true   → read i8(u), i8(v)
decode(q) = f(max(−127, q) × f(1 / 127))
count = (flags >> 13) & 15
```

Write both bytes if either quantized value is nonzero. Truncation is toward zero. The reader maps −128 to −127. A clear presence bit resets both axes. A failed read does not imply this default. Designation counts above 8 are rejected. A missing message leaves the operation unknown.

When the same FM state drives aircraft manual control, its input is (−u, v). Applying decoded state gives (−decode(qᵤ), decode(qᵥ)) for that receiver step. For X-4, v values 0.038 and 0.0392 both encode as 4 and decode to about 0.0314961. Direct B0DC quantization of the original values yields 0 and 1 respectively. Neither original amplitude nor physical keys can be uniquely recovered.

#### History count and receiver interpolation

The 2.63.0.54 FM writer puts the current record in the B065 inner stream and appends a u8 history count. For queue length n the writer emits 0 if empty and (n − 1) − max(n − 1, 0) otherwise, also zero. Reserve all eight bits. A version mismatch or failed state check can select a scratch decode that consumes only the current record. The normal queue path has a separate history reader.

B065 and B0DC each compare the last item of their own queue with the incoming record. Once the interpolation path is reached, a previous item, equal inner marker bytes and a sequence gap Δ from 2 through 31 produce Δ − 1 intermediate states. Otherwise this interpolation is skipped. Queue limits and look-ahead checks can bypass this path earlier. Let f round to float32 and let a and b be the earlier and later values of one axis.

```text
Δ = sequenceNew − sequenceOld
i = 1 … Δ − 1
t = f(i × f(1 / Δ))
axis[i] = f(a + f(f(b − a) × t))
```

B065 interpolates decoded FM components and assigns the previous sequence number plus i. The synthetic marker is internal. A zero history count still allows interpolation. Label generated states separately from transmitted inputs.

### B066 · Flight model authority-approved state

2.63.0.54 · Unit version u8, buffer version u8, ordering timestamp f32 and nested delta stream, in order. The envelope algorithm is shared with B08C. Time must increase strictly. The top version bit marks a full baseline. B0E5 acknowledges the updated buffer version before further application checks including the unit version. Inner physics data varies by vehicle.

### B068 · Mission event dispatch

2.63.0.54 · Three 32-bit words. Field 1 is the mission event code. Fields 2 and 3 depend on the event. The receiver dispatches codes 0 through 13 and handles other codes as unrecognized. Event 6 can become 3. Only this branch uses argument 2 to index opposing sides. N and C are local unsigned values outside the payload.

### B069 · Unit delta compression packet confirmation and reset

2.63.0.54 · A temporary stream is transferred before submission. The u16 index uses low seven-bit groups first, with continuation in the top bit of each of the first two bytes. The third byte is at most 3 on this path. A set bit clears the entry. A zero bit reads value at the configured width, preserving the old top bit and setting validity. The record index and sender select the confirmation state. This build initializes historyBits = 5 and indexBits = 13. Control bit 1 resets confirmation. Bit 0 reads a 13-bit confirmedPacketNo. Entries follow one another until the stream ends. The record index and confirmed packet number are distinct.

### B06E · Cumulative damage-part hit count

2.63.0.54 · Field 1 references a part name. Zero resolves to body_dm first. The receiver maps that reference to a signed 16-bit local part index. Field 2 is the 32-bit total. Damage processing increments a valid counter and sends the result, or sends zero for an invalid local index. Reception replaces the count.

### B072 · Relayed preset voice message

209 field bits. #1 is a sender index from the incoming envelope widened to 32 bits. #2 through #8 correspond to B088 fields #1 through #7, with the ID processed before relay. The consumer checks mute state and uses voice prompt resources.

### B07B · F07A progress acknowledgement

2.63.0.54 · Echo the update serial followed by the low checksum byte. A third byte echoes the team. Value 2 selects the second bank.Only the inner raw float bytes enter the checksum. The client index comes from the envelope. Ignore a stale serial. Clear the pending bit only if both fields match.

### B07D · F07C progress acknowledgement

2.63.0.54 · Echo the update serial followed by the low checksum byte. There is no team field.Only the inner raw float bytes enter the checksum. The client index comes from the envelope. Ignore a stale serial. Clear the pending bit only if both fields match.

### B085 · Bailout timer expiry notification

2.63.0.54 · No additional fields on this path. The receiver returns F050 only when bit 2 of a local flag byte is set. The specific player action remains unresolved. One producer detects a positive timer crossing to zero or below. The timer reloads from timeToBailOut and timeToBailOutDeviation. F050 also has independent producers.

### B088 · Preset voice message request

177 field bits. #1 is a flag, #2 a category from 1 to 4, #3 a flagged command ID, #4 a selector from 0 to 3, and #5 a 16-bit object handle with 0xFFFF for null. #6 and #7 are 32 bits each. The receiver separates bit 16 of #3 and checks the ID range. See B072.

### B08B · Vehicle control history packet

2.63.0.54 · A unit version byte precedes a nested stream. Verified unit types 3 and 5 read a full flag (1 bit), history distance (5 bits), packet number (13 bits, low byte then upper five), and variable u16 byte count, then align to the next byte for data. Full packets carry raw bytes. Deltas require a history base for this unit and version. Other 8 → S messages may differ.

### B08C · Vehicle authority-approved state

2.63.0.54 · Unit version u8, buffer version u8, ordering timestamp f32 and nested delta stream, in order. The envelope algorithm is shared with B066. Time must increase strictly. The top version bit marks a full baseline. B0E5 acknowledges the updated buffer version before further application checks including the unit version. Inner physics data varies by vehicle.

### B08D · Sequenced batch with weapon states

2.63.0.54 · The inner prefix has 320, 192, 32 and 8 bits, a flag and a conditional seven bits. The cursor resets to reread the same prefix. Two u8 counts are capped at 64 and 3. The tail has 192 bits. A tag can end parsing early. Older or equal sequences do not commit. The first count covers the WeaponState array. The following rules describe one entry. The second array has its own codec.

### B090 · Named integer property update

2.63.0.54 · Field 1 is a runtime name and field 2 is a u32. After name lookup, bounds and object checks, the receiver stores the arithmetic negation of field 2 with 32-bit wraparound. The target property depends on the name.

### B091 · Unit version slot registration

2.63.0.54 · Field 1 is a unit lookup key from the low 11 bits of the unit identifier. Bitset mode requires the authority version to equal field 2 and differ from field 3. The envelope selects the slot. Only insertion increments the count. A separate branch bypasses the bitset. Timer units remain open.

### B092 · Unit version slot removal

2.63.0.54 · The same unit lookup key as B091. Field 2 must match the authority version. Out-of-range and duplicate removals have no effect. Removal does not invert the unconditional count branch of B091.

### B095 · Ground vehicle desynchronization statistics

2.63.0.54 · The first six u32 counts are processed, unmatched, untestable, small, large and duplicates. Field 7 (u8) is 0x46 on one sender path. Its meaning remains open and this statistics branch does not read it. The leading log identifier comes from the local unit. A ratio of 1 represents 100%.

### B097 · Ground vehicle exit request

2.63.0.54 · The producer references leaveVehicle. No extra fields. The receiver takes the F050 path if the service is absent or its unit check is false. A positive check selects a different handler. A request does not establish that the crew left.

### B0A2 · Request respawn base resynchronization

No additional payload. The sender logs a request for respawn base resynchronization and sets a local request flag. The receiving path remains unresolved. This does not prove completion.

### B0A3 · Partial unit physics snapshot

2.63.0.54 · The envelope carries a unit version check byte (u8), a 32-bit copy of atTick and a nested stream with a varint bit length rounded up for byte storage. Its CommonPhysPartialState prefix contains little-endian position (3×f64), orientation quaternion (4×f32), velocity (3×f64), atTick (i32), unitVersion (u8), then a control delta flag and an optional 7-bit delta. Two verified receivers update the cache only on successful decoding and a strictly newer signed inner tick. Continue at the exact bit cursor for derived data.

### B0A8 · Return stream during unit authority updates

2.63.0.54 · Aircraft and ship authority updates can submit a nonempty staging stream. The aircraft path has additional gates. The formula gives one test on finite local values A and B with unknown units. Send and skip paths can reach the same staging-length reset. A message alone does not establish desynchronization.

### B0B4 · Client module inventory report

2.63.0.54 · The sender passes the message and its embedded stream to a shared helper in mode 1. This is a call argument. It does not establish a wire field. This path uses a fresh process module inventory. The shared sender writes a 32-bit digest, an unsigned low-seven-bit-first length, text bytes and the length-prefixed five-byte string win64. The length prefix uses the low 16 bits while the body uses the original length. Dynamic keys and receiver use remain unresolved.

### B0BA · Client module inventory baseline

2.63.0.54 · The sender passes the message and its embedded stream to a shared helper in mode 0. This is a call argument. It does not establish a wire field. This path uses a previously prepared inventory. Pairing with B0B4 is not guaranteed. The shared sender writes a 32-bit digest, an unsigned low-seven-bit-first length, text bytes and the length-prefixed five-byte string win64. The length prefix uses the low 16 bits while the body uses the original length. Dynamic keys and receiver use remain unresolved.

### B0C5 · Winch eligibility and scope

2.63.0.54 · The first bit is the requested value. The second controls whether to update the wider scope flag as well. A regular toggle inverts isWinchable with bit two clear and preserves isWinchableAll. Another path sets bit two. Disabling also reaches a cleanup path. No tow target is encoded and the message does not establish a rope connection.

### B0C6 · Rope connection creation

2.63.0.54 · A u16 object handle with null 0xffff accompanies three f32 values. The accepted path invokes the same constructor as tank.debug_ropes. The connection stores the vector. Distance uses transformed endpoints, so the vector magnitude alone is insufficient. The specific use of the rope remains open.

### B0CE · Walker physics controls

2.63.0.54 · Unit version u8 precedes a nested stream. An independent bit after four 32-bit words does not gate the next two words. Two bytes, three more 32-bit words and a raw 256-bit block follow. The sender appends a history count byte at bit offset 561, zero for nonnegative queue lengths. Component names remain open.

### B0D3 · Team position marker response

2.63.0.54 · Fields in order are source index u32 widened from the sender envelope byte, kind u32, dispersed position 3×f32 and blink duration f32. This display path accepts only kinds 0 through 7 and omits the index from the stored marker.

### B0D4 · Team position marker request

2.63.0.54 · A u32 kind and three f32 coordinates. One producer uses kind 7 and the unit position. Sender and handler apply distinct cooldown checks. The handler admits kinds 0 through 10. Horizontal dispersion draws for z then x and shifts toward positive values at defaults. See B0D3 for the response.

### B0DC · Rocket controls by projectile index

2.63.0.54 · Outer unit version u8, projectile index u32 and nested stream. The receiver matches an associated projectile by index and forwards controls to its physics controller. Read 32, 32, 8 and four 96-bit blocks. The first presence bit adds 96 bits. The second adds two f32 values and two flags. Absent blocks reset to zero. Decode using transmitted bits. Only the sender tests the threshold. A history count u8 follows. On the manual operated branch, x and y are quantized control components stored as f32. The separate flags p and q accompany them. The pair alone cannot identify physical keys.

#### Manual operated controls

The rocket configuration flag `operated` defaults to false. It does not set guidanceType. MCLOS and SACLOS are separate guidance categories. Their remote guidance list membership and this message's control association use different checks.

The 2.63.0.54 sender checks the projectile handle against the carrier's associated list. Input calculation requires a configuration, projectile flag 0x02 and time strictly beyond start time plus operationTimer. This send branch also requires the projectile flag byte to equal 3 and a new control step. Active automatic aiming or an unexpired forceAutoAimingTimer selects other calculations. Both timers default to zero seconds.

For manual input with autoLeveling off, let f round to float32, a be one input component, g be controlSensitivity (default 1) and M be maxAxisValues (default π). For ordinary positive M and finite inputs, compute each component separately.

```text
s = clamp(f(a * g), -M, M)
scale = f(f(1 / M) * 128)
qAxis = f(floor(f(s * scale)))
command = clamp(f(qAxis * f(M / 128)), -g, g)
```

An M at or below approximately 4 × 10⁻¹⁹ produces zero. Each of x and y carries one qAxis as f32. Read the pair and both flags using the second presence bit, resetting all four to zero when absent. The manual fallback uses command as an internal control value. Its physical angular unit is unconfirmed.

X-4 and AGM-12B both configure g = 0.2, M = 1 and operationTimer = 0.01 seconds. Inputs −1 and +1 encode as −26 and 25, reconstructing approximately −0.2 and +0.1953125. Flooring accounts for the asymmetry.

With operated enabled, active control, a carrier and a controller, the projectile update checks carrier-to-projectile separation using `dot(delta, delta) < operatedDist²`. The default is 500 metres, X-4 uses 4000 metres and AGM-12B uses 8000 metres. Equality clears the active control flag. This check does not restore it automatically. When a guidance runtime exists, its handler runs first. The manual fallback applies when it does not take over. Control validity is separate from both B0DC presence bits.

#### Recovering controls without B0DC

On the aircraft path in 2.63.0.54, both the published carrier cache and the manual controller take (−u, v) from internal FM inputs (u, v) before sensitivity and quantization. The inspected FM writer and reader show no direct transfer of this pair. A designation direction cannot substitute for it.

An optional F0DB tail carries controller vectors. Only read the presence bit below for record header bits 1 then 0 with the global tail switch enabled. Other branches can omit the entire section. E requires operated, valid control, a projectile handle in the carrier association list, and either no guidance configuration object or a clear controller exclusion flag. The tail body requires E and either automatic aiming for the current mode or a time strictly before start + forceAutoAimingTimer. The mode selects the regular or arcade switch. Valid manual control alone does not imply presence.

| Order | Content | Bits |
| --- | --- | --- |
| H | Presence, stop if clear | 1 |
| P | Carrier-local point | 24 |
| D | Direction encoded as two angles | 24 |
| B | Presence, followed by a vector if squared length exceeds 1 | 1 or 25 |
| F | Presence, followed by a vector if squared length exceeds 3.04617424 × 10⁻⁶ | 1 or 25 |

For carrier linear transform R and translation t, the writer uses P = R⁻¹(world − t). With a carrier transform available the reader writes world′ = R × decode(P) + t. B and F are local labels. The section takes 1 + H × (50 + 24 × (presentB + presentF)) bits. None of the four vectors writes the manual axis pair.

Decode an explicitly omitted pair in a present B0DC control record as zero. Mark the axes unknown if the whole message is missing. With F0DB alone retain the available vectors and motion state. They cannot establish release, physical keys or original amplitude. Even a known quantized command can correspond to multiple inputs because of flooring and clipping.

#### Controller vector production and differences

In the traced automatic update, P comes from a world-space control point W. One branch normalizes a nonzero candidate point minus W to obtain D. Another copies a direction. Some paths add a transformed offset to W. Use internal values before and after a single update, not consecutive network snapshots.

```text
age = f(f(now) − start)
k = f(1 / h) if age > 0.5 s and abs(h) > f(4e−19) else 0
B = f(f(Wnew − Wold) × k)
F = f(f(Dnew − Dold) × k)
```

Here f rounds to float32 and h is the supplied update step in seconds. B is the world control point rate in m/s. F is the direction component rate per second, distinct from Euler angle rates. Both are zero through age 0.5 s inclusive. Their squared-length gates still apply before transmission. The direct manual path with automatic leveling off can change both axes while leaving W and D unchanged. Different commands can therefore yield identical vectors.

#### Projectile control queue and message identity

The 2.63.0.54 sender wraps the current control record and a u8 history count in B0DC. The count is zero by the B065 formula. The receiver resolves projectile handles associated with the carrier and matches the projectile index. It passes the inner stream to the matching controller when available. The history reader retains a nonzero-count branch.

The inner prefix contains a u32 step, a u32 incrementing sequence number and a u8 marker. See B065 for interpolation conditions and weights. The manual path interpolates the float-stored quantized axes without another floor operation. Each boolean is the logical OR of its two endpoints. With a sequence gap of 2 and endpoint values −26 and 25, the intermediate value is −0.5. This does not establish transmission of a fractional command.

The two identified direct writer paths submit B065 and B0DC respectively. B08B, B0CE and B145 use the same virtual slot, but the receiver type determines the reader. Neither the slot nor a coincidental message number inside a payload establishes the layout.

### B0E5 · Authority state buffer version acknowledgment

2.63.0.54 · One u8 sets confirmedVersion. B066 and B08C return the next version after reconstructing the buffer. When sending a new snapshot, a confirmation mismatch resets the baseline and marks a full state. The acknowledgment alone does not establish application to the physics object.

### B0F5 · Scouting request and view direction check

2.63.0.54 · #1 references the scouting unit and #2 the candidate target. Both use 16 bits with 0xFFFF for null. #3 carries three f32 direction components. One sender normalizes the unit view direction. Receiver checks include scouting ability, timer, range and target state. A request does not establish successful spotting.

### B107 · AC client queue message

2.63.0.54 · Direct send and drain paths of the AC client-to-server queue use the same message ID. Field 1 is a nested stream and field 2 is a byte from the queue entry. The byte enum and inner contents remain opaque.

### B11D · Unit pair bitset in detection updates

2.63.0.54 · Field 1 carries a low 11-bit unit key i. Field 2 is a nested stream. After unpacking, cap the bit count by the local unit table size. Skip self and update the unordered pair bit. Input 1 clears it and 0 sets it. Out-of-range pairs are skipped. The symmetric table alone cannot encode observer direction or establish final visibility or cloud occlusion.

### B12E · Terrain height comparison request

2.63.0.54 · The handler resolves a player and unit from the request source. Terrain availability, enablement, cooldown, player and unit checks can suppress F12F. No separate request parameters are evident on this path. The catalog retains the writer qualification.

### B13F · Tracked mine detonation request

2.63.0.54 · Empty payload. The native action ID_MINE_DETONATION maps to the mine_detonation HUD action. Both endpoints check canMineDetonation and unitState ≤ 1. The receiver looks up the context unit UID and can queue a local event. No countdown, position or damage value is transmitted. The request alone cannot establish the explosion outcome.

### B145 · Human control state

2.63.0.54 · An outer unit version byte precedes a nested stream. Its 23-byte prefix carries unitVersion u8, producedAtTick i32, packedState, extendedState, walkPacked (u16 each), then wishShootDirPacked, wishLookDirPacked and shootPos (u32 each). This path always writes extendedState. A history count byte follows. With zero history one observed sender branch appends 56 bytes and another count byte. Read the two version bytes separately.

### B16B · Spatial reference point for direction calculation

2.63.0.54 · Field 1 holds three f32 components. The receiver stores point P before testing the second field. Direction calculations use Δ = P − object position. Field 2 is a separate 32-bit word. A set 0x100 flag in receiver state preserves the previous word. Its reference type is unresolved.

### D002 · Infantry member position

#1 selects a member and #2 holds three f32 position components. During cleanup, if finite squared distance from the object reference exceeds 10000, rebuild position as reference plus member offset. This correction is separate from reception.

### D006 · Infantry member phase transition

2.63.0.54 · #1 is a member index. When both signed states are at most 11, this path updates both slots using the old state and an internal sequence. Phase labels unresolved. 2.63.0.54 · The u32 index selects the same member table as D007. Old primary states 7 and 8 use f32(0.05) as a callback parameter. Other eligible states use f32(0.01). The specific action remains unresolved.

### D007 · Infantry member slot cleanup

2.63.0.54 · #1 is a u32 member index and #2 is a branch bit. One producer clears part of the record first. The receiver selects a member by index and branches on #2. Death and evacuation labels are unverified.

### D008 · Infantry member state transition

#1 selects a member and #2 supplies a signed 32-bit input. Both state slots receive the result. A later cleanup path selects states of at least 12. Input 1 yields 7 from state 7 and 1 from state 2. Enum labels unresolved.

### D009 · Infantry object phase and cleanup gate

#1 replaces an object-level phase code. A later cleanup path clears a 20-byte state block including that code when the signed phase is at least 12. This gate is independent of per-member filtering in D008.

### D00A · Infantry member reference position

#1 selects a member. #2 is a three-component f32 vector distinct from D002. One producer adds the member offset to the input vector for signed states below 12. Copy it directly on receipt without adding the offset twice. Exact use unresolved.

### D00B · Infantry member motion multiplier

#1 selects a member. #2 is stored directly as f32 with unresolved units. It shares the width of D008 but differs in type. In 2.63.0.54 field two multiplies the position integration step. One sender selects a coefficient by member state. Units of metres per second are unconfirmed.

### D01F · Shell airburst effect

2.63.0.54 · Fields are position (three f32 values), scale f32 and effect ID i32. The explosionInAir path derives the scale from shellExplScale. The receiver uses it on all three transform diagonal entries. selfDestructionFx can select the effect. The fallback ID for this branch is 9.

### D020 · Linked turret two-component control update

2.63.0.54 · Field 1 indexes a turret record. When updates are allowed, fields 2 and 3 replace a pair of f32 controls, then propagate to linked records. A separate update integrates two rates over a step. These components have separate storage from F026/F027 snapshots. Field 4 is zero at one sender and a float argument at another. This receiver does not consume it.

### D03F · Cutscene timer state

2.63.0.54 · One bit. A missionStartCutscene path puts duration (default 10) in the timer. showSmartCutscene and missionStopCutscene also modify it. A transition in the comparison with zero can cause transmission. The receiver replaces its flag and applies further view conditions. The duration is not sent.

### D041 · Weapon slot aim reference and angle cache control

2.63.0.54 · #1 is a signed 16-bit slot index, #2 a one-bit flag and #3 a world-space reference point P of three f32 values. A valid slot stores both flag and point without normalization. One verified sender sets the flag. A set flag permits point-based resolution and skips the F052/F070 azimuth and elevation reload in the slot cache branch. P supplies no entity identity and need not be a target center.

### D044 · Camera control list slot synchronization

2.63.0.54 · The FlightCameraControl path caches 32-bit list slot #1 and sets a valid flag. Application requires readiness, synchronization enabled and a different current slot. The cache resets to −1. The precise slot type remains open.

### D045 · Set local player number

#1 supplies the local player number as a signed 32-bit value. #2 is a separate 32-bit companion value with unresolved meaning. A player number alone does not identify a unit.

### D048 · Aircraft collision-point effect batch

2.63.0.54 · The count uses up to five low-first seven-bit varuint32 groups. Require a positive count no greater than floor(remainingBits / 192). Each record contains u32, a four-byte gap, f64, u8 and a seven-byte gap. The receiver narrows f64 to f32. Preserve gaps without assuming zeros. The first word indexes the aircraft collision-point table. The regular path matches an existing effect or transforms the local collision point into world coordinates. The effect slot retains the narrowed scalar. The final byte affects effect selection. A deferred path also exists. The record count cannot establish a hit count.

### D04A · Cockpit instrument input snapshot

2.63.0.54 · Configured inputs in order with magnitude strictly above f32(1e-5). Reset on receipt. See the D04A cockpit parameter index for keys and sampling rules.

### D079 · Asynchronous unit change notification

2.63.0.54 · One Unit::changeUnitAsyncImpl producer zero-extends a 16-bit unit identifier to 32-bit #1 and sets #2. Generic construction can initialize both to zero. Receive effects remain open. Do not require #2 to be set.

### D089 · Decal list processing mode

2.63.0.54 · The mask selects a nested stream and u32 mode. Modes 0 through 3 are accepted. Other values return 4. Entries matching decal are removed before mode-dependent conversion or merging and list reconstruction. Individual mode names are unresolved.

### D08E · Oriented self-destruction effect

2.63.0.54 · Effect ID i32, position triple, scale and direction triple (seven f32 components). The traced sender requires explosionInAir off, selfDestructionInAir on and positive scale. It writes a zero direction. The receiver passes direction to a basis routine without loading scale. This branch uses fallback effect ID 8.

### D0AD · Unit delayed-state synchronization

2.63.0.54 · One bit, delayed, set for true. The sender combines a special state predicate with three flag bits. The receiver replaces only bit 24 and invokes onDelayedStatusChange only on a change of the combined predicate. A clear bit can leave the unit delayed. This is not a latency measurement.

### D11B · Kill streak rule flag

2.63.0.54 · Field 1 is a single bit replacing mission setting useKillStreaks. Mission loading gates this setting on gt_versus. The message handler does not reapply that gate. The air raid alarm logic reads the same flag alongside separate state and timing checks.

### D136 · Replay reflectable object updates

2.63.0.54 · The writer uses mode 0 through 1023 batch bytes and 1 above that. The reader takes zero as raw and nonzero as Zstandard. Each byte length includes the reference and field body but excludes the length itself. Resolve the object or skip to the record boundary. Keep ordering and repeated updates.

### D137 · Replay per-unit typed snapshot

2.63.0.54 · Decompress directly and read a u16 unit count. Each entry carries a variable slot, a state bit, a u32 bit length, a u16 type and typed data. The length includes the type. State updates unit flag bit 2. Zero also clears bit 24. Skip the body by length on a missing unit or type mismatch. A separate slot table follows the unit list. It stores per-unit delta history used by ground model synchronization. Active slots hold a 13-bit sequence and 32 individual streams, including lengths for empty streams. Slot count is independent of the earlier unit count. In the checked 101431 sequence type 0 carries three aircraft weapon group flags. Types 3 and 8 carry a weapon slot list. Read ground entries in slot order and apply only on matching slot and weapon key. Negative time differences are valid and zero can be a writer default. Do not substitute the loadout trigger enum for the key.

### D146 · Replay VR hand poses

2.63.0.54 · The low two bits of a u8 mask select hand slots 0 and 1. The sender omits the whole message if neither is valid. In slot order, each active hand carries two 48-byte pose blocks followed by three normalized u8 channels, totaling 99 bytes. Pose frames and finger mappings remain unresolved. The receiver keeps previous and current samples and adds 0.1 to the local replay clock for the new sample time. No timestamp is encoded here.

### D171 · Current selected target reference

2.63.0.54 · One u16 reference, null 0xffff. The playerLockTarget selection path copies a target reference to the local unit. The recorder detects reference changes. The receiver resolves the object and updates selection using its identifier. Null or a zero identifier clears selection. Mission condition isTargetLocked compares the reference with a specified object. This alone establishes neither radar tracking nor seeker lock.

### F010 · Leave mission request

2.63.0.54 · The guiMission binding leave_mp_session constructs LeaveMissionClientRequest. There are no additional fields. A receive path reads the envelope index separately. A request does not establish completion.

### F015 · Conditional explosion and damage effects

Interpret #1 as i32. #2 combines a 16-bit selector and 32 data bits. Only zero in #1 can request fullExploded. The nonnegative path can also request deathEffectDamaged if (flags & 0x18008) == 0x18008. Both start false and have additional state gates. In 2.63.0.54 one unitDamage path requires doExplosion and further unit checks. This condition is not a wire field.

### F016 · Damage smoke effect

2.63.0.54 · The part damage path widens a nonnegative part index to 32 bits. This receiver uses the unit transform and smokeFx (default tank_smoke_small) without reading the index to place the effect. Another sender writes zero.

### F017 · Damage fire effect

2.63.0.54 · The part damage path widens a nonnegative part index to 32 bits. This receiver uses the unit transform and fireFx (default tank_fire_big) without reading the index to place the effect. A subsequent branch copies timeToFire (default −1) to a timer.

### F018 · Simplified ground vehicle kill notification

2.63.0.54 · The simplified kill path sends no additional fields. The handler requests unit state 2 and processes destruction effects. A local bailout path also calls this handler. The message encodes neither a cause nor an attacker.

### F01A · Single-shot trigger group and member selection

2.63.0.54 · Both fields occupy 32 bits. #1 selects a weapon trigger group. Signed #2 selects traversal of the group at −1 or restricts processing to a matching member ordinal otherwise. Individual state checks still apply. The ordinal is not a global entity ID. Traversal does not guarantee that every member fires.

### F01B · Ground weapon start fire

2.63.0.54 · Field 1 is trigger u8. Field 2 packs triggerGroup in the high nibble and the requested ammunition set index in the low nibble. Ammunition selection checks trigger and triggerGroup. The active set can lag the request. There is no third field. The receiver supplies zero.Matching guns forward the limit to new projectiles. Trigger matching and ammunition selection have separate checks. Neither implies a hit. This limit is separate from the F0F0 fuse setting.

### F026 · Turret axis 0 override

2.63.0.54 · Field 1 is a u32 index, 2 an f32 snapshot and 3 the enable bit. The sender captures the current axis value on a transition. After an index check, the receiver stores the snapshot on either transition and clears an axis accumulator only when enabled. Axes are independent and numbered by storage order. Angular units remain open.

### F027 · Turret axis 1 override

2.63.0.54 · Field 1 is a u32 index, 2 an f32 snapshot and 3 the enable bit. The sender captures the current axis value on a transition. After an index check, the receiver stores the snapshot on either transition and clears an axis accumulator only when enabled. Axes are independent and numbered by storage order. Angular units remain open.

### F02F · Unit respawn request

2.63.0.54 · Mask field 1 is base (spawn base selector, i8), 2 is onPlayer (player selector, i32), and 3 is pos (requested position, three consecutive f32 values). One sender path uses −1, −1 and a zero vector. The receiver may substitute local selections. Loading, GUI state and zone checks can prevent respawn. The requested position need not be the final spawn position.

### F031 · Damage part state update

2.63.0.54 · A zero u32 part key can resolve to body_dm. The second u32 feeds a downstream hash. Old states 2 through 15 skip the update. Two single bits follow. The first selects the new state and the second goes separately to the callback.

### F037 · Local target search timer for a detected unit

2.63.0.54 · Two 16-bit references identify the observing unit and detected unit. With both resolved, a local observer and a clear low state bit on the target refresh its countdown. Two findTarget paths test remaining time for flagged candidates. This gives neither the detection modality nor a guarantee of selection.

### F038 · Owner player view direction and auxiliary state

2.63.0.54 · Directly written stream. Four i8 values, three i16 values, a 24-bit direction, flagged u16 index, u16 scalar, presence bit, optional compressed reference and normalized u8 follow in order. No byte alignment before the reference. The unflagged index addresses a local table with 65535 handled separately. The receiver also checks object and player association. Individual names of the four and three components remain unresolved.

### F03B · Scripted HUD hint

2.63.0.54 · Field 1 is a V string carried into the HUD notification as hintId. Known senders include hints/one_minute_left and hints/spawn_on_backup_zone. These are hint keys. Display text depends on the client.

### F04D · Aircraft explosion event and fuel scaling

2.63.0.54 · One mode bit, an i32 fuel entry index and three f32 triples. Death and part damage can both send it. One producer passes up, unit world position and a zero vector in order. Other producers vary. On the fuel calculation path a set mode or invalid index selects the group sum. Deferred handling replaces the low index byte with the mode when queuing. Preserve the wire value separately. The formula uses native defaults. Keys ending in K cannot be substituted directly. Units and universal vector roles remain open.

### F04E · Unit death position

2.63.0.54 · Three f32 components supply the death callback position. Subtract surface or water height h from the second component y. Only y − h above 10 can reach the F04D explosion path. Equality and unordered comparisons skip it.

### F050 · Unit bailout handling

2.63.0.54 · No extra payload. Dispatches doBailout when the combined delayed state is false. Aircraft and ground models have distinct implementations and the base slot can return immediately. Sources include B085 timer expiry and one B097 branch. No reason, damage amount or player input is encoded.

### F052 · Weapon slot azimuth and elevation

2.63.0.54 · #1 unit version, #2 unsigned slot index requiring a valid table and index below count. #3 azimuth and #4 elevation are signed 16-bit values in 1/64 degree steps. The caller supplies 0 (diagnostic label Amaranth) outside the payload. Receipt caches both values and sets a timer to 0.5. A set D041 flag for this slot skips cache reload on the verified update path. Actual barrel alignment is not guaranteed.

### F053 · Unit resupply notification request

2.63.0.54 · An envelope discriminator of 255 enters the F054 resupply notification builder. This byte is outside the request payload. Neither an ammunition delta nor successful resupply follows from the request.

### F055 · Mission outcomes by team

2.63.0.54 · Bit one is success for team 1 and bit two is success for team 2. The ordinary path converts a failure input to complementary bits. Another path emits two zeros. The receiver selects by team, so the first bit alone does not identify a local victory.

### F05B · Context object reference used in camera changes

2.63.0.54 · Field 1 is a u16 handle h. One producer path passes through a camera list change from playerCameraFollow. Other entry points exist. After context checks the reader allows only h < 0x1800, groups 0, 1 and 2. Index the shared table with h & 0x7FF. The reader exits before lookup for 0xFFFF, so this value alone cannot clear the reference. Object and permission checks govern the update. Only one path also copies timing state.

### F061 · Gear-related state and three selectors

#1 is the unit version. Each of #2–#4 sets one of two state slots. Under the object-state gate #5 selects 0.0 or 1.0. #6 invokes an update when set and otherwise assigns directly. Decode five individual bits. Field 5 is gear-related. On one path the flight controller clears the control value and sets the event byte used to trigger onGearStateChange. Fields 2–4 select three independent pairs of slots. Their component identities remain open.

### F06A · Mission dialogue and team filter

2.63.0.54 · Fields 1 and 2 are message and speaker as V strings. Field 3 is teamIdx. Zero passes all teams and nonzero requires a local team match. Field 4 is showInGame, default false in the mission action. False still allows mode 1 processing.

### F070 · Weapon slot azimuth and elevation

2.63.0.54 · #1 unit version, #2 unsigned slot index requiring a valid table and index below count. #3 azimuth and #4 elevation are signed 16-bit values in 1/64 degree steps. The caller supplies 1 (diagnostic label Daisy) outside the payload. Receipt caches both values and sets a timer to 0.5. A set D041 flag for this slot skips cache reload on the verified update path. Actual barrel alignment is not guaranteed.

### F071 · In-air rearm request

2.63.0.54 · No extra fields. The sender identifies in-air rearming. Airfield rearming uses F09E. The receiver combines isLimitedAmmo with other local conditions. A request establishes neither completion nor amount.

### F075 · Aircraft service fade trigger

2.63.0.54 · The sender enters service mode 2 and sets a five-second deadline. No additional payload. A local unit gate allows the receiver to write transition parameter 0.5 and set a pending flag. At maximum blackness the callback clears the flag before checking the unit for F076. A timeout can invoke the same service handler directly. Mode reset precedes F077. The unit of 0.5 is unresolved.

### F076 · Logistics action summary trigger

2.63.0.54 · No extra payload. With the unit gate open and local mode 2, separate conditions can emit F033 for repair, F054 for resupply and F0F9 for refueling. A mode reset precedes the F077 summary. Failed entry checks can yield no response.

### F077 · Logistics action mask

2.63.0.54 · Field 1 is a u8. The F076 handler packs three local action flags. After state checks the receiver tests the low three bits independently, allowing combinations. Upper bits remain unresolved. The mask does not establish quantities, duration or the trigger conditions of every sender.

### F078 · Streak unlock reward notification

2.63.0.54 · Fields in order are playerId, unlock lookup key (V text), stage (integer), wp and exp. Each non-text field occupies 32 bits. A failed lookup suppresses this notification. The receiver takes unlockId from the matched entry and adds type 12 to the HUD message. F0D2 shares this layout but interprets field 3 differently.

### F07A · Team mission indicators

2.63.0.54 · Update serial u8, team u8 and nested stream S. The normal body contains 27 little-endian f32 values (864 bits) starting at logical slot 2. Only team 2 uses the second bank. A changed nonzero value also records a change time. Reply with B07B. Preserve unlisted slots as raw values.

### F07C · Shared mission timers

2.63.0.54 · Update serial u8 and nested stream S. Two little-endian f32 second counts (64 bits) fill shared slots 0 and 1. The HUD formats minutes and seconds. Specific objectives for the two timers remain open. Reply with B07D.

### F07E · Aircraft radio speech request

2.63.0.54 · FlightModelWrap__sendSpeakRadio sends one 8-bit argument. The receiver derives an additional condition from unit state. The speech ID table remains unresolved.

### F082 · Unit damage effect parameters

2.63.0.54 · One unitDamage path sends countEffects (signed 32-bit, script default 1), delay (two f32), offset (three f32) and radiusOffset (two f32), in order. doExplosion is a separate local argument. The receiver copies the four fields and requires a positive count to continue generation. The sender time estimate is not another field.

### F08F · Indexed unit transform registration

2.63.0.54 · An aircraft explosion path emits this message. Field 1 is translation and 2 is a quaternion. All zero components select the identity basis. A negative signed index in 3 skips registration. This sender writes 1.0 in 4. Its use is unresolved.

### F092 · Base destroyed

No additional payload. Set bit 0x10 in the base state.

### F094 · Base restored

No additional payload. Clear bit 0x10 in the base state.

### F095 · Base reset

#1 is an 8-bit team number and #2 is the signed 32-bit disableAfter value with unresolved time unit. For a destroyed base the reset path also constructs F094. Reset applies flags = flags & 0xFFD7.

### F096 · Mission waypoint marker removal

2.63.0.54 · The visible=false branch of missionMarkAsWaypoint can remove a matching marker and trigger this notification. The receiver looks up the context object, removes a match and compacts the table. A miss can still queue a callback. No marker name, position or object ID is carried in the additional payload. Other cleanup paths can trigger it.

### F097 · Capture-state reset

The handler clears conqTeam and mpTimeX100, both initialized to zero, and copies state snapshots. These are receiver effects. Do not consume two extra integers.

### F099 · Unit-linked effect batch

2.63.0.54 · Each 225-bit record carries a 32-bit unit table index, 3×f32 position, two i32 effect indices, a one-bit flag and an f32 time value. No byte alignment follows the flag. The effect record stores the flag. Its precise name remains open.

### F09A · Damage model part state delta

2.63.0.54 · Inside the nested stream the magnitude of the first i32 is the unpacked bit count. Positive selects a raw LZ4 block, negative literal bytes. The final three little-endian words encode size and mode, base sequence and current sequence. Reconstruct before parsing parts. Scope history to one object lifetime. A 21-byte example can replace just one byte, without implying a launch or health loss.

### F09B · Part delta baseline acknowledgement

2.63.0.54 · The nested u32 refers to F09A history. Reply with the new sequence after storing it, the latest stored sequence for stale input, or zero for a missing base. A nonzero reply updates the baseline index only on a matching history slot.

### F09C · Weapon inventory count adjustment

2.63.0.54 · The fields are a 64-bit economy state match key, two ordered lookup strings and an i32 count change. Strings use a low-group-first 7/7/2-bit variable byte length, excluding the trailing null. A key mismatch or failed lookup skips the update.

### F09E · Airfield rearm request

2.63.0.54 · The sender identifies an airfield rearm request. It carries no ammo count and does not establish completion.

### F0A0 · Single-shot request for a ground weapon group

2.63.0.54 · CmdSingleShot resolves a weapon slot to its configured i32 trigger before transmission. The receiver requests a shot from each non-null group member. Equivalent to the F01A traversal with selector −1, without a second wire field. Values above 18 occur. Do not assume a direct row in the configuration name table or count projectiles from requests.

### F0A1 · Weapon reload schedule update

#1 is an i8 trigger group. #2 is a 32-bit reload time value used for scheduling and cancellation. For a valid index, store the time and increment the counter before continuing only if it exceeds a second time in the same group in signed comparison. F09F can reset this time to −1.

### F0A5 · Artillery target coordinates

#1 contains three f32 coordinates. A missing related object or zero superArtilleryCount ends this path early. F0A6 can contain perturbed coordinates. A gated branch sets nextUseArtilleryTime to f32(clock + interval), adding in double precision. A related superArtilleryCount is decremented only if nonzero. Neither clock nor count is #1.

### F0A6 · Artillery strike at a designated location

2.63.0.54 · Target center (3×f32), a 32-bit shot generation seed, start time (f32) and a 64-bit lookup key. One adjustment branch uses local randomness to place strike centers on a horizontal disk at the original height. The seed also feeds projectile generation. The message alone does not determine all impacts.

### F0A7 · Single-entry attack target reset

2.63.0.54 · Shares the F0C7 u16 handle codec. Under the active-object gate a non-null reference replaces the list with one element. The table is shared with the attack_target action. A null reference skips the update and cannot clear the list. Replacement alone does not establish firing.

### F0AB · Damaged visual model node updates

2.63.0.54 · The object accumulates records before copying the used bits into the message. Read to the compressed bit length with no per-item alignment. Skip out-of-range indices and model mappings of 65535. An active node bit can be cleared before setVisualNodeState. An effect path scales the rotated direction by the scalar, with zero allowing a configured fallback. No decoration-only restriction is established.

### F0B2 · Debug line drawing

2.63.0.54 · Fields 1 and 2 are 3D endpoints p0 and p1. Fields 3–6 carry color bytes and 7 a 32-bit display parameter. drawDebugSphere gates the scouting path. Other paths also draw lines. The line does not establish successful scouting.

### F0B3 · Debug sphere drawing

2.63.0.54 · Field 1 is the center, 2 the f32 radius, 3–7 five separate bytes and 8 a 32-bit display parameter. Shares the scouting debug switch with F0B2.

### F0B6 · Cutscene timer completion and flight camera update

2.63.0.54 · A positive cutscene timer is decremented by a local time step. Crossing zero can emit the message. Additional conditions can trigger it earlier. Receipt enters the flight camera list update path. No duration or camera ID was observed.

### F0B8 · Area effect reconstruction batch

2.63.0.54 · Each 160-bit record contains a 3×f32 position, an i32 effect index and a uniform scale s (f32). All three must be read successfully. The scale fills the diagonal of the three basis vectors and the position provides translation.

### F0BB · Damage model event request (unused in this dispatch)

2.63.0.54 · This entry only reports UNIT_REQUEST_DAMAGE_MODEL_EVENTS is unused. Its payload length remains open. F0BC does not establish a required preceding request.

### F0BC · Damage model event data

2.63.0.54 · Field 1 is a 16-bit object reference and field 2 a nested event stream. The receiver decodes events first. Reference-dependent processing requires successful decoding and a resolved object. The reference is distinct from a full UID.

### F0BD · Absolute weapon ammunition count update

2.63.0.54 · Mask field 1 is the weapon slot (u8), 2 the ammunition entry index within that slot (u8), and 3 the 32-bit count. The indexed path bounds-checks the slot and entry before overwriting the count. Another weapon implementation delegates the count to the weapon without reading the entry index. A separate local gate controls onBulletsAmountChanged. This notification alone does not prove replenishment. An extra sender-side flag is outside these three wire fields.

### F0BF · Race record increment

#1 is a u8 record index, #2 a u16 range selector and #3 an f32 increment. One accepted path computes f32(record value + #3). Skip the call for a missing object or a finite negative #3. Units unresolved. Shares the race record domain with F0EF but updates different members.

### F0C0 · Personal mission result

Both fields are one bit. After mode and mission checks, add one to #2 to obtain the result argument. #1 selects the MissionResult notification when true or the personal-result path with MISSION_FAIL_OR_SUCCESS_PERSONAL when false.

### F0C4 · Request a kill streak reward

#1 is an 8-bit reward index. The handler obtains the player and availability list separately. Disabled rewards or an invalid index cause rejection. A request does not establish activation.

### F0C7 · Clear a pending rope connection reference

2.63.0.54 · Resolve the u16 reference through the object table. The receiver belongs to the connection type created by B0C6. A matching pending slot causes a state flag to be set, the slot to clear and the corresponding record flag to reset. This does not establish destruction of the entire rope.

### F0C8 · Order item request and rejection reply

2.63.0.54 · Field 1 is an order item string. The envelope supplies the player. The sender skips empty input. Receipt substitutes an empty string for a null pointer. This handling branch constructs F0C9 with result 1 for the player. Other paths need not reject the order.

### F0C9 · Order request response

#1 is an 8-bit response code. OrderManager reports zero as accepted and nonzero as rejected. Specific rejection reasons remain unresolved.

### F0CA · Prepare to assist repair

2.63.0.54 · Field 1 references the unit receiving help (repairAssistee). The wire value is u16 with 0xffff for a null pointer. The receiver resolves the object first. Do not use the wire number directly as a script EID. Field 2 is a desired state. After eligibility checks it is compared with the current Boolean state of repairAssistee. A change starts a nonpositive timer at the configured duration. A match cancels a positive timer to −1. The timer is prepareRepairAssisteeTime. Execution is not guaranteed.

### F0CB · Damage model snapshot

2.63.0.54 · Shares the damage model writer and application function with F13B. Read a unit version, optional meta-parts and offender, then regular parts as in F13B. No F09A delta wrapper. A common layout does not establish a referee recipient.

### F0CC · Unit view directions and reference state

2.63.0.54 · #1 supplies four rotation components for the view direction. When #6 is set, the receiver resolves #7 and attempts a fallback on failure. A clear flag skips both lookups. #7 is distinct from #4. A separate consumer uses the direction and relative offset in object filtering. One branch adds #2 to a reference vector and subtracts unit position, normalizes #3 as a direction, sign-extends #4 as i16 and clamps finite #5 to [0.01,100]. The scalar shares a destination with F07F but the bounds differ. A later view-direction update writes the shared scalar s as u16 using `q = trunc(f32(clamp(s,0.01,100) * f32(655.35)))`. This does not establish the wire width of #5 or any field-of-view unit.

### F0CF · Recovery state and per-slot geometry update

2.63.0.54 · Read a u8 slot, a point of three f32 values, a transform bit and a history-update bit. Reject out-of-range slots. The history bit saves the previous geometry and resets an accumulator. Transform bit 0 selects the geometry solver and 1 selects the direction transform. Both regular refreshes and recovery transitions can send this message. The local timeToRestore countdown is not on the wire.

### F0D2 · Order winner result

2.63.0.54 · Fields in order are player (i32), orderId (V text), param (f32 score), wp and exp (32 bits each). The on_order_result_received script indexes its winner cache by the active order identifier. Preserve the transmitted orderId separately.

### F0D5 · Gunner and ship CIWS modes

2.63.0.54 · #1 is a 32-bit mode and #2 selects the branch. The regular gunner path clears #2 and the receiver uses the low byte of #1 for the gunner mode. ID_SHIP_TOGGLE_CIWS sends (4,1). The receiver checks the close-in weapon system separately and updates a distinct mode. A value of 4 alone does not identify the branch.

### F0D6 · Ground weapon start fire with a travel limit

2.63.0.54 · Field 1 is trigger u8. Field 2 packs triggerGroup in the high nibble and the requested ammunition set index in the low nibble. Ammunition selection checks trigger and triggerGroup. The active set can lag the request. Field 3 is a u16 travel limit in metres converted directly to f32.Matching guns forward the limit to new projectiles. Trigger matching and ammunition selection have separate checks. Neither implies a hit. This limit is separate from the F0F0 fuse setting.

### F0D7 · Hit position indicator and two-object branch

2.63.0.54 · One producer adds the three components returned by the native unit__invulnerabilityOffset lookup to a unit vector component by component and writes three f32 values in #1. This does not establish a protection toggle. Field 4 selects the indicator jitter range. Field 5 is passed as f32. When field 8 is 7, fields 9 and 10 resolve two objects. The first must pass validity checks. The second may be null. Other types pass the point to the marker handler.

### F0D8 · Map cell scalar enqueue

2.63.0.54 · After entry checks, skip a matching local discriminator in field 3. Project x and z of field 1 onto the map and enqueue the float in 2 with the cell. Missing map parameters or a zero step select the origin cell. Formula assumes finite values in conversion range. Scalar unit and discriminator enum remain open.

### F0DD · Ground vehicle trigger selection request

2.63.0.54 · Signed 32-bit request. Only −1 through 23 reach the type handler. In the verified ground implementation −1 clears the selection. Other values are evaluated against the weapon collection and existing selection. currentTriggerNo starts at −1 and is written on change. Some model implementations return immediately.

### F0E0 · Select crew healing part and update healing time

No additional payload. After object checks and a matching record, healingCrewPart receives the selected 16-bit part ID, initially 0xFFFF. timeToHealingCrew starts at −1. Base b comes from an indexed table or a fallback. Coefficients u and v share a part row and m comes from the healing object. The formula applies only for b above f32(4e−19). Time unit unresolved.

### F0E1 · Driver and gunner replacement timer request

2.63.0.54 · One request bit. After unit and crew checks, zero sets both driver and gunner timers to −1. One selects a timer by slot state and may leave both unchanged. A and B below are raw status bytes. A local multiplier and crew parameters determine the value. No role number or duration is transmitted.

### F0E2 · Ground vehicle repair request

2.63.0.54 · The two bits are start and withMedkit. The receiver also logs a unit identifier and isBurn, both read from the local unit. Unit state checks can block the request.

### F0E3 · Unit version gated state update

2.63.0.54 · Custom order is unit version u8, state scalar f32, 32-bit match key and nested stream S. For each linked record compare the key before checking its unit version. Mismatches take a diagnostic path. Application stores both version and scalar. Scalar units, native key name and inner layout remain open.

### F0E6 · Tank local impulse and application point

2.63.0.54 · Two f32 triples. The tank implementation takes local impulse J and local application point p. R contains the vehicle basis columns and t is its position. The rotated impulse enters the queue unchanged. The world point undergoes further geometry processing. The same queue is populated by tank.add_impulse. Missing configuration, ten queued items or a degenerate basis can prevent insertion. The base no-op has no effect. An explosion source is not required by the layout.

### F0E7 · Ground model kill effect and spatial clipping

2.63.0.54 · Read three successive 96-bit groups. Field 1 is a point P. Field 2 is copied into an event. This handler leaves field 3 unused. When state checks pass and the effect is inactive, the handler can invoke doKillEffect and set a threshold. Let d be the projection of P minus object position onto a local axis and s = sign(d). This path stores (s, 0, 0, −d·s). For finite coordinates the effect test is s·x − d·s > 0, where x is the tested local component. Zero d fails the test. An active effect skips repeated setup.

### F0ED · Local item pickup notification

2.63.0.54 · A u32 scene table index resolves an object that supplies the configuration group. Two i8 fields select its entry and subentry. Invalid outer or entry indices stop processing. An out-of-range subentry uses a fallback descriptor. The receiver can emit onPickupItem with locally sourced hint, reconnaissance radius and duration.

### F0EF · Race range record sequence

#1 is a u8 record index. #2 is a nested bitstream read in 16-bit increments. Successful reads sign-extend i16 to i32. The receiving object supplies the loop bound. 2.63.0.54 · After a successful −1, fill remaining positions with −1 without further reads. A failed read skips the current position. The record selection domain is shared with F0BF. raceRangeEnable can generate the sequence via setRangeEnabled. Entries cannot be treated as simple enable flags.

### F0F0 · Time fuse distance setting

2.63.0.54 · Field 1 is an f32 distance in metres. For each eligible weapon the current ammunition supplies timeFuseDistanceError (default −1) and timeFuseDistanceOffset (default 0). Negative steps skip the weapon. Zero applies the offset alone. Positive steps use truncation toward zero after adding the offset and half a step and dividing. One PGZ 625 configuration has step 5 and offset −15, so 1003 yields 990. Storage and change notification are separate.

### F0F6 · Scouting preset and outcome

2.63.0.54 · Bit one comes from the scouting preset onlyBinocularUse, default false. It does not report actual binocular use. Bit two is set on success and clear on the verified marker visibility failure path. The first selects a counter. Success with a valid pending reference leads to a unit distance calculation. Other failures can exit earlier.

### F0FA · Conditional rewrite of the refueling summary flag

2.63.0.54 · No extra payload. A local flag must already equal one, with additional checks. The handler writes one again. The same flag contributes to the F0F9 condition and F077 bit 2. This path cannot switch zero to one or establish a fuel increment.

### F0FB · Ship single-shot request with turret grouping

2.63.0.54 · The bit comes from the ship option USEROPT_SINGLE_SHOT_BY_TURRET (singleShotByTurret). After state checks and weapon selection, the receiver can issue F01A. A set bit requests the selected trigger group and a clear bit specifies a member. No target, ammunition type or actual shot count is encoded.

### F0FD · Alternate rate of fire

2.63.0.54 · Field 1 requests isAlternativeShotFreq. Only matching weapons with positive alternativeShotFreq enter the switch. The configuration defaults here for shotFreq, alternativeShotFreq and bulletsCluster are 100, −1 and 0. After a frequency change is accepted the interval is in seconds. For cannon2a42 the values 9.1, 5 and 1 give about 0.110 and 0.200 seconds.

### F0FF · Ship steam effect state

2.63.0.54 · Field 1 is a 32-bit state index. The receiver stores it in the ship steam state. The effect path reads intense, amount and color from shipSteamTypes. The identified send path writes 2. Construction and reset use 4. The table follows configuration order. Independent transmission of every entry is unconfirmed.

### F100 · Separate engine controls

#1 is a bit copied to the control cache. A change updates isSeparatedEnginesControl. The bit does not select a particular engine.

### F101 · Prepare to request repair help

2.63.0.54 · Field 1 references the unit providing help (repairAssistant). The wire value is u16 with 0xffff for a null pointer. The receiver resolves the object first. Do not use the wire number directly as a script EID. Field 2 is a desired state. After eligibility checks it is compared with the current Boolean state of isNeedRepairHelp. A change starts a nonpositive timer at the configured duration. A match cancels a positive timer to −1. The timer is prepareRepairAssistantTime. Execution is not guaranteed.

### F102 · Shot statistics text and associated position

2.63.0.54 · Sender evidence. A three-component position precedes V text. A producer formats shot count, remaining shots and time left in a burst. It can also format a shorter group label. Four bytes and two 32-bit values follow with unresolved roles. Numbers inside the text are not separate binary fields. Receiver behavior remains unresolved.

### F103 · Console command text

2.63.0.54 · The sole field is a T string. The receiver checks local console settings and skips consumption when disabled. A null pointer maps to an empty string. The shared string codec with F0C8 does not imply an order item. Replay tools should retain this as inert text.

### F104 · Hit damage text report

2.63.0.54 · FlightModelWrap supplies a unit reference, signed part name index, severity and source. The receiver resets the notification timer before trying to display the report. Localization, display gates and variant selection affect the text. The sentence is not transmitted.

### F108 · IR projector switch

#1 requests irProjectorEnabled in one bit, initially false. Unit and availability checks apply. Unchanged values skip notification. One sender inverts the old value, while the receiver assigns the transmitted value.

### F10A · Night vision mode change

2.63.0.54 · Two i32 values hold the requested and previous mode indices. −1 turns the mode off. Updating curNightVisionMode requires range and availability checks with a separate off path. Slot flags then use range checks alone, so even a rejected selection can mark a slot. Equal valid indices end at 1.

### F10C · Visual torpedo reconstruction

2.63.0.54 · Each entry contains a 32-bit duplicate lookup index, a second 32-bit state value, a length-prefixed name, two f32 state values, a 3×f32 position and an f32 heading in radians. Name length is a low-group-first 7/7/2-bit variable byte count. An existing object suppresses creation. Units of the other state values remain open.

### F10F · Mission-scoped target designation request

2.63.0.54 · The sender supplies three f32 components. The mission setting hasTeamDesignation selects scope. When enabled, the handler compares teams. Otherwise it applies a nonzero matching group ID check. The vector contains no team ID.

### F111 · Mission result notification

No additional payload. With mode value 7, a nonzero mission state and other guards met, the handler calls the MissionResult notification path with constant 4. The HUD onMissionResult consumes resultNum. Do not read 4 from the stream.

### F112 · Activate speed booster

No additional payload. Start only when speedBoosterActivated is false and speedBoosterCount is nonzero. Record speedBoosterStartTime, consume one charge and load speedBoosterTime from the object duration.

### F113 · Request turret aim direction by player slot

2.63.0.54 · No extra fields. The envelope supplies a player slot. Subject to slot and unit checks, a handler can normalize a position difference and emit F114. A response is conditional.

### F114 · Turret aim direction update

2.63.0.54 · Three f32 components x, y and z yield the yaw and pitch checked by turret_aim::getAimAngles(). A direction does not determine range. Aim angles do not establish the current mechanical orientation.

### F115 · Race countdown reset

2.63.0.54 · No extra fields. With a race context, reset a local f32 countdown to 5. Updates subtract the time step and clamp at zero. The specific race rule remains open.

### F116 · Mission success or failure

#1 is a 32-bit input. This handler maps only 2 to MISSION_STATUS_SUCCESS and all other inputs to MISSION_STATUS_FAIL. A direct enum cast would be incorrect. Skip the update if unchanged.

### F118 · Part depletion notification

2.63.0.54 · One producer requires a nonzero old part value and a nonpositive remainder after damage, with additional send gates. Carries the unit reference and part name index. The shared F104 notification routine receives zero for severity and source without consuming those bytes. Part depletion does not establish vehicle destruction.

### F119 · Raise or lower optics

2.63.0.54 · Field 1 is the desired state. This sender requires a nonnegative device index and negates the current state. An eligible receiver assigns isOpticRaised directly. Repeated equal values do not invert it.

### F11A · Grouped replay projectile state

2.63.0.54 · Three sections in order, rockets, bombs and torpedoes. Each starts with a u8 count followed by that many entries, including a zero count for an empty section. Entries begin with two flags, a u32 entity handle and a position width bit. Flag two ends the entry after position when set. Otherwise a variable tail follows. The handle uses a 22-bit slot above a 10-bit generation check. No fixed stride applies to the variable tail. The dynamic tail starts with a variable time code, orientation triple, two three-axis groups, optional angle and four-slot time mask. For flagA zero the final length counts only nested payload bits. For flagA one, resolve resyncSaclosGuidanceParams first. When disabled even the presence bit is absent. When enabled and present, read the SACLOS correction parameters. This does not identify a specific weapon.

### F11E · Support unit activation and initial transform

2.63.0.54 · Support aircraft and unmanned ground vehicle start actions can share this message. A verified constructor sets #1=0, #2 to a 32-bit slot selector, #3=−1 and #4=0. Fields #5 and #6 are one bit each. Field #7 holds twelve f32 values. Nonzero #4 selects another handler. With #4 zero and object checks satisfied, #5 can select insertion or removal of a type-4 record. On the regular path #6 combines with activation for a control switch and feeds F129 field 4. Field 2 indexes support slots. Field 3 indexes catapults, with negative values bypassing the catapult check. No shortcut ID is encoded.

### F11F · Stealth state request

2.63.0.54 · Field 1 requests stealthEnabled. After the unit gate, a positive timer or an unchanged state blocks switching. Enabling also requires positive stealthCharge. Disabling has no charge requirement. This request does not establish visibility to other players.

### F120 · Friendly fire warning hint

2.63.0.54 · No separate payload. Triggers the friendly fire HUD warning with a five-second script lifetime. No damage amount, victim or penalty field is carried.

### F121 · Active protection entry and world position

2.63.0.54 · A signed 32-bit index and an f32 world point. Both the send path and the local path use the same protection entry and point. The receiver reaches that same handler. An effect path builds a direction from the unit to the point. Entry access has its own bounds check. The index belongs to the unit’s active protection array and does not identify the incoming projectile.

### F122 · Terrain deformation cell update

2.63.0.54 · A leading u8 of zero selects a raw body. Otherwise read compressed and original byte counts (unsigned low-group-first varints, each below 1 MiB) followed by Zstd data. This sender compresses bodies of at least 256 bytes. A varint group count precedes groups of little-endian u16 patch number, u8 deformation q, varint cell count and unsigned varint cell deltas. Restart accumulation at zero per group. Out-of-grid patches are skipped on application.

### F123 · Terrain modification patch runs

2.63.0.54 · The first inner byte selects raw data for zero. Otherwise two compressed u32 byte counts give compressed then original size, followed by Zstandard data. Both sizes must be below 1 MiB. The sender compresses above 255 bytes. A patch resets the base. Deltas are relative to the previous run start. The bit length includes its own word and excludes the patch number. Runs can be deferred until terrain is ready.

### F124 · Requested dozer blade state

2.63.0.54 · ID_GM_TERRAFORM_TOGGLE sends the inverse of the current Boolean state. Bit #1 requests shovelOn when set and shovelOff when clear. The receiver checks availability, a change of state and cooldown expiry. Repeating the same value does not toggle the blade again.

### F125 · Ground weapon lock request

2.63.0.54 · CmdLockOn. A request bit followed immediately by a signed 32-bit weapon trigger. Map the trigger to a local seeker slot. For valid slots 0..7, set pending input opposite to the applied input only when the request differs from the positive-state test. Positive includes preparation states. This is no proof of tracking and carries no target reference. F125 and F126 share a handler.

### F126 · Ground weapon lock request

2.63.0.54 · CmdLockOn. A request bit followed immediately by a signed 32-bit weapon trigger. Map the trigger to a local seeker slot. For valid slots 0..7, set pending input opposite to the applied input only when the request differs from the positive-state test. Positive includes preparation states. This is no proof of tracking and carries no target reference. F125 and F126 share a handler.

### F127 · Prepare to assist extinguishing

2.63.0.54 · Field 1 references the unit receiving help (extinguishAssistee). The wire value is u16 with 0xffff for a null pointer. The receiver resolves the object first. Do not use the wire number directly as a script EID. Field 2 is a desired state. After eligibility checks it is compared with the current Boolean state of extinguishAssistee. A change starts a nonpositive timer at the configured duration. A match cancels a positive timer to −1. The timer is prepareExtinguishAssistantTime. Execution is not guaranteed.The timer name contains Assistant even though the reference is to the Assistee.

### F128 · Request extinguishing help

2.63.0.54 · Field 1 references the unit providing help (extinguishAssistant). The wire value is u16 with 0xffff for a null pointer. The receiver resolves the object first. Do not use the wire number directly as a script EID. This sender negates isNeedExtinguishHelp. After eligibility checks the receiver assigns field 2 to that property. A repeated value does not toggle it again.

### F129 · Support unit activation state and catapult

2.63.0.54 · Activation bit, i32 support slot, i32 catapult, switch request bit and f32 support object value. The regular F11E path forwards fields 1, 2, 3 and 6. A negative catapult skips indexed catapult handling. On activation the receiver sets a slot cooldown and separately copies field five under object gates. Its unit is unknown. It is not the slot cooldown input.

### F12A · Sight distance setting

#1 is f32 sightDistance, initially 0. The receiver checks unit state and rejects NaN and unchanged values. See the producer threshold below. Physical units are unresolved.

### F12F · Terrain comparison position and two elevation grids

2.63.0.54 · The 99-byte inner prefix holds unit position 3×f32, transform 12×f32, width and height 2×i32, minLevel, minDigLevel and maxLevel as f32, an unnamed 32-bit word, zero-altitude code u8, minimum dig altitude f32, grid center 2×i32, radius and interval u8 each. Floor the scaled and offset unit x and z to obtain the center. Both grids vary the second coordinate fastest. Only the first uses interval. Size from transmitted values.

### F130 · Countermeasure trigger and smoke feedback

2.63.0.54 · The native ID_SUBMARINE_ACOUSTIC_COUNTERMEASURES action can submit this empty message. One conditional branch after submission invokes local startSmoke feedback. The receiver independently checks the object and handles its associated collection. No field selects a countermeasure type or proves visible smoke was produced. ID_SUBMARINE_ACOUSTIC_DECOY uses F154.

### F131 · Current action bar selection

2.63.0.54 · Field 1 is an i32. selectActionBarAction converts shortcut strings using the table below with −1 for no match. This send path checks vehicle eligibility and a changed selection. The receiver directly replaces the current selection. Selection does not imply firing. Other sources may use additional values.

### F132 · Shot failed while active protection was working

2.63.0.54 · No separate payload. After active protection processing the sender attempts to resolve a notification recipient. The receiver triggers a HUD event with a three-second hint lifetime. This gives no interception position or guarantee of a paired F121.

### F134 · Support aircraft change request slot

2.63.0.54 · ID_SUPPORT_PLANE_CHANGE compares the current identifier with four slots in order. Field #1 carries the first matching zero-based slot in 32 bits. This path skips submission if no slot matches. Receipt also checks object identity, slot count and the candidate list. The slot alone does not identify a new aircraft.

### F139 · Ship primary and secondary trigger coupling

#1 assigns arePriSecTriggersCombined, initially false. Notify and store only on change. This flag describes coupling and does not establish firing.

### F13B · Replay damage model part snapshot

2.63.0.54 · DamageableVisualModel. Read a u8 unit version tag and a one-bit meta-part gate. If set, read an i16 meta-part count and a u16 offender UID. Each entry has a presence bit and a u16 if present, otherwise 65535. A changed UID other than 65535 enters offender processing. Always read an i16 regular part count. A zero flag restores (65535,0), a one introduces a four-bit state and two auxiliary bits. Use nonnegative counts without realignment. A high-nibble tag mismatch skips corresponding part writes. Auxiliary enum names remain open.

### F13D · Ground vehicle wreck separation seed

2.63.0.54 · Field 1 carries a 32-bit seed from the kill effect into wreck processing. Preparation wraps the state to 32 bits. The first draw below lies in [0,1). The seed alone does not specify the part list.

### F13E · Aircraft hit trail effect

2.63.0.54 · Field 1 selects the effect, field 2 carries a part-related index sign-extended from 16 to 32 bits, field 3 is duration in seconds and field 4 is a local 3D point. The regular queue subtracts frame time and transforms the point to world space using the object affine transform. The visual distinction is unresolved. A deferred path does not preserve the selector separately.

### F140 · Unit control association release and target selection

2.63.0.54 · #1 selects the branch and #2 occupies 32 bits. On the verified start shortcut path, object conditions select F11E or F140. The F140 path sends (0,−1) to clear the control manager association. A different sender path uses (1,target index) for a receiver object-table lookup. This index is distinct from the support slot in F134. A request does not prove control was granted.

### F141 · UAV target designation point request

2.63.0.54 · A handle and a 3D point. When the corresponding entry exists, the receiver checks uavTargetDesignationCooldownTime. It uses uavTargetIndRandomRange for horizontal jitter. An accepted point can generate a type 0 F142. The handle need not identify the marked target.

### F142 · Timed HUD and tactical map marker

2.63.0.54 · A 3D point, a 32-bit identifier and a type bit populate a timed record. The tactical map reads x/z and the HUD projects the 3D point. The bit selects display resources. F141 widens a source byte into the identifier and sets type 0. An independent type 1 producer precludes attributing every marker to a UAV.

### F143 · Benchmark mode setting

2.63.0.54 · Mission action missionSetBenchmarkMode reads value and sends one bit. The receiver replaces the forceBenchmark setting. This is not a benchmark score.

### F144 · Unit hit direction and effect mask

2.63.0.54 · The first three bytes encode a direction. The fourth accumulates effects. Bits 0x01 and 0x02 arise on two effective-hit paths, 0x04 on crew hits and 0x08 on heavy vehicle part damage effects. A ground vehicle consumer also checks 0x20. Zero and combined masks are possible. Direction contains neither range nor damage magnitude.

### F148 · Mission music event selection

2.63.0.54 · Field 1 is evName (V text) from the missionForceMusic action. It carries an event name without audio. F03B uses the same string codec. The message ID selects the consumer.

### F14B · Damage model entry state and effect selection

2.63.0.54 · Fields 1–3 are selector bits. Fields 4 and 5 are 32-bit outer object and inner entry indices in the receiver’s damage model. Field 6 carries ref16 followed by aux32 for a conditional explosion descriptor. An eligible entry can start effects and clear a related flag. The message alone establishes neither an explosion nor a kill.

### F14C · Ship part damage effect control

2.63.0.54 · The setOnFire branch of unitDamage can send through the ship part damage effect handler. There is also a cleanup path. Field 1 is a u8 entry identifier matched against active entries. Fields 3, 4 and 5 are single bits. Either field 4 or 5 invokes cleanup and deactivates the entry. Field 3 sets a separate flag. Receipt does not necessarily mean ignition.

### F14D · Periscope enable request

After object checks, isPeriscopeEnabled = bool(#1) AND periscopeCanBeEnabled. Both start false. shipPeriscopeCanBeEnabledUpdate supplies the permission to the HUD and does not establish activation.

### F14F · Strategy order node insertion with slot

2.63.0.54 · Nonnegative slot branch of nodeInsert. #1 slot, #2 flag, #3 order code, #4 extra parameter, #5 position vector, #6 node parameter, #7 sequence. For a valid slot the second component comes from the slot record. This path clears the flag and uses the sequence before increment. See the order mapping below.

### F150 · Strategy order node cleanup with slot

2.63.0.54 · Nonnegative slot branch. #1 slot, #2 flag, #3 node parameter. nodeEdit calls the cleanup function after the insertion function with the flag clear. Cleanup alone does not identify an edit.

### F151 · Firework use event

2.63.0.54 · No extra payload. The receiver selects a context object and checks its collection count. A positive count can trigger F152 on a path with a used_firework diagnostic. No firework quantity or position is transmitted. Receipt alone does not establish a visible effect.

### F152 · Firework sequence follow-up

2.63.0.54 · The positive-count branch of F151 invokes this sender. No extra payload. The receiver computes geometry from local data. This packet provides no coordinates and does not prove a visible effect.

### F154 · Shared submarine acoustic decoy and ship IRCM trigger

2.63.0.54 · Both ID_SUBMARINE_ACOUSTIC_DECOY and ID_IRCM_SWITCH_SHIP can submit this empty message. Both paths require a positive available count in the associated collection. The receiver selects a collection by object state and checks the count again. No action ID is carried. The message alone cannot distinguish the two inputs or confirm decoy creation or effective countermeasures.

### F155 · Strategy order queue snapshot for a slot

2.63.0.54 · Field 1 is a 32-bit slot and field 2 carries the order queue. Both F14F insertion and F150 cleanup can trigger a snapshot. The identified producer looks for a matching object among four associated slots. The receiver checks the back-reference, slot bound and ownership. The slot is local to the owner.

### F156 · Unit damage visual state and offender reference

2.63.0.54 · Mask 0x02 selects one nested stream. A complete nonempty record starts with a u8 group, one branch bit and a 16-bit count. The selector controls an extension before the mandatory common table. Flag a missing selector as truncated even though the native path can fall through to the zero branch. Damage visual updates can produce this stream. Branch 1 can also supply an offender to the owning unit. The reference alone does not establish kill credit.

### F15B · Ship electronic warfare state update

The gated branch sets isElectronicWarfareActive = true and isCapturedByAsm = false. Both start false. These effects consume no extra payload bits and do not prove successful interference.

### F15D · Fuse mode index

Sign-extend #1 as i8 and accept 0 through 3. fuseModeIndex starts at 0. Skip unchanged values and cases lacking the required objects. The ship HUD uses shipFuseModeUpdate to update shipState.fuseMode. Individual mode names remain open.

### F15F · Projectile hit and explosion replay snapshot

2.63.0.54 · The full mask carries a u16 handle, a nested stream and another u16 handle. The handler can emit D0FE. This producer uses snapshot version 10. Both references may resolve to null. The receiver can supplement identity data and re-encode the stream. Failed gates suppress D0FE. Both projectile impact and explosion processing can populate the pending record. This path requires a nonzero record key matching the callback key and clears it after the handler returns. The snapshot alone gives neither a kill count nor a damage amount.

### F160 · Ship electronic warfare · mark a projectile for suppression

2.63.0.54 · A u32 projectile object index. The receiving ship needs an electronic warfare interface and an active isElectronicWarfareActive flag. After object resolution and reference, unit attribute, type and range checks, the receiver sets a projectile flag to one. Other state synchronization paths can also write it. F15B updates ship state and F160 identifies the affected object. Lock loss or destruction cannot be inferred from this message alone.

### F161 · Set rearm group flags

2.63.0.54 · After a unit state check the receiver sets all 29 group flags to one. The group count is local. No array of flags travels on the wire.

### F162 · Ship hit feedback · ricochet or non-penetration

2.63.0.54 · One HUD feedback bit. Zero selects non-penetration (dmg_msg/ship_nonpenetration) and one selects ricochet (dmg_msg/ship_ricochet). The receiver supplies the unit and position. An existing unit group accepts a new entry only when the elapsed time since its last entry strictly exceeds the configured interval. State and display checks still apply. Either value can trigger hint:enemy_armored.

### F163 · Press-to-rearm hint visibility

2.63.0.54 · One flag bit updates a local byte after unit checks. On change the HUD passes it as isVisible to hint:press_to_rearm. It carries no group index and does not establish that rearming has finished.

### F164 · Strategy order node insertion without slot prefix

2.63.0.54 · Negative slot branch of nodeInsert. #1 flag, #2 order code, #3 position vector, #4 node parameter, #5 sequence. This path clears the flag and uses the sequence before increment. See the order mapping below.

### F165 · Strategy order node cleanup without slot prefix

2.63.0.54 · Negative slot branch. #1 flag, #2 node parameter. nodeEdit calls the cleanup function after the insertion function with the flag clear. Cleanup alone does not identify an edit.

### F166 · Ship navigation target list

2.63.0.54 · Field 1 contains a nested stream with a one-bit update flag and a u8 count. Each entry has a u8 type and a signed 16-bit identifier. Only type 0 adds three f32 values. The context selects the object receiving the list. A set flag and nonempty list feed the first vector slot to destination resolution. Do not read coordinates or F155 object references for other types.

### F167 · Strategy mode ship action state

2.63.0.54 · The guiStrategyMode closeStrategyMode path emits #1=0 and launchShip emits #1=1. The receiver forwards the bit after object checks. These paths do not establish a universal strategy UI toggle.

### F168 · Deactivate smoke screen

No additional payload. smokeScreenActived starts false. A gated F130 path sets it. F168 clears it without notifying again if already false. F030 can also clear it on respawn.

### F169 · Ground model crew-hit and update gate

2.63.0.54 · Field 1 is one bit. The writer encodes true when the input byte equals 1. The object starts at 1 and a successful read replaces the flag. One update path requires a nonzero flag, global mode byte 1 and a false preceding state check. The crew-hit path also uses this flag in a count adjustment. The native setting name is unresolved.

### F16A · Camera sightline world point and HUD projection

2.63.0.54 · #1 is an independent f32 camera scalar initialized to 10. The verified sender sets the single bit #2. The HUD requires this bit and adds a local offset to the Y component of #3 before projection. #3 is a world point. Rendering uses a separate selector and subtracts the world-space hook position before normalization on the point path. This does not establish a weapon lock.

### F16C · Alternative tank control mode

#1 assigns isEnableAlternativeTankControl. Its constructor initializes it to true. An equal value skips the write. The initializer does not identify the user preference.

### F16D · Ship counter-thrust control and reset

2.63.0.54 · Field 1 is f32. The identified ship producer takes the opposite sign of projected longitudinal speed. A separate path resets it. The receiver rejects NaN. Infinities pass that check. Under local control conditions the updated value feeds ship_main_engine, ship_port_engine, ship_star_engine and submarine_main_engine. This is a control value, not measured RPM.

### F16E · Torpedo sight flag and two-component state

2.63.0.54 · Field 1 is a one-bit flag. Field 2 contains two consecutive f32 values. Three update paths copy the pair from the crosshair / torpedoSight object when enabled. Disabling can leave the previous pair intact. The receiver skips the entire update if either component is NaN. Infinities pass this check. The pair copies the x and z outputs of a direction calculation. The exact coordinate frame remains open.

### F16F · Rearm control flag

2.63.0.54 · The sender checks rearm group timing. After a unit state gate the receiver sets a separate flag to one. Cancellation and completion remain unconfirmed.

### F170 · Reload group schedule reset

2.63.0.54 · The first field is a signed 8-bit group index. The sender restores loop index 0 through 28 from the stack. For an accepted index, replace the schedule value A written by F0A1 with the group comparison value B and clear flag C set by F161. This does not establish ammunition count or successful reloading.

### F172 · Target reference relay

2.63.0.54 · #1 is a 16-bit object reference with 0xFFFF for null. The receiver updates a reference and conditionally forwards that object to setNewTarget. One path can produce F07F. This does not establish radar lock.

### F173 · Depth charge explosion depth setting

#1 is f32 dcExplosionDepth, initialized to −1. The receiver rejects NaN and stores changed values directly. One adjustment path steps by 5 and wraps between the bounds. Depth units remain open.

### F174 · Seeker deactivation by trigger category

2.63.0.54 · Field #1 is a u32 trigger category. Values 0, 1, 4, 7, 8 and 9 correspond to machine guns, cannons, bombs, air-to-ground missiles, air-to-air missiles and guided bombs respectively. This path skips other values. Only groups with valid mapped seekers are processed. An accepted category does not guarantee a seeker exists. Relay preserves the original value.

### F175 · Seeker tracking transitions

2.63.0.54 · #1 carries a 32-bit tracking value, #2 a signed 16-bit weapon trigger group index and #3 an f32 time value. The receiver maps #2 to a seeker slot and skips negative or out-of-range indices, missing mappings and null objects. The optical implementation clears tracking for an all-ones value. The identifier namespace is unresolved. Do not assume a unit UID. Field #2 indexes a group record. F174 selects a list by the trigger category of those records. The two values are not interchangeable.

### F177 · FPV shell camera control

fpvShellCameraControlEnabled starts false. It takes #1 when the capability check passes and false otherwise. planeShellFPVModeEnabledUpdate uses a separate view-mode comparison. Permission alone does not establish that the view is displayed.

### F17A · Weapon object cache update

#1 indexes the weapon table. Check bounds, object presence and type. #2 is the cache key and #3 the result. Reuse only for a matching key other than 255 and a nonzero result. Otherwise recompute. The single 16-bit store copies two bytes. Result labels remain open.

### F17C · Projectile creation batches and bullet property keys

2.63.0.54 · A u8 count precedes records. Each has a u16 key, three 21-bit coordinates, two angles in 24 bits, three s16 values scaled by 0.05, four u16 values scaled by 1, 1e-4, 1e-5 and 1e-5, two bits, two u8 values, one u16, a u8 subcount up to 8 and that many varuint32 values. Later failure does not roll back committed entries. Subentries supply cyclically selected bullet property keys. The periodic consumer feeds the bullet entity creation path. These keys do not identify individual projectiles. The list length is not a shot count.

### F17D · Apply or remove a weapon slot selection record

#1 is a key and #2 selects apply or remove. On apply, the upper nibble of #3 is a match value and the lower nibble selects the slot. Convert #4 from u16 to float without scaling. One branch adds the current time base. Removal uses only #1. Still consume #3 and #4 according to the mask.

## Field evidence only

### B0D0 · Response trigger byte

2.63.0.54 · One u8 field. This handler ignores its value and produces B0D1.

### B106 · Mode-gated nested byte stream

2.63.0.54 · Field 1 is a nested stream and field 2 is a u8 mode. This handler forwards data only when mode == 2 and (config & 2) != 0. The byte count is (bitLength + 7) >> 3. Configuration is local. The payload purpose remains open.

### D03E · One 32-bit and three 96-bit fields

2.63.0.54 · This dispatch entry returns immediately. Widths alone establish neither coordinates nor units nor the behavior of other routes.

### F06F · Receipt marker and latest flag

2.63.0.54 · Field 1 is one bit. Each application sets a receipt marker and replaces a separate slot with the current bit. A zero bit leaves the receipt marker set. Its later use is unresolved. FlightModelWrap is the receiving object. No specific engine or propeller state has been established for either local slot.

### F153 · Client message with unresolved purpose

2.63.0.54 · ClientOnlyMessage family. Read 8, 16, 16, 16, 32 and 1 bits in mask order. Zero initialization in the factory does not imply a constant payload.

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

### B042

Source packing.

```text
w0 = (((a + b) & 0xffffffff) >> 5) & 65535
w1 = ((c << 12) | b) & 65535
```

### B060

For valid counts. trunc rounds toward zero.

```text
H = (mode << 6) | min(count,63)
T0 = (trunc(t * 47.99999856948857) + 1) & 255
T1 = (trunc(t / divisor) + 1) & 255  # divisor = f32(1/24) or f32(1/48)
index = entry & 4095
expected = (T - (entry >> 12)) & 255
```

The retry path increments its counter when the threshold is active and due. The local inputs now and base use the same time scale. The received tag tests only the low timestamp byte.

```text
next = now + (2 * retries + 1) * (base - now)
if index < tableCount and expected == (timestamp & 255):
    next = -1
    retries = 0
```

### B069

Value branch.

```text
new = (old & 0x80000000) | (value & 0x7fffffff)
```

For a valid index and sender, check history before modular ordering. Equality is accepted. A difference of exactly half the period is rejected. History distance uses unsigned 32-bit subtraction. For example, with current packet 0, an incoming 8191 must still pass the history test despite apparent modular proximity.

```text
if reset:
    lastConfirmedPacketNo, valid = 0, False
else:
    p = confirmedPacketNo
    slot = p & (historySize - 1)
    usable = enabled and u32(curPacketNo - p) < historySize and bitsUsed[slot] > 0
    forward = ((p - lastConfirmedPacketNo) & 8191) < 4096
    if usable and (not valid or forward):
        lastConfirmedPacketNo, valid = p, True
```

### F031

Main update branch.

```text
state = 2 + 2 * field3
```

### F17C

Angles in radians. Subvalue v maps to an internal word, with a separate conditional top bit.

```text
coord = (raw - 1048575) * 0.5
a = (p & 2047) * pi / 2047 * (-1 if p & 0x800000 else 1)
b = ((p >> 11) & 2047) * pi / 4094 * (-1 if p & 0x400000 else 1)
if v == 0: w = 0xffffffff
else:
    e = floor(log2(((v - 1) >> 7) + 1))
    w = (v + 127 - 128 * (2 ** e) + (e << 27)) & 0xffffffff
```

Encode the context-resolved property key as a varuint32. The high bit is context-dependent. The index must fit its group. Group 0 index 127 maps to 128, and group 1 index 0 maps to 129.

```text
if w == 0xffffffff: v = 0
else:
    group = (w >> 27) & 15
    index = w & 0x7ffffff
    v = (128 << group) + index - 127
```

The u16 following the two u8 fields drives the pending count. New keys start at one. Existing keys use a wrapping 16-bit difference, replacing differences above 256 with one. The interval uses the second of the four scaled u16 fields. Timing and availability checks limit processing to at most eight iterations per record per pass.

```text
step = float32(rawInterval * float32(0.0001))
cap = max(1, trunc(float32(float32(0.3) / max(step, float32(0.0001)))))
delta = (counter - previousCounter) & 65535
pending = min(cap, pending + (delta if delta <= 256 else 1))
# Only for nonempty lists
slot = cursor % subcount
cursor = (slot + 1) % subcount
```

### F077

F076 handler. All inputs are Boolean.

```text
flags = repair | (resupply << 1) | (refuel << 2)
repair = bool(flags & 1)
resupply = bool(flags & 2)
refuel = bool(flags & 4)
```

### D041

Slot validation.

```text
accept = 0 <= index < local_count
```

Applies only inside the slot cache update path. Test the timer before subtracting the step. Both cached values are signed.

```text
if not slot.flag:
    pair = (cachedQ1 / 64, cachedQ2 / 64)
active = timer > 0
timer = timer - dt
```

### D178

L outer bits already used, n valid inner bits. k is the ULEB128 byte count. Apply both alignments for this nested writer.

```text
k = max(1, (bit_length(n) + 6) // 7)
after = ((L + 8*k + 7) // 8 + (n + 7) // 8) * 8
```

Flight-model fuel inputs. An inner u8 count precedes up to 16 little-endian f32 inputs stored in order. Model counts bound the update loops. A short message does not supply zeros for untouched slots. Groups start from base values and receive mapped contributions from enabled entries. Fuel units and base member names remain open.

```text
for i in range(min(n,16)):
    cache[i] = readF32LE()
for g in range(min(groupCount,16)):
    group[g] = base[g]
for i in range(min(entryCount,16)):
    entry[i] = f32(reference[i] - cache[i])
    if enabled[i] == 1:
        g = mapping[i]
        group[g] = f32(group[g] + entry[i])
```

### F170

Update after group validation.

```text
group[i].A = group[i].B
group[i].C = 0
```

### F16D

For finite inputs d is the dot product of the forward axis and velocity. Reset writes zero. The receiver stores the raw value. The decay step below is conditional on the local update path. The speed gate uses the current projection. Byte conversion has a separate state gate.

```text
candidate = -1 if d > 0 else 1 if d < 0 else 0
active = abs(received) >= 2**-23
v = received
if decayStep:
    v = v + (0.2 if v < 0 else -0.2)
if abs(v) < 0.1 or abs(currentProjection * 3.6) < 1:
    v = 0
controlByte = trunc(clamp(128*v + 128, 0, 255))
# v = -1, 0, +1 -> 0, 128, 255
```

### B0C6

P and Q are transformed connection endpoints.

```text
distance = sqrt(sum((P[i]-Q[i])**2 for i in range(3)))
```

### F0C7

F0A7 shares this resolver. Bounds-check every table lookup. F05B adds restrictions.

```text
s = H >> 11
i = H & 2047
table = 0 if s < 3 else s if s in (9,10) else None
if H == 65535: table = None
```

### D00B

One sender path. m is a member scalar and a and b are local coefficients. Other states only clear the local value on this path.

```text
if q == 4: x = f32(m * a)
elif q in (5,6): x = f32(m * b)
else: x = 0  # no message
```

### D11B

Mission loading path. The mode supplies a default if gt_versus is absent.

```text
versus = config.get("gt_versus", 10 <= gameMode <= 13)
loaded = bool(versus and configuredUseKillStreaks)
on_message = bool(field1)
```

### F082

Sender time estimate using f32 for ordinary counts.

```text
estimate = max(0, (countEffects - 1) * 0.5 * (delay[0] + delay[1]))
```

### F115

Reset and subsequent finite positive time steps.

```text
remaining = 5.0
# each update while positive
remaining = max(0.0, remaining - dt)
```

### D03F

For finite input, zero still sets the flag.

```text
flag = (timer >= 0)
```

### F14C

For an active matching entry only.

```text
cleanup = field4 or field5
set_auxiliary = field3
```

### B08D

The inner prefix is CommonPhysPartialState. The location holds three f64 position components and four f32 quaternion components. World velocity uses three f64 values, followed by s32 atTick and u8 unitVersion. A flag gates a seven-bit control delta. The prefix occupies 553 or 560 bits. A delta outside 1–127 is omitted and the reader uses the preceding tick.

```text
delta = atTick - lastAppliedControlsForTick - 1
present = 1 <= delta <= 127
# Decode after reading the presence bit
lastAppliedControlsForTick = atTick - 1 - (read_bits(7) if present else 0)
```

The first bit selects an implicit single set (0) or an explicit u8 count (1). Each set has bulletsLeft (s16) and bulletsBorn (u16). Read one jettisoned bit and flags (u8). Continue only for extended records. Both set counts are limited to 6. Each scheduledBulletSets entry occupies one byte.

```text
n = read_u8() if read_bit() else 1
assert n <= 6
bulletSets = [(read_s16(), read_u16()) for _ in range(n)]
jettisoned = read_bit()
flags = read_u8()
extended = (flags & 0x84) == 0x80
if extended:
    overheatCurrentTimer, nextShotAtTime, lastShotAtTime = read_f32x3()
    shootingCharge = float32(read_u8() * (1.0 / 255.0))
    scheduledShotCount = read_s8()
    jettisoning = read_bit()
    chosenBulletType = read_u8()
    m = read_u8() if read_bit() else 0
    assert m <= 6
    scheduledBulletSets = [read_u8() for _ in range(m)]
    scheduledReloadTick = read_s32()
    shotStep = read_f32()
    misfireCount = read_u8()
# Encode a finite charge
q = trunc(float32(clamp(float32(charge), 0, 1) * 255))
```

Each entry in the second array occupies 949 bits in the order below, without byte alignment. The five flags do not gate subsequent fields. Item 9 contains three f32 values normalized after a successful record read. Preserve the remaining fields as raw bits.

```text
widths = [8,32,1,96,1,96,96,64,96,96,64,32,32,1,32,1,32,32,1,32,32,8,32,32]
L = sqrt(dot(v, v))
v = v * (1 / L if L > float32(4e-19) else 0)
```

### F0CF

With the countdown active, finite values trigger recovery strictly below zero. A state change with available slots emits per-slot updates with the history bit set. The distance test uses the final points of the previous and current geometry. It produces a local result, separate from the transmitted bits.

```text
timeToRestore = timeToRestore - dt
if timeToRestore < 0: recovered = 1
# Transition path
transformBit = recovered ^ 1
# After geometry update
delta = previousPoint - currentPoint
changed = dot(delta, delta) > 0.25
```

### B085

Two reload paths share this calculation. The floating-point sample u lies in [1,2). Both configuration values default to zero. The crossing test applies once execution reaches the timer check. Neither the timer nor the sample occupies payload bits.

```text
reload = timeToBailOut + (u - 1.5) * timeToBailOutDeviation
if old > 0:
    new = float32(old - dt)
    expired = new <= 0
```

### F061

In the verified producer, field 5 compares a finite state value strictly against 0.5 and field 6 is set. The receiver also supports a direct write when field 6 is clear. The full update path may fall back to 1.0 depending on local state. Additional checks govern event emission.

```text
field5 = gearRelatedValue > 0.5
# After receiver version and state checks
value = 1.0 if field5 else 0.0
if field6: update(value)
else: controlValue = value
```

### F156

Selector 1 adds an extended table before the common table. Even an empty extended table includes the reference and is followed by the common count. Each local loop uses signed 16-bit comparisons against its own capacity. This traversal assumes valid counts within capacity. A version high-nibble mismatch suppresses array updates.

```text
def localLimit(count, localCount):
    return max(0, min(s16(count), s16(localCount)))

group = read_u8()
extended = read_bit()
apply = (group ^ ownerVersion) < 16
if extended:
    n1 = read_u16()
    ref = read_u16()
    for i in range(n1):
        word = read_u16() if read_bit() else 65535
n0 = read_u16()
for i in range(n0):
    if read_bit():
        word, extra = read_bits(4) << 12, read_bits(2)
    else:
        word, extra = 65535, 0
```

Sender formulas follow. n0 and n1 count common and extended entries. m0 and m1 count present entries in each. Small positive words in the common table encode to at least 1. The extension subtracts a normalized accumulation from a base word using f32 arithmetic. Each entry selects the reduction mode. Maximum starts at zero. The 16-bit reference comes from the owner record. The receiver excludes 65535 and self before resolution.

```text
if table == "common":
    present = (word != 65535 or extra != 0)
    if present:
        q4 = 0 if word == 0 else max(1, word >> 12)
        q2 = extra & 3
        decodedWord = q4 << 12
else:
    total = max([0] + samples) if useMax else sum(samples)
    ratio = (total + a + b + c + d) / scale if abs(scale) > float32(4e-19) else 0
    loss = floor(clamp(ratio, 0, 1) * 65535)
    result = max(0, baseWord - loss)
    present = result != 65535
    if present:
        write_u16(result)
# Inner bits for n entries with m present, excluding the outer stream wrapper
bits = 25 + n0 + 6*m0 + (32 + n1 + 16*m1 if extended else 0)
```

### B090

Interpret the stored word as signed 32-bit. For example, 0xFFFFFFFF maps to 1.

```text
stored = s32((-field2) & 0xFFFFFFFF)
```

### F13E

Sending on this path requires speed strictly above the threshold. Speed clears the regular queue only below it. Both flags can share a draw. Example settings of 100 km/h, [0.5, 3] seconds and 0.9 seconds give an ideal [1.4, 3.9) seconds before f32 rounding.

```text
threshold = hitTrailAircraftSpeedMinKmh * float32(1 / 3.6)
lo, hi = hitTrailTimeoutRange
duration = (lo + hitTrailFadePeriod) + r * (hi - lo)   # 0 <= r < 1
if speed > threshold:
    if flags & 4: emit(0, index, duration, localPoint)
    if flags & 8: emit(1, index, duration, localPoint)
effectIndex = 0x20 | selector
```

### F141

For a resolved object and positive B above the small-denominator guard. Equal object pointers bypass jitter. Separate draws affect x and z.

```text
A, B = uavTargetIndRandomRange
d = norm(objectPosition - point)
w = 0 if d <= 0 else A if d >= B else (d*A)/B
out = point if sameObject else point + (rx*w, 0, rz*w)
# -1 <= rx, rz < 1
```

### F16E

V is the stored sight point, P the transform translation and N its linear part. Assume finite inputs and an invertible transform. A local table comparison selects the path. No such selector is transmitted. The direct path normalizes in the x-z plane. The other normalizes locally before mapping back and extracting two components. A unit direction along a local x axis tilted 60 degrees upward can yield (0.5,0). Do not renormalize.

```text
def horizontal(v):
    n = sqrt(v.x*v.x + v.z*v.z)
    return (v.x/n, 0, v.z/n) if n > float32(4e-19) else (0, 0, 0)

d = V - P
r = horizontal(d) if direct else N @ horizontal(inverse(N) @ d)
field2 = (r.x, r.z)
```

Regular send path for finite inputs using f32 comparisons. A flag transition bypasses both gates. While enabled, time and at least one component must each exceed both absolute and relative thresholds. The path caches flag, pair and time after sending. These thresholds require no scaling of the recorded pair.

```text
def changed(a, b, limit):
    delta = abs(a - b)
    return delta > float32(limit) and delta > max(abs(a), abs(b)) * 2**-23

send = (enabled != prevEnabled) or (
    enabled and changed(time, prevTime, 0.1) and
    (changed(x, prevX, 0.001) or changed(y, prevY, 0.001))
)
```

### F0A7

Use the reference resolution rules listed under F0C7. Here owner is the context-resolved list holder.

```text
target = resolve(field1)
if owner and (owner.flags & 0x18000) == 0x18000 and target:
    owner.attackTargets = [target]
```

### F14B

Skip an all-zero selector or invalid index at either level. The zero-based slot below applies on the effect selection path. Bit three affects fallback for negative effect IDs. Bit two also gates further explosion checks. Additional conditions apply.

```text
a, b, c = field1, field2, field3
slot = 2 if b else int(a)
tryFallback = (effectId[slot] < 0 and not c)
mayExplode = b and scalar > 0 and descriptorWord != -1
```

### F15F

On this path the nested stream describes the first entity. Both references come from the second entity and its optional association. Neither reference by itself identifies the snapshot subject. Only the stream prefix is shown. Decode the property key using the F17C grouping rule with context mapping. The first 32-bit word after the key is the callback match key. Preserve the next three words and the 96-bit block as raw bits.

```text
handleB = encode(second)
handleA = encode(resolveLink(second) if hasLinkContainer(second) else second)
streamPrefix = concat(u16(10), f32(clock), varuint32(propertyCode),
                      u32(matchKey), raw32, raw32, raw32, raw96)
fullFields = (handleA, nestedStream, handleB)
```

### F0D7

Marker path for field 8 other than 7 and ordinary positive B. A missing reference gives zero amplitude. Example settings are (10,200) and (0,200) for the default and Humans ranges. At distance 100 the horizontal amplitudes are 5 and 0. Display jitter cannot establish the true impact point.

```text
A, B = hitSpawnIndicatorRandomRangeHumans if field4 == 14 else hitSpawnIndicatorRandomRange
d = norm(referencePosition - field1) if haveReference else 0
w = 0 if d <= 0 else A if d >= B else (d*A)/B
displayPoint = field1 + (rx*w, 0, rz*w)  # -1 <= rx, rz < 1
```

### F0B2

The last field in both drawing messages exhibits these f32 patterns. The related script event name frames does not establish MPI units. Preserve the raw word.

```text
0x3DCCCCCD -> float32(0.1)
0x40A00000 -> float32(5.0)
```

### F0B3

One candidate uses field 3 for segments and 4–7 for color. The last four bytes below match the line color on the same path. The related CmdDebugDrawSphere event places color first. Retain all five bytes.

```text
raw = 20 FF 00 00 FF  # hex
segmentsFirst = (32, FF 00 00 FF)
colorFirst = (20 FF 00 00, 255)
```

### F0FF

Use the configuration order for the relevant version. Example values below come from 2.63.0.47. Preserve out-of-range words. The local overheat timer is not a separate wire field.

```text
index  descr       intense  amount  color
0      idling      0.1      0.4     (200,200,200,10)
1      running     0.5      1.0     (250,250,250,50)
2      changing    2.1      1.0     (255,255,255,250)
3      repairing   1.2      1.0     (255,255,255,250)
4      off         0.01     0.01    (245,245,245,0)

if not overheated and timer > shipSteamEmitterOverheatTime:
    timer = timer * shipSteamEmitterOverheatMul - dt
    overheated = True
# Example: timer=2.5, threshold=2, multiplier=3, dt=0.1 -> 7.4
```

### F155

Order codes use F14F wire numbering. The sequence takes the low 16 bits of F14F field 7 and is sign-extended on receipt. The sender uses the low 11 bits of an available object identifier or 65535 for null. The receiver bounds-checks the entire 16-bit value without masking it again. The length below excludes the outer length prefix and slot.

```text
count = read_u8()
for i in range(count):
    order = read_u8()
    sequence = read_i16_le()
    if order in (0, 2):       # POINT, HUNT
        point = read_f32x3_le()
    elif order in (1, 3):     # ATTACK, DEFEND
        index = read_u16_le()
    # ORBIT (4), RETURN (5) have no suffix
bits = 8 + 24*count + 96*pointCount + 16*referenceCount
```

### D048

Byte offsets are relative to each record. Position reconstruction requires the matching aircraft collision-point table and pose at that instant. In the regular path a nonzero selector can yield the following candidate subject to additional gates. Zero may use an object-specific effect instead.

```text
index = u32le(record[0:4])
scalar = float32(f64le(record[8:16]))
selector = record[16]
if index < len(collisionPoints):
    p = collisionPoints[index].localPosition
    world = origin + axisX*p.x + axisY*p.y + axisZ*p.z
if selector != 0:
    candidate = (selector - 1) | 0x3D
```

### F166

Direct point branch only. P is the first type-0 point and A and B are two receiver-side corrections. For finite inputs a zero squared norm fails this branch. Success preserves the 3D destination. An available navigation mesh uses horizontal endpoints. The message alone cannot reconstruct the route.

```text
if update and count > 0 and first.type == 0 and directPoint:
    if dot(P, P) != 0:
        destination = (P + A) + B
        if navmeshAvailable:
            start = (current.x, 0, current.z)
            end = (destination.x, 0, destination.z)
```

### F052

Truncation error is below 1/64 degree in range. One local aiming path derives the angles from a local vector (x,y,z). Decoding does not require that vector.

```text
azimuth   = atan2(z, x) * (-57.2957763671875)
elevation = atan2(y, sqrt(x*x + z*z)) * 57.2957763671875
q = trunc(float32(degrees * 64))
azimuthDeg = i16(field3) / 64
elevationDeg = i16(field4) / 64
```

### F070

Truncation error is below 1/64 degree in range. One local aiming path derives the angles from a local vector (x,y,z). Decoding does not require that vector.

```text
azimuth   = atan2(z, x) * (-57.2957763671875)
elevation = atan2(y, sqrt(x*x + z*z)) * 57.2957763671875
q = trunc(float32(degrees * 64))
azimuthDeg = i16(field3) / 64
elevationDeg = i16(field4) / 64
```

### D041

Verified point branch. O is the flight model world position narrowed componentwise from f64 to f32. R and additional local state feed a solver returning vector H. The scalar k is local. V precedes optional corrections and angle extraction. The message alone cannot determine final barrel orientation.

```text
R = P - O
V = ((O - P) + H) * k + H
```

### F16A

Change gate on one sender path, subject to other conditions. Use f32 for finite inputs. Equality alone does not trigger an update. Two render outputs share a scaled value and the third has a separate floor.

```text
d = point - previousPoint
changed = abs(s - previousScalar) > f32(0.1) or (d.z*d.z + d.y*d.y) + d.x*d.x > 1
hudPoint = (point.x, point.y + hudOffset, point.z)
outX = outY = s * localScale
outZ = max(previousZ, localFloor)
```

### F134

These gates cover the slot and candidate count only. Identity checks also apply.

```text
i = signed32(field1)
slotOK = 0 <= i < min(4, slotCount)
hasCandidates = slotOK and candidateCount[i] > 0
```

### B0F5

D is #3 and V is the scouting unit’s stored view direction, also updated by F0CC. This branch uses f32 arithmetic on finite nondegenerate inputs. The strict threshold corresponds to about 10 degrees. This step only selects a direction.

```text
if dot(D,D) > f32(4e-19) and length(V) > f32(4e-19):
    c = dot(D,V) * ((1 / length(V)) * (1 / length(D)))
    if c > 0.9848077297210693:
        workingDirection = D
```

### F0D5

Candidate calculation on the regular gunner sender. Current is the current mode byte. Flags, unitType and reset are local inputs. Submission has additional gates.

```text
n = 2 if (flags & 0x8001) == 0x8001 else 5
r = (1 if reset else current + 1) % n
if unitType == 3:
    mode = 4 if r == 3 else r
else:
    mode = 0 if r == 4 else r
```

### F11E

The verified start shortcut supplies an identity transform. The receiver checks each component for NaN. Infinity passes this particular test only.

```text
startTransform = [1,0,0, 0,1,0, 0,0,1, 0,0,0]
rejectNaN = any((bits32(x) & 0x7fffffff) > 0x7f800000 for x in field7)
if not rejectNaN and field4 == 0 and recordUpdateAllowed:
    action = "append type 4" if field5 else "remove type 4"

```

### F140

The mask applies to the verified target-selection sender only. The receiver bounds-checks the full unsigned index and performs additional object checks.

```text
targetIndex = objectRef16 & 0x7ff
lookupAllowed = field1 and u32(field2) < objectCount
```

### F0FB

Verified send gate and separate update step for finite inputs. The oneShotCooldown fallback is 0.5 in the same time units as the update step. The countdown may cross zero. The request carries the option bit while the cooldown stays local.

```text
# send path, subject to other gates
if remaining <= 0:
    submit(singleShotByTurret)
    remaining = oneShotCooldown
# separate update
if remaining >= 0:
    remaining = f32(remaining - step)
```

### F01A

Field construction from F0FB and the receiver selection predicate.

```text
group = selected.trigger
member = -1 if singleShotByTurret else selected.ordinal
matches = member == -1 or candidate.ordinal == member
```

### F175

The sender gate requires a state change with one endpoint exactly TRACKING. Other local conditions apply. The receive rule below is specific to the optical seeker. Repeated values and clears preserve the previous timestamp. Other implementations require separate verification.

```text
transition = (oldState == 0x40) != (newState == 0x40)
# optical receiver, after mapping field2 to a valid seeker
if field1 != storedValue:
    storedValue = field1
    if field1 == 0xffffffff:
        state = 0x00
    else:
        timestamp = field3
        state = 0x40
```

### F174

Each valid object receives a deactivation request. The following state rule is optical only. permanentlyActivated defaults to false. Explicit lockMode takes precedence over the lockAfterLaunch fallback. An always-active seeker restores a mode-specific state. Preserve 0x31 as written.

```text
categoryToSlot = {0:0, 1:1, 4:2, 7:3, 8:4, 9:5}
fallback = "LOAL" if lockAfterLaunch else "LOBL"
mode = config.get("lockMode", fallback)
if not permanentlyActivated:
    state = 0x00
else:
    state = {"LOAL":0x50, "LOAL+LOBL":0x31}.get(mode, 0x30)
```

### B13F

One input update path for finite values. The load fallback for mineDetonationTime is 1.0 in the same units as the update step. Release or a failed prerequisite resets the timer to −1. Only a positive-to-zero transition requests further checks. Staying at zero does not resubmit.

```text
if not active or not eligible:
    timer = -1
else:
    if timer < 0:
        timer = mineDetonationTime
    if timer > 0:
        timer = max(0, f32(timer - step))
        if timer == 0:
            checkUnitAndRequestDetonation()
```

### B0A3

The delta counts physics ticks. Out-of-range deltas are omitted and decode to the default. The prefix length excludes derived data.

```text
delta = atTick - lastAppliedControlsForTick - 1
present = 1 <= delta <= 127
prefixBits = 553 + 7 * int(present)
decodedControlTick = atTick - 1 - (delta if present else 0)
```

### F162

Receiver-derived HUD category. The group time check does not apply to the first entry.

```text
hudType = 8 - bit
label = {7: "ship_ricochet", 8: "ship_nonpenetration"}[hudType]
timeGate = newGroup or now - lastTime > interval
```

### F160

Spatial condition for finite coordinates. K is the comparison parameter supplied by the EW interface, in squared distance units. Equality fails the check.

```text
dx, dy, dz = projectilePosition - shipPosition
inRange = dx*dx + dy*dy + dz*dz < 4*K
```

### F0BD

Indexed path example. A count of 3 replaces a previous count of 5 with 3.

```text
if slot < slotCount and entry < entryCount(slot):
    ammo[slot][entry] = count
```

### F02F

Sign-extend base from one byte. A negative onPlayer skips this player index lookup.

```text
base = rawBase if rawBase < 128 else rawBase - 256
lookupPlayer = onPlayer >= 0
```

### F0BC

Check for null before splitting the reference. Other values still require lookup.

```text
if ref == 0xffff:
    obj = None
else:
    slot = ref & 0x7ff
    group = ref >> 11
```

### B095

Receiver statistics path using f32 arithmetic. Counts are checked separately. The remaining sample count uses unsigned 32-bit subtraction.

```text
if processed == 50 and max(unmatched, untestable, small, large) <= 50:
    unmatchedRatio = unmatched * 0.02
    untestableRatio = untestable * 0.02
    n = (50 - unmatched - untestable) & 0xffffffff
    smallRatio = small * (1 / n) if n else 0
    largeRatio = large * (1 / n) if n else 0
    duplicateRatio = duplicates / (50 - unmatched) if unmatched != 50 else 0
```

### B066 / B08C / B0E5

On send, a confirmation mismatch sets version = ((version + 1) & 127) | 128 and clears the baseline. Receive as follows. XOR zero-extends the shorter side to the longer length. Timestamp units are unresolved.

```text
full = (version & 128) != 0
if stamp > previousStamp and (full or version == expected):
    delta = decodeRle0ki(stream)
    base = delta if full else xorZeroExtended(base, delta)
    expected = (version + 1) & 127
    previousStamp = stamp
    ack = expected
```

In a nonempty RLE0KI stream, trailer 0x6f uses only the low nibble of the last data byte and 0xde uses both. Read low nibble first and pack output in 2-bit units, least significant first. Example 06 de decodes to 01.

```text
tag = readNibble()
op, x = tag & 3, tag >> 2
if op == 0: emitZeros(3 + x)
if op == 3: emitZeros(7 + x)
if op == 2: emitUnit(x)
if op == 1:
    v = x | (readNibble() << 2)
    if v == 0: emitZeros(40)
    else: emitUnits(v & 3, (v >> 2) & 3, v >> 4)
```

### F09C

Addition wraps to signed 32 bits before the upper bound check. With 5 available, a base of 6 and a change of +3, the result is 6.

```text
x = ((current + change + 2**31) % 2**32) - 2**31
current = base if x > base else max(0, x)
```

### F0A6

Adjustment index i starts at zero. The local draws u and v are in [0,1). The Datamine streakartillery_203mm_r250m example gives 4 × 0.5 + 2 = 4 seconds, with three offsets of 0, 4 and 8 seconds.

```text
step = artilleryNumBullets * artilleryTimeBetweenShots + artilleryTimeBetweenAdjustmentsStrikes
for i in range(artilleryNumAdjustmentsStrikes):
    t = startTime + i * step
    r = artilleryStrikeRadius * sqrt(u[i])
    angle = 2 * pi * v[i]
    center = (x + r*cos(angle), y, z + r*sin(angle))
```

### F0B8

Transform of an effect-local point p.

```text
worldPoint = position + s * p
recordBits = 96 + 32 + 32
```

### F099

The local context selects the effect. Negative indices skip that effect. Category 3 also has a time check.

```text
recordStartBit = 225 * i
effect = second if localUnitExists and localUnitType == 3 else first
```

### F10C

The sender derives a forward axis from quaternion (x,y,z,w) and writes its heading. Pitch takes no bits in this entry.

```text
a = 2*(w*w + x*x) - 1
b = 2*(z*w + x*y)
c = 2*(x*z - w*y)
length = sqrt(a*a + b*b + c*c)
scale = 1/length if length > f32(4e-19) else 0
heading = -atan2(c * scale, a * scale)
recordBits = 256 + 8*(lengthPrefixBytes + nameBytes)
```

### F122

Cell deltas use 7/7/2-bit groups. W counts patches per row. The terrain supplies scale and offset for deformation, distinct from absolute elevation.

```text
index = 0
for delta in group:
    index = (index + delta) & 65535
    gx = 256 * (patch % W) + (index & 255)
    gz = 256 * (patch // W) + (index >> 8)
    x = originX + gx * cellSizeX
    z = originZ + gz * cellSizeZ
    deformation = q * unpackAltScale + unpackAltOffset
```

### D146

For finite channels, truncate after f32 multiplication. A value of 0.5 encodes as 127. Length covers the body only.

```text
mask = valid0 + 2 * valid1
bodyBytes = 1 + 99 * (valid0 + valid1) if mask else 0
q = trunc(f32(clamp(value, 0, 1) * 255))
value = f32(q / 255)
```

### B08B / B063

There are 32 history slots with packet numbers modulo 8192. See B066 for RLE0KI and zero-extended XOR. A full packet is sent with zero distance. The confirmation comparison includes equality.

```text
packet = low8 | (high5 << 8)
slot = packet & 31
basePacket = (packet - distance) & 8191
baseSlot = basePacket & 31
if full:
    controls = payload
elif validBase(basePacket):
    controls = xorZeroExtended(history[baseSlot], decodeRle0ki(payload))
else:
    requestReset()
acceptAck = validBase(ack) and (not haveAck or ((ack - lastAck) & 8191) < 4096)
```

### B145

Dagor HumanControlState interpretation. sm uses sign and magnitude. Walking speed is normalized and the angle is in radians. Local shooting position is packed in X, Z, Y order.

```text
def sm(v, bits, scale):
    sign = 1 << (bits - 1)
    magnitude = v & (sign - 1)
    return (-1 if v & sign else 1) * magnitude * scale / (sign - 1)
speed = (walkPacked & 31) / 31
angle = f32((-1 if walkPacked & 0x8000 else 1) * ((walkPacked >> 5) & 1023) * 0.0030709607526659966)
walkDir = (cos(angle), sin(angle))
x = sm(shootPos, 10, 2)
z = sm(shootPos >> 10, 10, 2)
y = sm(shootPos >> 20, 12, 2.8)
```

Shooting and viewing directions each use octahedral encoding. Both fold terms use the original components.

```text
x, y = sm(word >> 16, 16, 1), sm(word, 16, 1)
z = 1 - (abs(x) + abs(y))
if z < 0:
    x, y = (1-abs(y)) * signNonnegative(x), (1-abs(x)) * signNonnegative(y)
direction = normalize((x, y, z))
# signNonnegative(t) = 1 if t >= 0 else -1
```

### B065

Flight model control input

```text
shortPair = (a < 65536 and b < 65536)  # a,b are u32
assert bool(flags & 0x100) == shortPair  # canonical writer
width = 16 if flags & 0x100 else 32
prefixBits = 32 + 2*width + 8
```

### B0CE

Walker physics controls

```text
walkerBits = 4*32 + 1 + 2*32 + 2*8 + 3*32 + 256
withCount = walkerBits + 8  # 569, no alignment
```

### B0DC

Rocket controls by projectile index

```text
extraPair = abs(x) >= 2**-23 or abs(y) >= 2**-23 or p or q
currentBits = 32 + 32 + 8 + 4*96 + 1 + 96*extraVector + 1 + 66*extraPair
withCount = currentBits + 8  # 466, 532, 562 or 628
```

### B01E

Aircraft change result from host

```text
accepted = resultReason == 0
if accepted:
    pending = (text2, text3, word4)
notify(resultReason)
```

### F13D

Ground vehicle wreck separation seed

```text
state = (seed + 0x9e3779b9) & 0xffffffff
product = (state ^ (state >> 16)) * 0x21f0aaad
mixed = (product ^ (product >> 32)) & 0xffffffff
draw = (mixed >> 9) / 8388608
```

### F026

Turret axis 0 override

```text
axis = 0
if index < count:
    saved[index, axis] = snapshot
    active[index, axis] = enabled
    if enabled:
        accumulator[index, axis] = 0
# During selection, source can refer to a linked record
effective = saved[source, axis] if active[source, axis] else live[axis]
```

### F027

Turret axis 1 override

```text
axis = 1
if index < count:
    saved[index, axis] = snapshot
    active[index, axis] = enabled
    if enabled:
        accumulator[index, axis] = 0
# During selection, source can refer to a linked record
effective = saved[source, axis] if active[source, axis] else live[axis]
```

### D020

Linked turret two-component control update

```text
if allowed:
    controls[index] = (f2, f3)
    for child in linked:
        controls[child] = (f2, f3)
# Separate integration step
nextPair = (a + rateA*step, b + rateB*step)
```

### B02C

Mission time scale and trigger clock

```text
apply = not inhibited and 0 <= speed < 10  # finite f32
if apply:
    nearZero = abs(speed) <= 9.999999747378752e-6
    triggerPause = nearZero and not realtimeTriggers  # enabled pause path
```

### B06E

Cumulative damage-part hit count

```text
key = partRef if partRef else lookup("body_dm")
if enabled and 0 <= key < len(parts):
    i = parts[key].localIndex
    if 0 <= i < len(counts):
        counts[i] = total
```

### F131

Current action bar selection

```text
actions = [
    "ID_SHIP_WEAPON_ALL", "ID_SHIP_WEAPON_MINE",
    "ID_SHIP_WEAPON_TORPEDOES", "ID_SHIP_WEAPON_DEPTH_CHARGE",
    "ID_FIRE_CANNONS", "ID_FIRE_MGUNS", "ID_BOMBS", "ID_ROCKETS",
    "ID_WTM_LAUNCH_AIRCRAFT", "ID_WTM_LAUNCH_AIRCRAFT_2",
    "ID_WTM_LAUNCH_AIRCRAFT_3", "ID_WTM_LAUNCH_AIRCRAFT_4",
    "ID_WTM_AIRCRAFT_CHANGE", "ID_WTM_AIRCRAFT_RETURN"
]
selection = actions.index(name) if name in actions else -1
```

### F0CA

Prepare to assist repair

```text
current = isResolved(repairAssistee)
if eligible:
    if requested != current and timer <= 0:
        timer = duration
    elif requested == current and timer > 0:
        timer = -1
```

### F127

Prepare to assist extinguishing

```text
current = isResolved(extinguishAssistee)
if eligible:
    if requested != current and timer <= 0:
        timer = duration
    elif requested == current and timer > 0:
        timer = -1
```

### F101

Prepare to request repair help

```text
current = isNeedRepairHelp
if eligible:
    if requested != current and timer <= 0:
        timer = duration
    elif requested == current and timer > 0:
        timer = -1
```

### F128

Request extinguishing help

```text
outgoing = not isNeedExtinguishHelp
if eligible:
    isNeedExtinguishHelp = receivedBit
```

### F0F0

Time fuse distance setting

```text
from struct import pack, unpack
def f32(x):
    return unpack('<f', pack('<f', x))[0]
def fuse(distance, step=-1, offset=0):
    step = f32(step)
    if step < 0:
        return None  # skip
    d = f32(f32(distance) + f32(offset))
    if step == 0:
        return d
    q = int(f32(f32(d + f32(step*0.5)) / step))
    return f32(q * step)
```

### F0FD

Alternate rate of fire

```text
if alternativeShotFreq > 0:
    frequency = alternativeShotFreq if requested else shotFreq
    interval = bulletsCluster / max(0.001, frequency)
```

### F10A

Night vision mode change

```text
if new == -1 or (0 <= new < count and available(new)):
    curNightVisionMode = new
if 0 <= old < count:
    marked[old] = 0
if 0 <= new < count:
    marked[new] = 1
```

### F119

Raise or lower optics

```text
outgoing = not isOpticRaised
if eligible:
    isOpticRaised = receivedBit
```

### F11F

Stealth state request

```text
if eligible and timer <= 0 and requested != stealthEnabled:
    if not requested or stealthCharge > 0:
        stealthEnabled = requested
```

### F078

Streak unlock reward notification

```text
hud = dict(type=12, playerId=f1, unlockId=resolved.unlockId, stage=f3, wp=f4, exp=f5)
```

### F0D2

Order winner result

```text
event = dict(player=f1, orderId=f2, param=f3, wp=f4, exp=f5)
winnerScoreDataByOrderId[activeOrderId] = dict(playerId=f1, score=f3)
```

### F06A

Mission dialogue and team filter

```text
if teamIdx == 0 or teamIdx == localTeam:
    mode = 18 if showInGame else 1
    dialogue(message, mode, speaker)
```

### F03B

Scripted HUD hint

```text
payload = dict(hintId=f1)
```

### F148

Mission music event selection

```text
evName = f1
```

### F01B

Shared by both messages. Names follow the configuration mapping. A decimal gunner suffix maps to 19 plus the suffix. The high nibble can encode only the 16 groups below. The full configuration enum is wider.

```text
triggerGroup = packed >> 4
requestedSet = packed & 15
triggers = [
    "machine gun", "cannon", "additional gun", "rockets", "bombs",
    "mines", "torpedoes", "atgm", "aam", "guided bombs", "fuel tanks",
    "boosters", "undercarriage", "airdrops", "countermeasures",
    "towed decoys", "special gun", "smoke", "targetingPod"
]
groups = [
    "primary", "secondary", "coaxial", "machinegun", "special",
    "torpedoes", "depth_charge", "rockets", "rockets_secondary",
    "rockets_tertiary", "mine", "extra_gun_1", "extra_gun_2",
    "extra_gun_3", "extra_gun_4", "external_fuel_tanks"
]
```

### F0D6

On the distance-check branch the projectile accumulates step lengths. Correct its position only when it strictly exceeds a positive limit. V is step velocity and P0 and P1 are the step endpoints.

```text
travel = previousTravel + norm(P1 - P0)
if limit > 0 and travel > limit:
    speed = norm(V)
    direction = V / speed if speed > 4e-19 else zeroVector
    P1 = P0 + direction * (limit - previousTravel)
    travel = limit
```

### F07A

Mission icon slots in attack, defend order. Score has separate table entries.

```text
pairs = {2:"AAA", 6:"bomber", 8:"building", 10:"cannon", 12:"ship",
         14:"tank", 16:"air", 18:"helicopter", 20:"troops", 22:"truck"}
for slot, kind in pairs.items():
    attack[kind], defend[kind] = values[slot-2], values[slot-1]
scoreDefendSide, scoreAttackSide = values[25:27]
# Raw slots 4, 5, 24, 25, 26
```

### F07C

Formatting branch for visible timers with single-precision addition.

```text
seconds = int(max(0, f32(value + f32(1e-5))))
mm, ss = divmod(seconds, 60)
text = f"{mm:02d}:{ss:02d}"

```

### B07B

Both acknowledgements use the reflected CRC-32 table with zero initial register and no final complement. Keep only the low byte.

```text
import zlib
check = (zlib.crc32(rawFloatBytes, 0xffffffff) ^ 0xffffffff) & 255
```

### B07D

Receive logic for either acknowledgement after selecting its channel.

```text
if client < clientCount and serial == expectedSerial:
    if check == expectedCheck:
        delay[client] = -1.0
        pending[client//32] &= ~(1 << (client%32))
    elif delay[client] < 0:
        delay[client] = 0.0
```

### D01F

One production path shared with D08E. u is a local 23-bit draw. shellExplScale defaults to 1. Decode the wire scale directly without recreating randomness.

```text
r = 1 + u  # 0 <= u < 1
factor = f32(f32(r * 0.20000004768371582) + 0.6999999284744263)
scale = f32(factor * shellExplScale)
if scale > 0:
    if explosionInAir:
        effectMessage = "D01F"
    elif selfDestructionInAir:
        effectMessage = "D08E"
```

### B013

Index checks also apply after resolving unit and gun type.

```text
gun = packed >> 8
if gun >= 128:
    gun -= 256
entry = packed & 255
valid = 0 <= gun < gunCount and entry < entryCount[gun]
```

### D04A

Cockpit instrument input snapshot

```text
D04A: u16 count + count × (u16 index, f32 value)
abs(value) > f32(1e-5)
slots[0..521] = 0
for (index, value) in first min(count,522) pairs:
    if index < 522: slots[index] = value
```

### F13B

Replay damage model part snapshot

```text
DamageableVisualModel
u8 tag, bit hasMeta
if hasMeta: i16 M, u16 offenderUid, M × (bit present, [u16 remaining])
i16 N, N × (bit present, [u4 q, u2 aux])
bits = 25 + N + 6 * presentParts + hasMeta * (32 + M + 16 * presentMeta)

meta: A = peakMode ? max(0, samples...) : sum(samples)
r = abs(scale) > f32(4e-19) ? (A + e0 + e1 + e2 + e3) / scale : 0
loss = r >= 1 ? 65535 : floor(max(0,r) * 65535)
remaining = max(0, base - loss)
presentMetaEntry = remaining != 65535

part: present = (v != 65535 or a != 0)
q = v == 0 ? 0 : max(1, v >> 12)
aux = a & 3
decoded = present ? (q << 12, aux) : (65535, 0)
v = 1 or 8191 -> q = 1 -> 4096
v = 65535, a = 1 -> q = 15 -> (61440, 1)
```

### F11A

Grouped replay projectile state

```text
rockets, bombs, torpedoes: each u8 count + count records
record = bit flagA, bit positionOnly, u32 entity, bit wide, position, [dynamicTail]
slot = entity >> 10
generation = entity & 1023
wide = forceWide or max(abs(x),abs(y),abs(z)) > 15000
wide 1: f32 x, f32 y, f32 z
wide 0: u32 A, u32 B (little endian each, no alignment)
n = (22,20,22), M = (1 << n) - 1
t = f32(v * f32(1/30000))
q = t >= 0.5 ? M : trunc(f32(max(0,f32(t+0.5))*M))
A = (qx << 10) + (qy >> 10)
B = ((qy & 1023) << 22) + qz
qx = A >> 10
qy = ((A & 1023) << 10) + (B >> 22)
qz = B & 4194303
v = f32(15000 * clamp(f32(f32(q * f32(2/M)) - 1), -1, 1))
positionOnly: 99 bits compact, 131 bits wide

dynamicTail (positionOnly = 0), no alignment
varU = low 7 bits first, bit 7 continues
tickSeconds = f32(1/48)
tick = trunc(time / tickSeconds) + 1
varU32 z = (tick << 1) XOR (tick >> 31)
tick = (z >> 1) XOR -(z & 1)
orientation: 3 x f32
vectors: 3 x i16 at L=2000, then 3 x i16 at L=15
q = trunc(f32(clamp(v,-L,L) * scale)), scale = 16.383501052856445 or 2184.466796875
v = f32(q * (L/32767))
bit hasAngle, if set varU16 q (0..65535 maps to 0..2*pi)
u8 mask, for i = 0..3 if mask & (1 << i): varU32 timeCode[i]
timeCode[i] = trunc(time[i] / tickSeconds) + 1, zero omitted
if flagA == 0: u32 word, bit flag, u16 nestedBits, exactly nestedBits bits
if flagA == 1 and resyncSaclosGuidanceParams:
  bit hasCorrection
  if hasCorrection:
    3 x i8 * (10/127)
    u24 little-endian p
    angle0 = (bit23(p) ? 1 : -1) * (p & 2047) * pi/2047
    angle1 = (bit22(p) ? -1 : 1) * ((p >> 11) & 2047) * pi/4094
    bit hasSecond, if set 3 x i8 * (200/127)
    bit hasThird, if set 3 x i8 * 0.001649130047775629
```

### D136

Replay reflectable object updates

```text
u8 mode, raw batch or compressed envelope
batch = u16 count, repeat count:
  u16 recordBytes, start = byteCursor
  u16 oid
  if oid != 65535 and (oid & 2047) == 2047: varU32 extUid
  reflection fields up to start + recordBytes
writer mode = (batchBits > 8184)
```

### D137

Replay per-unit typed snapshot

```text
Zstandard envelope -> u16 count, repeat count without alignment:
  varU16 slot = unitReference & 2047
  bit state = (status != 0 or type == 13) and (flags & 0x1000014) == 0
  u32 recordBits, start = bitCursor
  u16 type, payloadBits = recordBits - 16
  next = start + recordBits
then varU16 slotCount, one presence bit per slot interleaved with present bodies
slot 128, 3 payload bits: 16 + 1 + 32 + 16 + 3 = 68 bits
for each slot in ascending order:
  bit present
  if present:
    bit active
    if active:
      sequence = readU8() + (readBits(5) << 8)
      currentIndex = sequence & 31
      for j in 0..31:
        varU32 validBits
        align to next byte boundary of decompressed body
        read ceil(validBits / 8) bytes, retain first validBits bits
sequence = updateCounter & 8191
example: sequence 8191 selects 31, next sequence 0 selects 0

type 0: recordBits = 24
u8 groups, bit i = inputActive[i] and anyEligibleWeapon[i], i = 0..2
type 3 or 8: recordBits = 24 + 65 * count
u8 count
repeat count without alignment:
  u32 weaponKey, bit state, f32 deltaSeconds
  missing or unsupported weapon: 0xffffffff, 0, 0
  when timing is exported: deltaSeconds = f32(weaponTime - f32(senderTime))
  on matching weapon: weaponTime = f32(f32(receiverTime) + deltaSeconds)
count 3 -> recordBits 219, excluding slot, state and length prefix
```

### F09A

Damage model part state delta

```text
outer varU32 validBits then nested bytes
i32 signedBits, decodedBytes = abs(signedBits) / 8
decoded = data || i32 size || u32 base || u32 seq
payloadBits = size < 0 ? ~size : size
decodedBytes = ceil(payloadBits/8) + 12
base == 0: use full data
base != 0 and size >= 0: XOR overlapping valid bits with history[base]
base != 0 and size < 0: copy history[base], then apply (u16 byteIndex, u8 replacement) triples
size = -1 -> no replacements, -25 -> one replacement
missing base -> unresolved
reconstructed = u8 unitVersion, varU32 N, varU32 M
N parts: u16 state, bit flag (bit 1 of part flags)
M auxiliary entries: u64 key, varU16 value
u8 updateCounter, then byte padding
part flags = (oldFlags & 253) + 2 * flag
```

### F09B

Part delta baseline acknowledgement

```text
u32 ackSequence
stale: ackSequence = latestStored
missing base: ackSequence = 0
stored: ackSequence = seq
```

### F0CB

Damage model snapshot

```text
F0CB inner = F13B inner
part absent -> (65535,0)
part present -> (readBits(4) << 12, readBits(2))
```

### F125

Ground weapon lock request

```text
CmdLockOn: bit requested, i32 trigger
if 0 <= trigger < mapCount:
  slot = triggerToSeeker[trigger]
  if 0 <= slot < 8 and seekerExists(slot):
    if requested != (lockState[slot] > 0):
      pending[slot] = applied[slot] XOR 1
requested = 1, state = 0x20 -> unchanged
requested = 0, state = 0x20 -> schedule toggle
```

### F126

Ground weapon lock request

```text
CmdLockOn: bit requested, i32 trigger
if 0 <= trigger < mapCount:
  slot = triggerToSeeker[trigger]
  if 0 <= slot < 8 and seekerExists(slot):
    if requested != (lockState[slot] > 0):
      pending[slot] = applied[slot] XOR 1
requested = 1, state = 0x20 -> unchanged
requested = 0, state = 0x20 -> schedule toggle
```

### F0A0

Single-shot request for a ground weapon group

```text
CmdSingleShot: i32 trigger = weaponSlots[slot].trigger
for weapon in groups[trigger]:
  if weapon exists: requestSingleShot(weapon)
```

### F104

Hit damage text report

```text
u16 unitRef, i16 partNameIndex, u8 severity, u8 source
severity[0..2] = dmg_eff_serious, dmg_eff_critical, dmg_eff_fatal
source[0..2] = dmg_src_common, dmg_src_fire, dmg_src_delayed
text path: dmg_msg/{partName}_{variant}, 0 <= variant < variantCount
source 2 uses the overheat label in English
```

### F118

Part depletion notification

```text
u16 unitRef, i16 partNameIndex
oldPartValue != 0 and oldPartValue - decrement <= 0
notify(unitRef, partNameIndex, 0, 0)
```

### F144

Unit hit direction and effect mask

```text
p = b0 + 256*b1 + 65536*b2
mask = b3
a = (bit23(p) ? 1 : -1) * (p & 2047) * pi/2047
e = (bit22(p) ? -1 : 1) * ((p >> 11) & 2047) * pi/4094
direction = (cos(e)*cos(a), sin(e), cos(e)*sin(a))
encode: a = atan2(z,x), e = atan2(y,sqrt(x*x+z*z))
qa = roundEven(abs(a)/pi*2047)
qe = roundEven(abs(e)/(pi/2)*2047)
p = qa + (qe << 11) + ((e < 0) << 22) + ((a > 0) << 23)
```

### F037

Local target search timer for a detected unit

```text
if observer == localUnit and (target.stateFlags & 1) == 0:
    target.remaining = 5.0
# update
target.remaining -= dt
# findTarget
if (target.searchFlags & 0x20000) and target.remaining <= 0:
    skipCandidate()
```

### F0F6

Scouting preset and outcome

```text
bits = (preset.onlyBinocularUse, success)
counter[int(bits[0])] += 1
if success and pending.valid:
    distance = norm(unit.pos - pending.pos)
```

### B0D4

Team position marker request

```text
C = showUpObjToTeamCooldownTime  # default 10
D = showUpObjDistanceDispersion  # default 20
sendGate = now > last + C
handleGate = kind <= 10 and elapsedTicks >= trunc(f32(C * 800))
def draw(s):
    s = (s + 0x9e3779b9) & 0xffffffff
    p = (s ^ (s >> 16)) * 0x21f0aaad
    return s, (((p ^ (p >> 32)) & 0xffffffff) >> 9) / 8388608
s, uz = draw(s)
s, ux = draw(s)
pos = (f32(x + f32(ux*D)), y, f32(z + f32(uz*D)))
```

### B0D3

Team position marker response

```text
duration = showUpObjToTeamIconBlinkTime  # default 5
if kind <= 7:
    markers.append((kind, pos, duration))
```

### D0AD

Unit delayed-state synchronization

```text
def delayed(state32, kind16, flags):
    return (state32 == 0 and kind16 != 13) or bool(flags & 0x01000014)
wire = delayed(sender.state32, sender.kind16, sender.flags)
old = delayed(state32, kind16, flags)
flags = (flags & 0xfeffffff) | (int(wire) << 24)
if old != delayed(state32, kind16, flags):
    onDelayedStatusChange()
```

### F0E6

Tank local impulse and application point

```text
if configured and count < 10 and abs(det(R)) >= f32(1e-12):
    Jworld = R @ J
    pointInput = t + R @ p
    # pointInput precedes geometric adjustment
```

### F0AB

Damaged visual model node updates

```text
end = readVarU32() + cursorAfterLength
while cursor < end:
    index = readVarU16()
    p = readLE24()
    a = (1 if p >> 23 else -1) * (p & 2047) * pi / 2047
    e = (-1 if p & 0x400000 else 1) * ((p >> 11) & 2047) * pi / 4094
    direction = (cos(e)*cos(a), sin(e), cos(e)*sin(a))
    if readBit():
        scalar = f32(-readU8() / 255)
    else:
        q = readVarU16()
        E, M = q >> 11, q & 2047
        exp = E + 112 if E else 0
        scalar = asFloat32(0x7fffffff if E == 31 else (exp << 23) | (M << 12))
assert cursor == end
# Writer, finite nonnegative scalar, selector 0
b = asUint32(f32(scalar))
u = (b >> 23) & 255
q = 0 if u < 112 else (min(31, u-112) << 11) | ((b >> 12) & 2047)
```

### F04D

Aircraft explosion event and fuel scaling

```text
# deferred path only
queued = (wireIndex & 0xffffff00) | int(mode)
index = signed32(queued) if deferred else wireIndex
# fuel scaling branch
single = not mode and 0 <= index < entryCount
fuel = entry[index] if single else sum(group[:groupCount])
scale = powf(f32(fuel * f32(0.01)), f32(0.333))
lo, hi = config.get('fuelExplosionRange', (3,10))
rangePair = (lo * scale, hi * scale)
hitPower = config.get('fuelExplosionHitPower',100) * scale
armorPower = config.get('fuelExplosionArmorPower',5)
```

### F121

Active protection entry and world position

```text
delta = worldPoint - unit.position
d = norm(delta)
direction = delta / d if d > f32(4e-19) else (0,0,0)
if 0 <= index < len(aps.entries):
    entry = aps.entries[index]
```

### F132

Shot failed while active protection was working

```text
if hud and unit.flags & 0x100:
    event = hudTable[190]  # hint:shot_failed_aps_working:show
    lifeTime = 3.0
```

### F120

Friendly fire warning hint

```text
if hud and unit.flags & 0x100:
    event = hudTable[149]  # hint:friendly_fire_warning
    lifeTime = 5.0
```

### F050

Unit bailout handling

```text
delayed = (state32 == 0 and kind16 != 13) or bool(flags & 0x01000014)
if not delayed:
    unit.doBailout()
```

### B097

Ground vehicle exit request

```text
if not service or not service.check(unit):
    send(F050)
```

### F075

Aircraft service fade trigger

```text
# sender
mode = 2
deadline = f32(now + 5.0)
# receiver
if flags & 0x100:
    transition = 0.5
    pending = True
# maximum blackness callback
if pending:
    pending = False
    if validAircraft and not delayed:
        send(F076)
# sender fallback
if mode == 2 and now > deadline:
    handleService()
```

### F129

Support unit activation state and catapult

```text
active, slot, catapult, switchRequest, value = fields
if 0 <= catapult < catapultCount and slotCount > 0:
    catapults[catapult].pending = False
if active and 0 <= slot < slotCount:
    slots[slot].cooldown = configuredCooldown
# per-slot update, when enabled
if cooldown >= 0:
    cooldown -= dt
# resolved support object path
if active and not (support.flagsByte & 4):
    support.stateValue = value
```

### F11E

One control-switch condition on the regular path. Player gates and current-object checks also apply.

```text
requestSwitch = field1 and field6
responsePrefix = (field1, field2, field3, field6)
```

### F123

Terrain modification patch runs

```text
while bitsLeft():
    patch = readU16LE()
    lengthStart = bitCursor()
    end = lengthStart + readU32LE()
    start = 0
    while bitCursor() < end:
        altitudeCode = readU8()
        start = (start + readVarU16()) & 65535
        count = readU8()
        for i in range(count):
            store(patch, (start+i) & 65535, altitudeCode)
    assert bitCursor() == end
```

### B12E

Terrain height comparison request

```text
if terrain and enabled and cooldownReady and player and unit:
    prepare(F12F)
```

### F12F

Terrain comparison position and two elevation grids

```text
# writer defaults 128 and 8
r = (terraformCheckIntegrityCountPoints >> 1) & 255
s = terraformCheckIntegrityPointsInterval & 255
# reader uses r and s from the prefix
assert s > 0
patchSide = (2*r)//s + 1
hmapSide = 2*(r >> 3) + 1
innerBytes = 99 + 4*(patchSide**2 + hmapSide**2)
# r=64, s=1 gives 67819 bytes
# r=64, s=8 gives 2411 bytes
```

### F038

Owner player view direction and auxiliary state

```text
# f32 arithmetic, truncation toward zero
q8 = trunc(clamp(x,-1,1) * 127)
L = 3000 if validEntry and entryType == 3 else 500
q16 = trunc(clamp(y,-L,L) * 32767 / L)
az = (1 if p & 0x800000 else -1) * (p & 2047) * pi / 2047
el = (-1 if p & 0x400000 else 1) * ((p >> 11) & 2047) * pi / 4094
direction = (cos(el)*cos(az), sin(el), cos(el)*sin(az))
index = -1 if word == 65535 else signed16(word & 0xbfff)
scalarCode = trunc(clamp(scalar,0.01,100) * f32(655.35))
if present:
    a = readU16LE()
    if a & 1:
        ref = ((a << 8) & 0xfffc00) | ((a >> 1) & 1)
    elif a & 2:
        ref = ((a << 8) & 0xfffc00) + readU8() + 2
    else:
        b = readU16LE()
        ref = (((b << 24) | (a << 8)) & 0x3ffffc00) | (b >> 6)
normalized = readU8() / 255
```

### F055

Mission outcomes by team

```text
team1, team2 = (False, False) if clearBoth else (not fail, fail)
success = (team == 1 and team1) or (team == 2 and team2)
resultCode = 2 if success else 1
```

### B0C5

Winch eligibility and scope

```text
isWinchable = bool(field1)
if field2:
    isWinchableAll = bool(field1)
# if field2 is clear, retain the prior wider flag
```

### F0DD

Ground vehicle trigger selection request

```text
request = readI32LE()
if 0 <= ((request + 1) & 0xffffffff) <= 24:
    dispatchSelection(request)
# verified implementation
# request == -1 clears currentTriggerNo
```

### F0E1

Driver and gunner replacement timer request

```text
def localDuration():
    base = crew.base
    if tableAvailable:
        values = [table[s.index] for s in crew.slots if s.signedId >= 0]
        if values:
            base = f32(f32(sumF32(values) * base) / len(values))
    return f32(base * multiplier)
def eligible(slot):
    return slot.B == 0 and slot.A != 255
if not request:
    driver.timer = gunner.timer = -1.0
elif not eligible(driver):
    driver.timer = localDuration()
elif not eligible(gunner):
    gunner.timer = localDuration()
```

### F053

Unit resupply notification request

```text
if envelope.discriminator == 255: enter_F054_builder()
```

### F08F

Indexed unit transform registration

```text
basis = identity if all_zero(q) else quaternion_basis(q)
if index >= 0: register_transform(basis, translation, index)
```

### F0D8

Map cell scalar enqueue

```text
if tag != localTag:
    i = j = 0
    if mapReady and dx != 0 and dz != 0:
        i = max(0, trunc(f32(f32(x - originX) / dx)))
        j = max(0, trunc(f32(f32(originZ - z) / dz)))
    enqueue(i, j, scalar)
```

### B068

Mission event dispatch

```text
event, a, b = field1, field2, field3
# valid side indices on this path
if event == 6 and localSide in (1, 2):
    if signedValue[a] > signedValue[3-a] and N != 1 and C > (N >> 1):
        event = 3
dispatch(event, a, b)
```

### F0E3

Unit version gated state update

```text
for record in linkedRecords:
    if record.key != key: continue
    if record.unit.version != version: continue
    applyState(record, stream, version, scalar)
```

### B091

Unit version slot registration

```text
if not (mode & 4):
    count += 1
    timer = 4
elif version == field2 and version != field3 and ensureCapacity(slot + 1):
    if not bits[slot]:
        bits[slot] = True
        count += 1
    if timer < 0: timer = 2
```

### B092

Unit version slot removal

```text
if version == field2 and slot < capacity and bits[slot]:
    bits[slot] = False
    count -= 1
    if count <= 0:
        bits.clear()
        count, timer = 0, -1
```

### B00C

Infantry sync ring update and cursor reply

```text
if first != 255 and cursor == 0:
    result = 255
else:
    cursor = second
    result = process(first, second, stream)
if result != 0: send_B001(result & 255)
```

### B00E

Replicated object batch

```text
batchWord = (count | 0x8000) & 65535
byteCount = (bodyBits + 7) >> 3
# single-object prefix
prefix = u8(0) + u16le(1) + u8(typeByte)
```

### F0B6

Cutscene timer completion and flight camera update

```text
if timer > 0:
    timer = f32(timer - dt)
    if timer <= 0 or earlyCondition: enterSendPath()
```

### F0C8

Order item request and rejection reply

```text
item = text if text is not None else ""
rejectOrder(envelope.player, item, 1)
```

### B107

AC client queue message

```text
stream, tag = entry.stream, entry.tag
```

### F103

Console command text

```text
displayText = text if text is not None else ""
```

### B01D

Aircraft and weapon change request

```text
field20 = sourceBytes[0:8] + sourceBytes[8:12]
```

### B0A8

Return stream during unit authority updates

```text
if eligible and bitLength and abs(A) < f32(0.5 * B):
    submitNested(staged)
if stagedExists: lengthWord &= 0x80000000
```

### B11D

Unit pair bitset in detection updates

```text
for j in range(min(unpackedBits, unitCount)):
    if i == j: continue
    lo, hi = sorted((i, j))
    index = hi * (hi - 1) // 2 + lo
    if index < pairCapacity:
        pairs[index] = 1 - inputBit[j]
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
