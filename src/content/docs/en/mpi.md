---
title: MPI messages and key fields
---

[Static catalog of MPI types and codec pairs](./catalog/)

For top-level **type 4** messages, read little-endian values. At the start of the packet body, read a `u16` object reference. If its low 11 bits equal `0x7FF` and the word differs from `0xFFFF`, consume a ULEB128 extension. The next `u16` is the hexadecimal message ID. **+0** starts immediately after that ID. Type 6 uses a separate dispatch table.

For the masked-width-table layout, read its relative offset at `+0` (`u16`) and the ULEB128 mask at `+2`. Visit set bits from low to high. `#n` denotes bit position n. Check that the packed fields end at the table after rounding up to a byte. Reflection payloads use the separate inner layout below, where `+2` is a `u16` count rather than a ULEB128 mask.

## Evidence and scope

**†** marks a function accepted in the audit but tentative in the index. **‡** marks an association pending audit. Names and individual field meanings may remain tentative.

## Combat and reports

| ID | Function and fields |
| --- | --- |
| `F058` | Kill report. #2 is a vehicle string with a `u8` byte length and may be empty. Mask #3 (victim) and #4 (killer) with `0x7FF` to get UIDs. The result `0x7FF` means no object. #10 and #12 may identify the weapon used and the weapon destroyed. |
| `F056` / `F157` | Critical hit / severe damage. Both carry victim UID (`+3 u16`), a role-unresolved `u32` at +5, vehicle byte length N at +9, N bytes, then attacker UID (`u16`). F056 ends with `is_fire` and `unitType` (one byte each), F157 with `unitType` alone. |
| `D0FE` / `F0C2` | Hit replay with both vehicle models, ammunition and instance keys / hit record with spatial references for both sides. |
| `F0E9` / `F133` | Hit effects / explosion notification. Match the full entity ID (EID) against weapon state. |
| `F078` † | Reward or streak. For object `0x5802`, read the token length at `+7 u8`, then the token (e.g. `hidden_kill`). Keep trailing bytes separate. |

`F09A` carries [damage model part deltas](./members/#f09a). Use the [signed inner length](../framing/) to select the plain or LZ4 branch. Timing alone cannot establish HP changes, lock-on or launch.

## Units and weapons

- `F073` and `F074` share a ground movement reader. The ID alone cannot establish replay origin. `F0DB` batches weapon positions keyed by full EID.
- `F01B` † carries a trigger byte and packed byte q. The trigger group is `q >> 4` and the requested ammunition group is `q & 15`. A request alone does not confirm a switch. Match `F01C` stop events by entity and weapon group. Repeated notifications cannot count shots.
- `F0B1` single shot. The three u8 fields select a unit weapon slot, belt index `beltIdx` and counter phase q. Check slot bounds, weapon presence and type, then require `beltIdx < beltCount`. For the selected belt, let C be the old unsigned 16-bit counter and L the signed period parameter. Compute `d = q - C % max(1,L)`. When d is nonzero, store `(C + d) & 65535`. For example, C=5, L=3, q=1 yields 4. The receiver does not reduce q again.
- `F04B` ‡ has an empty body. It is associated with unit death. Track entity destruction separately.

## Logistics

`D046` signals reload. The two `u16` fields at +3 and +5 may be group and index. Several reloads may precede one `F054` rearm notification. Ammunition quantity remains unknown.

Pair `F075` † (empty start) with `F077` † (end) by full object reference in packet order. Bits 0–2 of the end code (`+3 u8`) select empty notifications in order — `F033` repair, `F054` rearm, `F0F9` refuel. An extra `F033` precedes the end even for code zero. It cannot establish repair completion on its own.

## Mission

- `F0C3` carries start parameters. Read candidate seconds at `+3 f64`, N at `+11 u8`, then a compressed bit length of `32 × N` and `4 × N` bytes. Repeats can occur within a match. `F05D` is an optional empty end-stage notification. Fade and outcome remain unverified.
- `F028` runs a trigger action. Read a `u8`-length ASCII name, a parameter block prefixed by compressed byte count, then a `u16` array prefixed by compressed bit count. Select parameters by action name.
- `F0DF` carries weather and lighting keys such as `sunDir`, `wind` and `serverTime`. Units remain open. `F0EC` uses `name` and `action` to show or hide a hint (`show` / `hide`).

## Replay and replication

- `D039` carries deferred object construction data. The runway marker branch exposes model and direction. `D043` stores a rotation quaternion, position offset, projection scale, camera local offset and aim direction, followed by a state bit and entity reference.
- `D04A` † [Cockpit snapshot](./cockpit/) on object `0x5803`. `+2 u16 N, +4 N × (u16 index, f32 value)`.
- `F02D` on object `0x5802` begins with a compression byte. Zero leads directly to a reflection batch; checked value 1 skips two ULEB128 values and decompresses with Zstandard. Other values remain undetermined. `F0AA` starts directly with a batch; observed batches contain one record, without fixing the count at one. Read a `u16` count, then a `u16` byte length per record excluding itself. Each record begins with an object reference. Slot records are one subtype.

### D043 camera parameters and entity reference

Client 2.63.0.50 writes `FE 01` at +2, the ULEB128 encoding of mask 0xFE. Count bits from the end of the message ID with no alignment between fields. The interpretation below follows the camera update path in 2.63.0.54.

| Field | Start bit | Width in bits | Contents |
|---|---:|---:|---|
| #1 | 32 | 128 | Camera orientation q in x, y, z, w order |
| #2 | 160 | 96 | Camera position offset P along world axes |
| #3 | 256 | 32 | Dimensionless projection scale s |
| #4 | 288 | 96 | Camera local offset L with mode-dependent sources |
| #5 | 384 | 96 | Aim direction D or branch fallback |
| #6 | 480 | 1 | Independent camera flag, exact mode unresolved |
| #7 | 481 | 16, 24 or 32 | Compressed ECS entity reference |

D043 #1 and #5 can each supply a different input to [HELMET designation](../fm/designation/). Compare the camera forward axis and aim using the same owner and update. Neither determines v7 unconditionally.

**Read #7 at bit 481 for either value of #6.** Read two octets in stream order and assemble a little-endian word W. Match the following rows in order. Read extra octets and words at the current bit cursor.

| Condition | EID decoding |
|---|---|
| `W & 1` is nonzero | `((W >> 2) << 10) \| ((W >> 1) & 1)` |
| Otherwise `W & 2` is nonzero | `((W >> 2) << 10) \| (2 + read_u8())` |
| Otherwise | Set `V = W + 65536 * read_u16le()` and compute `(((V >> 2) & 0xfffff) << 10) \| (V >> 22)` using unsigned arithmetic |

EID zero is invalid and can coexist with #6 set. Nonzero references can resolve to entities such as rockets or bombs. The reference alone does not establish an aiming target. Rounding the field end up to a byte gives width-table offsets of 63, 64 and 65 respectively. The current reader and writer support the 32-bit form, which remains unobserved in the checked D043 records.

**Version scope**　For 101163, 101196, 101201 and 101233, field #7 may disagree with the EID tag rule above. Check the layout and width first. Preserve incompatible fields as raw bits without resolving an entity.

#### Reconstructing the camera

The [Python example](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d043.py) takes decoded fields with little-endian f32 components. Names are descriptive. These equations give the direct reconstruction or smoothing endpoint. Frame output also depends on camera mode and history.

```text
X = (2(x²+w²)−1, 2(xy+zw), 2(xz−yw))
Y = (2(xy−zw), 2(y²+w²)−1, 2(yz+xw))
Z = (2(xz+yw), 2(yz−xw), 2(z²+w²)−1)
E = R + P
V = (dot(X,W−E), dot(Y,W−E), dot(Z,W−E))
FOV_deg = 2 atan(1/s) × 180/π
D = (cos(a)cos(b), sin(b), −sin(a)cos(b))
```

**Orientation and view**　X, Y and Z are columns of the camera-to-world matrix. Z points forward. For a unit quaternion, V is the rigid inverse applied to world point W. The matrix path uses identity for an all-zero quaternion. q and −q describe the same rotation.

**Origin**　The writer subtracts the selected origin R from the camera world position. One branch uses unit position U. Another computes R between two timestamped positions. With a separate reference, the reader forms P+R−U and adds U at output. Otherwise it uses P+U. Leave unresolved references unresolved. Some paths smooth the offset and scale, for example s′=s₀+t(s−s₀).

**Projection**　For positive s, 1 gives 90° and 2 gives about 53.13°. A pinhole model gives s·component/depth on the corresponding normalized axis at positive depth. This single-axis relation follows from the FOV. Viewport dimensions, axis selection, clipping and pixel coordinates require more information.

**Local offset**　Field #4 has independent storage. The camera can supply it directly. The fallback uses the unit basis B, internal camera position C and correction F. Modes 18 and 19 use B⁻¹(C+F−U). The other checked branch uses B⁻¹(C+F). An alternate local vector can override this before recording. Field #2 alone does not supply C and F. Do not add L again to E.

**Aim**　a and b are the stored yaw and pitch inputs in radians before display sign changes. The angle path runs when enabled or when the checked type code is 3 or 5. Otherwise D defaults to (1,0,0), which is also a possible active direction. D can diverge from Z and does not identify a locked object.

**Defaults and gates**　The checked writer skips submission at camera state byte 0. When that byte differs from 1 it prepares q=(0,0,0,1), P=(1,1,1), L=(0,0,0), a clear flag and a zero reference. Later gates still apply. The writer reads s separately without a guaranteed constant. Omitted fields retain their destination values on the checked reader path. Replay application also checks cache readiness and an object version.

### Reflection inner payloads in `F02D`, `F0AA`, and `D136`

For 2.63.0.54, see the [D136 and D137 record boundaries](./members/#d136). The historical sample below only exercised the compressed D136 path.

Reflection records in all three messages share one field-sequence layout. `F0AA` enters the batch directly. For `F02D`, flag 0 enters the batch directly, and the checked value 1 uses the compression envelope; other flag values remain undetermined and must not be assigned to either branch. The envelope reads two ULEB128 values for the compressed and decompressed byte counts, followed by a Zstandard frame; its output is the batch. In the 101431 sequence, the checked first byte of `D136` is 1, followed by the same two lengths and decompression; other first-byte values remain undetermined. A batch starts with a `u16` count. Each record starts with a `u16` byte length excluding that length field, followed by an object reference and the inner payload described here.

Record boundaries and object identity are separate constraints. A batch contains exactly the declared number of records, and each record consumes exactly its declared byte length. The cursor must finish at the end of the batch payload; a truncated record, overrun, or unconsumed trailing bytes do not form a valid batch. A single-record batch is valid, and the count is not fixed to one.

An extended object reference denotes an index together with a generation. Short references use a separate namespace. Matching an index alone is insufficient, and records with different generations must not be merged into one entity even when their payloads are identical. A full reference may be assigned again after destruction, so it identifies a lifecycle only together with packet order. Track creation and destruction and bind each observation to the episode that is live at that point. Several episodes with the same reference are distinct identities. An unresolved reference remains unattributed; equal payload content cannot bind it retrospectively. Widely repeated widths or values do not override these identity rules or establish a fixed meaning for a field index.

The inner payload is laid out from byte zero as follows. Within each byte, the bitstream is read from the most significant bit to the least significant bit. Widths belong to each record, not permanently to an index or even to one lifecycle: the same index may use different widths in different records of the same live episode.

- Bytes 0–1 hold the width-table offset `off` (little-endian `u16`). Bytes 2–3 hold `cnt` (little-endian `u16`). The field count is `n = cnt & 0xFFF`, and the width of each index item is `b = cnt >>> 12`. A valid record requires `0 < n < 255`, `b > 0`, `off >= 4`, and `off` within the payload; the index-region start must be no earlier than bit 32.
- The width table starts at byte boundary `off` and continues to the end of the payload. Entries are packed consecutively in bits. Read a 3-bit code: `1→1`, `2→8`, `3→16`, `4→32`, `5→64`, `6→96`, or `7→128`, in bits. Code `0` is followed by a ULEB128 giving a custom width. After all `n` entries, rounding up to a whole byte must land exactly at the payload length.
- The index region is `M = ceil(b × n / 8)` bytes long and occupies byte range `[off - M, off)`, immediately before the width table, so its start is also a byte boundary. Item `i` occupies `b` bits and corresponds to width-table entry `i`. Read each index in groups of up to eight bits. The first bit read in a group is its most significant bit. Add each group shifted by `2^(8j)`, so earlier groups occupy less significant positions.
- Field data starts at byte 4, bit 32, and occupies the widths listed in the table in order, without per-field byte alignment. Padding between the end of field data and the start of the index region must satisfy `32 + Σwidth ≤ 8 × (off - M)`. For a 64-bit field, the requirement is only to preserve all 64 raw bits without precision loss; reading or comparison must not lose low bits through a floating-point value with only 53 bits of exact integer precision. Its numeric type and meaning remain open. Unused bits at the end of the final index byte and the padding above were observed as zero in the checked records. The evidence does not establish a mandatory zero rule, so nonzero values alone do not make a record invalid; retain them for separate review.

Validate `off`, `cnt`, the width table, index region, and data region together in all three messages. The indices locate fields and their values, but the set of identifiers or how often values change cannot establish whether that set means presence, refresh, or delta.

### Property selection in F02D and F0AA

On the shared single-record path in 2.63.0.54, the writer visits descriptors in object list order. Let f denote property flags, I the inclusion mask and E the exclusion mask. Each mask has its own all-bits switch.

```python
def matches(f, mask, require_all):
    return mask != 0 and ((f & mask) == mask if require_all else bool(f & mask))

def selected(f, I, E, all_i, all_e):
    return (not (f & 2) and not matches(f, E, all_e)
            and (I == 0 or matches(f, I, all_i)))
```

The examined caller uses I = 1 and E = 0 with clearing enabled. A property must have pending bit 0 set and skip bit 1 clear. Flags 1 qualify and flags 3 do not. No eligible properties means no record for this object. In clearing mode the writer clears bit 0 after each selected callback. It clears object flag 0x10 only if a second pass over all descriptors finds no pending bit. Skipped properties can keep the object pending. Disabling clearing suppresses both operations. Clearing does not imply acknowledgment.

Indices come from descriptor ID bytes in list order. Do not sort them. The index width is `max(1, max(indices).bit_length())`. Each field width is the bit cursor after its callback minus the cursor before it. Pair indices and widths by position. The selection flags do not form a separate wire mask. An omitted property supplies no new value. Do not reset it to zero on that basis. Names still require the object type and property registration.

**Version boundary**　The [Python batch reader](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py) takes an unwrapped batch in `read_reflection_batch(batch, version)` and returns raw reference words, extension bytes and field records. In checked 101279 and 101286 samples, a word other than 0xFFFF with bit 0x0400 set is followed by bytes through the first byte with a clear high bit. Other supported versions read the extension when the word differs from 0xFFFF and its low 11 bits are all set. Only the legacy length boundary is verified. The extension identity remains unresolved. Do not probe alternative offsets across versions.

### Reflection properties by object

The [property index](/WRPL-Protocol/mpi-reflection.json) describes 2.63.0.54. Resolve object identity, lifetime and version before looking up an index. Short references are hexadecimal. Group titles describe usage. Only MPlayer is identified here as a native class name. Its short reference is `(0x7000 | player_id) & 0xffff`. The 70xx lookup covers byte-sized player slots. A prefix alone cannot prove identity. In scripts, ownedByPlr points to a player entity whose base_player_id provides the player number. Entity and account IDs cannot substitute for that number.

The number after raw gives the little-endian bit width, with signedness left open. f32 denotes a little-endian single and bool1 denotes one bit. block720 carries a 90-byte block. Do not interpret the entire uid block as a 64-bit account. Preserve raw bits for custom entries. A dummy name can represent a composite callback. Do not apply this table to 101345 or earlier. Retain the raw 32 bits of player #27 in 101356. Check historical layouts field by field.

**Receive and update**　Look up each ID on the object's descriptor list. Skip an unknown ID by its declared width. Mark a matching descriptor with temporary flag 0x80. A zero callback result logs a diagnostic and advances the current cursor by the declared width before continuing. A successful callback consuming a different width fails the object read. Do not assume rollback of earlier assignments. Success with 0x80 still set marks 0x04. Cleanup clears both bits. On assignment, object or descriptor flag 0x02 suppresses new pending entries. Marking an already pending entry does not enqueue it again. Notification callbacks have separate flag checks.

**Player fields**　#9 team passes eight bits to the team setter. It compares the old value before notifying and storing a change. B0B7 can also update #17 brokenSlots and #20 ownedSlots. Test zero-based slot i with `(mask >> i) & 1`. Apply both update sources in packet order.

**#32 stateRefl**　The writer packs `u16((aux << 8) | state)`. The low byte carries state. Local checks precede the ordinary update branch. An unchanged low byte leaves the auxiliary value alone. On a state change, the first update with initialization bit 0x2000 clear stores zero for the auxiliary value. Subsequent changes apply the high byte. The branch sets the initialization bit and invokes state change processing. The high byte's purpose remains unresolved. Descriptor parameter 8 does not give the wire width here.

**unitRef**　Current player callbacks for #27, #34–37 and #46 encode unit references. Assemble little-endian integer x from the field bytes. If bit 0 is set, read 16 bits with index x >> 2 and generation (x >> 1) & 1. If the low two bits equal 2, read 24 bits with index (x >> 2) & 0x3fff and generation (x >> 16) + 2. Otherwise read 32 bits with index (x >> 2) & 0xfffff and generation x >> 22. Use `decode_reflected_unit_ref(field.bits)`. The outer reflection object reference uses a separate format.

| Short reference and use | ID | Native property | Encoding |
|---|---:|---|---|
| 70xx · MPlayer | 2 | `uid` | block720 |
| 70xx · MPlayer | 3 | `invitedNickName` | custom |
| 70xx · MPlayer | 4 | `nickLocKey` | custom |
| 70xx · MPlayer | 5 | `clanTag` | custom |
| 70xx · MPlayer | 6 | `title` | custom |
| 70xx · MPlayer | 7 | `publicFlags` | raw32 |
| 70xx · MPlayer | 8 | `decals` | custom |
| 70xx · MPlayer | 9 | `team` | team8 |
| 70xx · MPlayer | 10 | `countryId` | raw8 |
| 70xx · MPlayer | 11 | `memberId` | raw16 |
| 70xx · MPlayer | 12 | `customState` | custom |
| 70xx · MPlayer | 13 | `score` | raw16 |
| 70xx · MPlayer | 14 | `dummyForSupportPlanes` | custom |
| 70xx · MPlayer | 15 | `dummyForCrewUnitsList` | custom |
| 70xx · MPlayer | 16 | `disabledByMatchingSlots` | raw32 |
| 70xx · MPlayer | 17 | `brokenSlots` | raw32 |
| 70xx · MPlayer | 18 | `wasReadySlots` | raw32 |
| 70xx · MPlayer | 19 | `spareAircraftInSlots` | raw32 |
| 70xx · MPlayer | 20 | `ownedSlots` | raw32 |
| 70xx · MPlayer | 21 | `classinessMark` | raw8 |
| 70xx · MPlayer | 22 | `timeToRespawn` | f32 |
| 70xx · MPlayer | 23 | `timeToRespawnInCoop` | f32 |
| 70xx · MPlayer | 24 | `forcedRespawn` | bool1 |
| 70xx · MPlayer | 25 | `timeToKick` | f32 |
| 70xx · MPlayer | 26 | `guiState` | raw8 |
| 70xx · MPlayer | 27 | `spectatedModel` | unitRef |
| 70xx · MPlayer | 28 | `dummyForCountUsedSlots` | custom |
| 70xx · MPlayer | 29 | `dummyForSpawnCosts` | custom |
| 70xx · MPlayer | 30 | `dummyForSpawnDelayTimes` | custom |
| 70xx · MPlayer | 31 | `dummyForKillStreaksProgress` | custom |
| 70xx · MPlayer | 32 | `stateRefl` | state16 |
| 70xx · MPlayer | 33 | `squadScore` | raw32 |
| 70xx · MPlayer | 34 | `ownedUnitRef` | unitRef |
| 70xx · MPlayer | 35 | `controlledUnitRef` | unitRef |
| 70xx · MPlayer | 36 | `supportUnitRef` | unitRef |
| 70xx · MPlayer | 37 | `wreckedPartShipUnitRef` | unitRef |
| 70xx · MPlayer | 38 | `dummyForRoundScore` | custom |
| 70xx · MPlayer | 39 | `dummyForPlayerStat` | custom |
| 70xx · MPlayer | 40 | `dummyForFootballStat` | custom |
| 70xx · MPlayer | 41 | `realNick` | custom |
| 70xx · MPlayer | 42 | `squadronId` | raw32 |
| 70xx · MPlayer | 43 | `forceLockTarget` | custom |
| 70xx · MPlayer | 44 | `cachedIsAutoSquad` | bool1 |
| 70xx · MPlayer | 45 | `nickFrame` | custom |
| 70xx · MPlayer | 46 | `missionSupportUnitRef` | unitRef |
| 70xx · MPlayer | 47 | `missionSupportUnitEnabled` | bool1 |
| 70xx · MPlayer | 48 | `rageTokens` | raw16 |
| 70xx · MPlayer | 50 | `numFreeSpareUsed` | raw32 |
| 70xx · MPlayer | 51 | `spawnScoreOverflow` | raw32 |
| 5801 · Respawn and countdown | 2 | `timeToStayInRespawn` | f32 |
| 5801 · Respawn and countdown | 3 | `countDownTimer` | f32 |
| 5801 · Respawn and countdown | 4 | `state` | raw8 |
| 5801 · Respawn and countdown | 5 | `defaultTeam` | raw8 |
| 5804 · Battle and environment | 2 | `lastSuperArtilleryTime` | f32 |
| 5804 · Battle and environment | 3 | `battleAreaChangeTime` | f32 |
| 5804 · Battle and environment | 4 | `battleAreaChangeToId` | raw32 |
| 5804 · Battle and environment | 5 | `useCustomSuperArtillery` | bool1 |
| 5804 · Battle and environment | 6 | `timeLeft` | raw16 |
| 5804 · Battle and environment | 7 | `dummyForBombingEvent` | custom |
| 5804 · Battle and environment | 8 | `customState` | custom |
| 5804 · Battle and environment | 9 | `forcedMapCellsAir` | raw8 |
| 5804 · Battle and environment | 10 | `forcedMapCellsGround` | raw8 |
| 5804 · Battle and environment | 11 | `dummyForUnlimitedControlEvent` | custom |
| 5804 · Battle and environment | 12 | `waterWindStrengthClamp` | custom |
| 5804 · Battle and environment | 13 | `weatherEffectsDummyVar` | custom |
| 5804 · Battle and environment | 14 | `dummyForExitZonesSettings` | custom |
| 5804 · Battle and environment | 15 | `dummyForMapTimers` | custom |
| 5804 · Battle and environment | 16 | `totalDomTeam` | raw8 |
| 5804 · Battle and environment | 17 | `totalDomTime` | raw16 |
| 5804 · Battle and environment | 18 | `totalDomMult` | raw8 |
| 7800–7802 · Team scoring | 2 | `score` | raw16 |
| 7800–7802 · Team scoring | 3 | `tickets` | raw16 |
| 7800–7802 · Team scoring | 4 | `orderCooldownTotal` | raw32 |
| 7800–7802 · Team scoring | 5 | `orderCooldownLeft` | raw32 |
| 7800–7802 · Team scoring | 6 | `spawnScore` | f32 |
| 7800–7802 · Team scoring | 7 | `roundScore` | f32 |
| 5805 · Race | 2 | `dummyVarForEnabledRanges` | custom |
| 5805 · Race | 3 | `dummyVarForPenaltyTime` | custom |
| 5805 · Race | 4 | `raceRefTime` | f32 |
| 5808 · Team ratings | 2 | `teamAvgEloRatings` | custom |

### Extended references and entity lifetimes

The [extended property index](/WRPL-Protocol/mpi-reflection-extended.json) groups descriptors by constructor. The [Python history example](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection_history.py) takes decoded creation and destruction events and extended references. These lookup rules describe 2.63.0.54. Older layouts can allocate different numbers of generation bits.

1. Exclude null reference 0xffff. If the low 11 bits of word w are all ones, read ULEB128 extension h. Retain route `w >> 11`. This path rejects h equal to 0 or 0xffffffff.
2. The ten-bit layout was checked on 101387, 101404, 101421 and 101431. Earlier files may use eight generation bits. The transition version is unknown. Look up slot `i = h >> 10` and compare generation `g = h & 1023`. Reject invalid slots, out-of-range indices and stale generations. The variable-length ECS construction encoding is separate.
3. ECS controls 0x24 and 0x25 create entities in plain and compressed form. Control 0x26 destroys them. Use packet order and a half-open interval from creation up to destruction. Even a full key can recur. Include replay identity, i, g and creation ordinal in a persistent identity. Carry templates and live objects across contiguous parts. Preserve uncertainty across gaps.
4. The key identifies the host. The route selects the receiving object. Resolve property indices within that object. Template additions do not imply another creation. Verify the actual class from template or constructor evidence.

| Decimal route | Receiver | Groups |
|---|---|---|
| 0 | Host passing the aircraft check | unit and aircraft |
| 1 | Host passing the ground or surface check | unit and surface, then tank or ship only for a confirmed subclass |
| 2 | Host with category value 7 | Dedicated mapping unresolved |
| 12 | Aircraft subobject | Separate property table unresolved |
| 13 | Secondary lookup by entity handle | May fail |
| 16, 17 | Aircraft or surface damage object | damage |
| 18 | Reflection handler object | handler |
| 25 | Vehicle control-related object | Separate property table unresolved |

**Deferred processing**　When buffering is enabled, a missing receiver can lead to a queue ordered by `(h << 32) | w`. Creation processing selects entries by h and resolves the receiver again using w. Internal tag 0x20000000 selects reflection processing and 0x10000000 selects nested messages. Neither belongs to the original field. Keep pre-creation observations separate from live updates. Application requires successful lookup and callback processing. Do not automatically transfer late updates to a new generation.

**State updates**

- Host #20 `dummyForUnitFlags` writes 32 bits. Merge with `new = (old & 0xC1323D31) | (wire & 0x3ECDC2CE)`. A clear 0x10000 bit in the result clears an associated cache. Eligible objects also compare `bool(flags & 0x01000014)` before and after the merge and may notify on change. Only 0x04 within that test mask can change through this merge. #21 `lowRateUnitFlags` is separate.
- Surface #114 `sensorsExRefl` is an eight-bit value initialized to 0xff. After storing it, this path notifies only when `value < 128`. The byte alone does not identify radar lock, a sensor slot or a contact count.
- Aircraft #68 is `repairTimer` and surface #68 is `underwaterTime`. Both use f32. Tank #134 is `irProjectorEnabled` and ship #134 is `periscopeCanBeEnabled`. Both use one bit. Width cannot resolve either ambiguity.

The index separates native names from codecs. Raw values retain the stated bit width. Custom entries still need their own callback interpretation. Check the version independently.

### Timing of deferred reflection

**Each key retains arrivals in order.** In the 2.63.0.54 extended path a failed primary lookup can return a buffering object when deferral is enabled. Route 13 also supports deferral on secondary lookup failure. Do not enqueue every type mismatch or null reference.

- Look up `K = (uint64(h) << 32) | w`. Preserve the previous buffer. For L existing bits and n payload bytes, `L′ = 8 × ceil(L / 8) + 40 + 8n`. Append 0xff, little-endian u32 `0x20000000 | n`, then the body. These five header bytes belong to memory only. Do not consume extra bytes from WRPL.
- Creation visits the contiguous group for h in ascending unsigned w order. Resolve each w again with deferral disabled. For an available receiver, read successive length-delimited bodies and dispatch reflection separately from nested MPI. Given A₁, B₁, A₂ with wA below wB, normal delivery is A₁, A₂, B₁. Global arrival order across routes is not guaranteed.
- A resolved receiver detaches the stream before callbacks. The drain removes only empty entries for h. An unresolved receiver skips delivery and its nonempty buffer may survive until cleanup. Creation failure and object cleanup can purge all routes for h while preserving other generations in the slot. No elapsed-time expiry check was found in these append, drain and purge paths. This does not establish unlimited retention.
- Track receipt, creation and application separately. Apply property-specific callbacks on successful dispatch. For example, #114 receiving 1 followed by 255 notifies on the first write and only stores the second. Keeping the final value alone loses the notification. A pre-creation observation proves neither buffering nor successful delivery.

### Attached objects and inherited properties

[Supplemental index](/WRPL-Protocol/mpi-reflection-routes.json) · [Python decoders](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection_routes.py)

Resolve the entity lifetime before selecting the receiver from the reference word. All three routes below carry property **#2**. Widths start at the property body. Multibyte integers are little-endian. These paths refer to 2.63.0.54. Check boundaries on older recordings.

| Route | Registered name | Update unit |
|---|---|---|
| 12 | `dummyVarForEmitters` | Indexed aircraft effect writes and four state words |
| 13 | `dummyVarForEvents` | 32 UnitFx effect slots |
| 25 | `dummyVarForAmmoPartsMask` | Weapon controller ammunition-part enable masks |

#### 12 · Aircraft effect emitters

Read u8 N, then N u32 values and four u32 state words, totaling `136 + 32N` bits. For each value, `index = word >> 7` and `value = word & 127`. The writer scans 163 entries. Flag 0x10 selects all entries, otherwise only dirty entries are sent. Skip out-of-range targets and retain omitted indices. Even N=0 carries the trailing words.

The first three words use 16+16, 16+16 and 10+10 bits. The last uses bit zero. For finite inputs, positive state sets a bit. The reader reconstructs 2147440000.0 for on and 0.0 for off. The large value acts as an enable marker. A later path compares local effect state before starting or stopping effects. These visual emitters do not establish radar emission.

#### 13 · UnitFx slots

Read one presence bit per slot from 0 through 31, immediately consuming each present body. The writer omits out-of-array slots and negative preset IDs. Each present slot carries an extinguishing bit, 32-bit preset ID, 16-bit auxiliary value, three f32 values, 24-bit direction, u8 bit count M and M extra state bits. Total width is `32 + Σ(177 + M)`. Absent slots participate in cleanup. A changed preset or auxiliary value, or an extinguishing flag, enters stop handling. Repeated presence alone does not count new events.

Decode direction as little-endian u24 q. Angles are in radians. These equations use real arithmetic for clarity. The native path uses single precision.

```python
yaw = (1 if q & (1 << 23) else -1) * (q & 2047) * pi / 2047
pitch = (-1 if q & (1 << 22) else 1) * ((q >> 11) & 2047) * pi / 4094
```

For a mapped extra effect with a valid preset, let t be the single-precision local clock, E the previous expiry and D the preset duration. Keep E when the incoming bit equals `t < E`. Otherwise set E to `f32(t+D)` for on or −1 for off. Repeated on bits do not extend an active timer. The body alone cannot supply the prior expiry, clock or duration.

#### 25 · Ammunition parts

Read low-group-first variable u16 weapon slots until 65535 (ff ff 03). Each ordinary slot carries a similarly encoded bit count L and exactly L bits. The next group may be unaligned. A terminator alone writes no parts. Preserve group order.

The writer derives masks from weapon part mappings and damage flags. Resolve the local mapping on receipt. For a valid part, replace flag 0x02 with `new = (old & 0xfd) | (enabled << 1)`. Changes enter the corresponding update path. Reconstruct the local bitmap using engine bit order. The example preserves wire bits. These masks do not count ammunition.

#### Body inheritance

Resolve each component of composite templates. `rail_wagon` inherits `simple_tank` and uses tank storage, including in `unit_loader+rail_wagon`. The first template alone cannot select the receiver. `simple_ship` uses ship storage. For route 1 consult registered descriptors on the common unit, surface base and concrete subclass. Width alone cannot separate tank and ship properties sharing an ID.

#### Historical properties and unknown-ID handling

These IDs occur in older records and disappear in stages. A dash means comparable body records were available without this ID. Sample boundaries do not establish an exact removal build or a server-only role.

| Receiver and ID | Observed bits | 101387 | 101404 | 101421 | 101431 |
|---|---|---|---|---|---|
| Unit #6 | 8 | Yes | Yes | Yes | — |
| Unit #44 | 32 | Yes | Yes | — | — |
| Surface #107 | 16, 80, 144, 272, 1104 | Yes | — | — | — |
| Surface #108 | 32 | Yes | — | — | — |

Across each adjacent sample group there are records with the same template and route whose remaining property order and widths match exactly after removing the corresponding IDs. The recovered constructor tables for both 2.63.0.54 client builds lack all four IDs. This supports a historical layout change. The original names, historical producers and business effects remain unresolved.

**Historical #107 length**　Some tank bodies in 101345, 101356, 101359 and 101374 exceed 16 bits. All observed bodies satisfy `bits = 16 + 64 × first_u8`. Use this as a cross-check only. It does not establish the arrangement or meaning of the remaining byte and 64-bit portions.

**Reading and state**　Bound the record first. Look for the ID in the actual receiver's descriptor chain. On a miss preserve the ID, declared width and raw bits, then advance with `cursor += declared_bits` without byte alignment or a property callback. Absence does not clear prior state. On a hit, a successful callback must consume the declared width or the reader fails. Cleanup restores the saved record end cursor and clears temporary flags. An offline reader should stop the record on an out-of-bounds declaration.

Scope the table to the listed receivers. Never blacklist these IDs globally or borrow names from other receivers.

### Custom callbacks and state updates

Select by receiver and property ID. V16 and V32 are unsigned variable integers with low seven-bit groups first. Multibyte numbers are little-endian. 1b denotes one bit. These paths refer to 2.63.0.54. Check older versions separately.

[JSON](/WRPL-Protocol/mpi-reflection-updates.json) · [Python](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection_updates.py)

| Receiver and ID | Name | Layout | Update rule |
|---|---|---|---|
| unit #2 | `dummyVarForCrewLayout` | `u8 N → V16, F:1, N × (8+1+1+32F), u32` | Stop after zero N. Otherwise update crew entries in order. F enables one float per entry. |
| unit #5 | `dummyVarForMissionAddText` | `2 × (V16 L + L bytes)` | Replace two mission strings in sequence. A second-string failure does not undo the first. |
| unit #11 | `dummyForDeathInfo` | `u8,u8,u16,1b,1b` | Replace reason, reasonInner, report UID (0xffff is null) and two flags. Local production sets 1 s for reason 4 or 12 s otherwise. The timer is not transmitted. |
| unit #12 | `lastContactFrom` | `96 bits` | Compare and replace each contact endpoint separately. Frame unresolved. |
| unit #13 | `lastContactTo` | `96 bits` | Compare and replace each contact endpoint separately. Frame unresolved. |
| unit #15 | `repairAssistee` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| unit #16 | `repairAssistant` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| unit #30 | `killer` | `u64,u16,V16 L,L bytes` | Composite killer record with handle and text. Later writes can revise it. |
| unit #45 | `extinguishAssistee` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| unit #46 | `extinguishAssistant` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| unit #54 | `brokenTurretDriveJammedTime` | `64 bits` | Compare raw bytes before replacing. Component units unresolved. |
| surface #126 | `dummyVarForRearmState` | `24 × (u8,f32,u8,u8)` | Overwrite rearm slots in order. Memory padding is omitted. |
| surface #127 | `dummyVarForIndependentRearm` | `u32 N,N × f32` | Rebuild the independent rearm array by count. |
| tank #135 | `dummyVarForTerraform` | `1b,1b,f32 d` | Overwrite terrain-work state. A positive finite d derives a deadline from the current clock. |
| tank #137 | `dummyVarForWeaponCooldown` | `u32 N,N × (i32 i, [f32 a,f32 b] if i≥0)` | Overwrite two floats per indexed weapon. Skip absent or out-of-range slots. |
| tank #138 | `dummyVarForTrackDamage` | `1b,1b` | Overwrite both track flags. With nonzero UID each zero can enqueue again. |
| ship #148 | `dummyVarForPatches` | `V32 N,N × (u32,V32,V16,3×i16,24b,1b)` | Rebuild the patch list, then apply entries. The final bit tests positivity. |
| ship #152 | `dummyVarForCrewLayoutInit` | `u16` | Zero-extend into an available linked object. Otherwise consume only. |
| ship #154 | `dummyVarForCapturers` | `u8 N,N × unitRef` | Release the previous capturer list before reading references. Zero count clears it. |
| aircraft #89 | `childUnit` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| aircraft #90 | `parentUnit` | `unitRef: 16/24/32` | Update assistance or parent/child links. Equal IDs skip notification. Notify before commit on change. Preserve width conflicts. |
| aircraft #92 | `droppedPlaneYawPitch` | `64 bits` | Compare raw bytes before replacing. Component units unresolved. |
| aircraft #93 | `dummyVarForCrashDeformImpacts` | `u8 N,N × 64 bits` | Rebuild impact records as a batch. A suppression flag selects consume-only handling. |
| damage #3 | `dummyVarForDamagedStateReflection` | `u8 H,i16 N,N × (16(H&1)+8)` | Dense or indexed patch. Changed mapped nibbles mark dirty state and may trigger events. |
| damage #4 | `dummyVarForDecorMask` | `u8,V16 L,L bits` | Call setVisualNodeState only for changed bits. A mismatched leading tag skips application. |
| damage #5 | `dummyVarForEnergyShieldHits` | `u8 + 4 × (5 × 32 bits)` | Four slots named for shield hits. The reader ignores the tag. Replace the oldest float timestamp. Equal values can still notify. Native only, no observed body. |
| handler #2 | `reflectionHandlerVariable` | `u32 0x42555453` | Write constant STUB and discard on read. No event is implied. |

#### Replaying repeated writes

- **Commit gates**　The common reader temporarily sets 0x80 on a selected descriptor. Testing registration flags alone can produce a consume-only result. Eligible raw blocks and references update on change. Flags intersecting 0x820 can notify before commit. An unchanged reference does not refresh its local version. Preserve conflicting width tags without borrowing bits from the next field.
- **Partial patches**　For damage #3, use consecutive i starting at zero when H bit 0 is clear. Otherwise read i16 i before each byte. Map its low and high nibbles through entries 2i and 2i+1. For valid mapped slot j, set s=4×(j&1) and replace the addressed nibble with `new=(old & ~(15<<s)) | (value<<s)`. Equal values may still refresh cache. A change marks dirty state and notifies. A nonnegative associated event ID enables the event call. The wire index cannot substitute for the object map.
- **Timers**　On the ordinary surface #126 update path state 2 uses `D−E−dt` and states 0/1 use `R−dt`, with base duration D, elapsed amount E and prior remainder R. New #127 timers start at −1. Negative values take a separate path. Do not subtract local time twice when applying a snapshot. For finite positive d, tank #135 derives `deadline=f32(clock64+f64(d))`. Nonpositive d skips this write. Tank #137 emits −1 for an empty slot. Other slots carry an index and two floats. With the gate enabled and a in [0,bound], a flag is set. This branch does not clear it.
- **Repeated events**　Any nonzero damage nibble in a component group can set its #138 flag. A separate local path checks a rising edge. The receiver queues on current zero bits. Aircraft #93 packs three 13-bit sign-magnitude values with magnitude min(trunc(128×abs(x)+0.5),4095). Restore the sign and multiply by 32/4095. The time component uses `q=clamp(trunc(256t+0.5),0,255)` and decodes to `q/255`. Absolute units remain unresolved.
- **Ship patches**　The second variable number per #148 entry uses `trunc(clamp(x,0,20)×65535/20)`. Each vector component uses `trunc(clamp(x,−500,500)×32767/500)`. Apply reciprocal scales to reconstruct. Round each multiply and divide to single precision. Preserve the following 24 bits and final flag.
- **Drain limits**　An unresolved receiver leaves its key available for retry while other routes proceed. Callback failure does not ensure retention. A zero-length record ends that key early. Drain success cannot certify per-field application.

## Reading one reflection record

A dependency-free Python reference reader is provided in `examples/python/reflection.py`, with synthetic tests in `examples/python/test_reflection.py`. From `examples/python`, run:

```sh
python -m unittest test_reflection
```

- `read_reflection_fields(record) -> str` accepts `bytes`, `bytearray`, or `memoryview` containing one inner record with its object reference already removed. It returns the field-data bits concatenated in width-table order.
- `read_reflection_record(record)` returns the same bit string together with indices, widths, exact unsigned integers, index-tail bits, data padding bits, and bit offsets. `iter_fields(record)` yields the individual fields.
- Malformed input raises `ReflectionFormatError` with a stable `code`.

The synthetic stripped record below has one 8-bit field at index 4 with raw value `0xA5`:

```python
from reflection import iter_fields, read_reflection_fields, read_reflection_record

# Synthetic stripped record: one 8-bit field at index 4 with raw value 0xA5.
record = bytes.fromhex("06 00 01 30 A5 80 40")
parsed = read_reflection_record(record)
print(read_reflection_fields(record))  # 10100101
print(parsed.widths, parsed.indices)  # (8,) (4,)
print([(field.index, field.width, field.value) for field in iter_fields(record)])  # [(4, 8, 165)]
```

Keep these boundaries in mind:

- Parse batches, record lengths, object references, and compressed envelopes before calling the reader. It does not resolve identity, lifecycle, compression, or field semantics.
- Bits are read most-significant first within each byte. Fields and width-table entries are not byte-aligned. Each index item is assembled from groups of up to eight bits, starting with the least significant group.
- Preserve field bits directly. A 64-bit field must not pass through a floating-point value with only 53 bits of exact integer precision.
- Nonzero data padding and unused index-tail bits are retained for separate review. Their presence alone does not invalidate a record.
- Indices and values are structural data. Repeated widths or values do not establish presence, refresh, delta, or a fixed meaning for a field index.
