---
title: MPI send conditions
---

The [bilingual JSON](/WRPL-Protocol/mpi-triggers.json) includes meanings, [recording predicates](../replay/) and submission evidence. Native paths refer to 2.63.0.54 and scripts and mission settings to 2.63.0.47. **Submit** means a constructed message reaches the local dispatcher. **Construct** means only construction has been identified. Neither guarantees recording. Other callers may have different requirements.

## Timers and transitions

- **D146 and D178** use check periods P of 0.1 and 1 second respectively. Let f round to float32 and r = f(previous timer − step). If r ≥ 0, retain r and skip the check. Otherwise store max(0, f(r + P)) before checking device or unit conditions. Add only one period per update. These are check periods, not message rates.
- **D146** additionally requires device checks and a nonempty encoded stream. With canonical boolean slots, zero valid hands suppresses transmission. For n equal to one or two valid hands the inner byte count is 1 + 99 × n. Hangar hand emulation covers only one path.
- **D178** skips null objects and units whose state intersects mask 0x1000014. Aircraft presence alone cannot establish a fuel update.
- **D03F** uses 1[T ≥ 0] for finite timer T. Only a change from the cached bit updates the cache and submits the message. Zero remains on the set side. F0B6 has a separate termination path.
- **F115** requires the role flag in a network session on the inspected race path. For a positive previous timer compute t = f(previous timer − step). If t < f(reference × 0.5) and the one-shot flag is set, clear it and submit. Equality does not trigger. The receiver sets a separate local countdown to 5. This does not establish the sender reference. Mission templates use beginRaceMode. The HUD checks GT_RACE and race information visibility for RaceTimeUpdate. These display checks do not establish F115 submission.
- **F0E7 and F0E8** share a path requiring both comparison values to reach the same threshold. A clear selector chooses F0E7 and a set selector F0E8. Physical units remain unresolved.
- **F143** is associated with the registered editor action missionSetBenchmarkMode. Setting false can itself be an action. A registered setting, a disabled feature and an absent notification are distinct observations.

## Conditional construction and forwarding

**F02D and F0AA** share a constructor path. After the entry checks, the low selector byte chooses both the ID and the virtual table. Dispatch requires a nonzero result from the payload helper. The initial headers below apply to this path. Other batch paths can produce different counts.

| Low selector byte | ID | Initial bytes | Replay decoding |
|---|---|---|---|
| Zero | F02D | `00 01 00` | Read a wrapper flag. For 0 continue directly. For 1 read compressed and original lengths and decompress with Zstandard |
| Nonzero | F0AA | `01 00` | Read the little-endian u16 count directly, without a wrapper flag |

In both cases the record area starts with a little-endian u16 count. Each record has a little-endian u16 byte length followed by that many bytes. The length excludes its own field. F02D can carry one record too. The leading 01 of F0AA belongs to the count.

**B0BA and B0B4** share a virtual table. The caller passes the message object and payload buffer to a helper for dispatch. Preserve the original ID. The index marks this path with delegatedDispatch.

**Playback forwarding** reuses decoded objects. Normal playback sets internal source FE. A separate selective playback path forwards only D039. Both convert milliseconds to seconds using t = ms × 0.001. The ID restriction applies only to the selective path. Other receive paths set FA before testing a message predicate or obtain a source byte from the stream. Keep internal source tags outside the body. Forwarding alone does not establish local production.

## Batch dispatch and stack objects

The [direct dispatch index](/WRPL-Protocol/mpi-dispatch.json) covers the MPI catalog. Its three flags indicate a matching ID and virtual table on the stack object passed to local dispatch, dispatch inside a loop, and a table address loaded outside that loop. Each flag needs only one matching path. False means no witness was found. Delegated calls, heap objects and playback forwarding may fall outside the test. A loop can also process a single item.

- **F02F unit respawn requests** have two batch paths. The first dispatches once per list item. The second requires the low enable bit. For each reference r and identifier i, clear the low tag bit of r to obtain p. Dispatch only when i is nonzero, p is non-null and the referenced object's identifier equals i. For stable lists the dispatch count equals the number of qualifying entries. The lists are independent. Equivalence to a wire entity ID remains unverified.
- **F111 mission result notification** dispatches once per queued item and clears the count afterwards. Stack storage is reused. The ID and virtual table written for that iteration identify the message.
- **D007, F07C, F092, F0CF and F0D8** also have paths that load a table address outside a dispatch loop. **F04F and F17D** load it inside the loop. These observations do not establish the F111 reset rule for other IDs.

## By ID

Receive factories test object state. Let n, k and f denote an unnamed 32-bit value, a 16-bit discriminator and 32-bit flags. A requires `(f & 0x10) == 0`. B requires `(n != 0 or k == 13) and (f & 0x01000014) == 0`. These values occupy no payload bits. A failed test prevents construction on this path. Receiver behavior alone cannot establish sender identity or retirement.

| ID | Meaning | Evidence | Checked path or gap |
|---|---|---|---|
| B00C | Infantry sync ring update and cursor reply | Submit | Infantry ring cursor reply. Caller condition unresolved. |
| B00D | Player results processing | Construct | Settlement processing requires a local player, a clear inhibit bit and an enabled session flag. |
| B00E | Replicated object batch | Submit | One batch path requires a valid target entry, nonempty stream and a tag other than FE. |
| B013 | Airburst projectile reconstruction | Submit | The airburst path requires a set branch flag. Ammunition identity alone is insufficient. |
| B01E | Aircraft change result from host | Construct | A zero field 1 stages text and field 4. Successful decoding alone does not switch aircraft. |
| B02C | Mission time scale and trigger clock | Submit | Mission time scale change path. Caller coverage is incomplete. |
| B03D | Score and reward notification | Construct | Scoring and the separate field cache each require their own destination object. |
| B063 | Vehicle control history confirmation or reset | Submit | Control acknowledgment or state synchronization helper. Scheduling remains unresolved. |
| B066 | Flight model authority-approved state | Submit | Control acknowledgment or state synchronization helper. Scheduling remains unresolved. |
| B068 | Mission event dispatch | Submit | Multiple mission events dispatch here. No single event condition covers all paths. |
| B06E | Cumulative damage-part hit count | Submit | Component hit accumulation update. Caller condition unresolved. |
| B072 | Relayed preset voice message | Submit | Relay or reply path. Distinguish the request from its response. |
| B08D | Sequenced batch with weapon states | Submit | Control acknowledgment or state synchronization helper. Scheduling remains unresolved. |
| B098 | Respawn information and slot refresh | Construct | Fields 1 and 2 update even on a unitName miss. Only field 7 equal to one applies field 8 and marks it valid. |
| B0A3 | Partial unit physics snapshot | Submit | Control acknowledgment or state synchronization helper. Scheduling remains unresolved. |
| B0B7 | Host player ES update | Construct | Requires a local player. Intersect ES and player masks. The event path also requires the event byte to equal one. |
| B0D0 | Response trigger byte | Construct | The receiver ignores the input byte and constructs a B0D1 reply. |
| B0D3 | Team position marker response | Submit | Relay or reply path. Distinguish the request from its response. |
| B106 | Mode-gated nested byte stream | Construct | Forward the nested stream when configuration bit 1 (zero-based) is set and mode equals 2. Bytes = ((bits & 0x7fffffff) + 7) >> 3. |
| B10B | Session kick reason and message | Submit | Session removal notification. Exact reason unresolved. |
| D002 | Infantry member position | Submit | Infantry member update sends an indexed position. |
| D005 | Infantry target assignment | Submit | One member loop skips designations matching the cached reference. |
| D006 | Infantry member phase transition | Submit | Member phase notification checks object state, replay state and a timer. |
| D007 | Infantry member slot cleanup | Submit | Member slot cleanup sends reason bit 0 or 1 depending on exit. |
| D008 | Infantry member state transition | Submit | Several member branches emit different state codes. Presence alone is insufficient. |
| D009 | Infantry object phase and cleanup gate | Submit | A random threshold branch sends 0. A separate member loop sends 1. |
| D00A | Infantry member reference position | Submit | Reference position updates have path-specific state thresholds. |
| D00B | Infantry member motion multiplier | Submit | One movement multiplier helper accepts only states 4, 5 and 6. |
| D00F | Unit attachable configuration | Construct | Gate A. Attachment updates read upgradedAttachables and defaultAttachables. |
| D03E | One 32-bit and three 96-bit fields | Construct | Gate A. The examined FM dispatch returns without consuming the body. |
| D03F | Cutscene timer state | Submit | Timer sign transition. See formula below. |
| D146 | Replay VR hand poses | Submit | VR hand poll due, device checks passed and valid hand data available. |
| D171 | Current selected target reference | Submit | A candidate reference differs from the cache. This does not establish radar lock. |
| D178 | Flight-model fuel stream | Submit | Periodic check expires and eligible flight models are visited. |
| F03B | Scripted HUD hint | Submit | Mission notification, dialogue or response entry. Caller gates are incomplete. |
| F055 | Mission outcomes by team | Submit | Result or exit branch. Normal completion alone does not establish execution. |
| F05E | Server quit notice | Submit | Result or exit branch. Normal completion alone does not establish execution. |
| F06A | Mission dialogue and team filter | Submit | Mission notification, dialogue or response entry. Caller gates are incomplete. |
| F06F | Receipt marker and latest flag | Construct | Gate B. Set the receipt marker and overwrite the latest flag with 1[input byte equals 1]. |
| F07E | Aircraft radio speech request | Submit | One radio path requires a global flag of 1 and an object state byte of 0. |
| F091 | Unknown | Construct | Gate B. Shares a return path with F06B but uses a different reader. Purpose unresolved. |
| F094 | Base restored | Submit | Base or capture state update. Mission prerequisites remain incomplete. |
| F095 | Base reset | Submit | Base or capture state update. Mission prerequisites remain incomplete. |
| F097 | Capture-state reset | Submit | Base or capture state update. Mission prerequisites remain incomplete. |
| F0B2 | Debug line drawing | Submit | Some debug draw paths require all bits selected by 0x18008 or 0x18000 to be clear. |
| F0B3 | Debug sphere drawing | Submit | Some debug draw paths require all bits selected by 0x18008 or 0x18000 to be clear. |
| F0B6 | Cutscene timer completion and flight camera update | Submit | Cutscene timer expires or a separate early-exit branch fires. |
| F0B8 | Area effect reconstruction batch | Submit | A submission path requires a nonempty batch. Entity presence alone is insufficient. |
| F0BF | Race record increment | Submit | Race record lookup and entry checks precede the delta. |
| F0C0 | Personal mission result | Submit | A personal mission update requires a nonzero state. |
| F0C9 | Order request response | Submit | Mission notification, dialogue or response entry. Caller gates are incomplete. |
| F0CF | Recovery state and per-slot geometry update | Submit | A restoration path tests for a nonzero cached count. |
| F0E3 | Unit version gated state update | Submit | A projectile update path requires type value 5, a valid entry, a positive count and a threshold crossing. |
| F0E7 | Ground model kill effect and spatial clipping | Submit | Two shared comparison thresholds precede a boolean choice between messages. |
| F0E8 | Ground-model transform update | Submit | Two shared comparison thresholds precede a boolean choice between messages. |
| F0EF | Race range record sequence | Submit | Positive race segment count. One exit additionally requires bit 0. |
| F102 | Shot statistics text and associated position | Submit | Shot statistics text has a submission site. Enabling option unresolved. |
| F104 | Hit damage text report | Submit | The flight model damage report checks an object flag and a target entry. |
| F10C | Visual torpedo reconstruction | Submit | A submission path requires a nonempty batch. Entity presence alone is insufficient. |
| F111 | Mission result notification | Submit | Dispatch once per queued item and clear the count after the loop. Receiver checks include mode 7 and nonzero mission state before MissionResult(4). |
| F114 | Turret aim direction update | Submit | Turret direction checks a record range and target index bound. |
| F115 | Race countdown reset | Submit | Race countdown below half the reference with a one-shot flag set. |
| F116 | Mission success or failure | Submit | Mission success path requires a linked object. |
| F120 | Friendly fire warning hint | Submit | Submission helper located. Outer trigger unresolved. |
| F123 | Terrain modification patch runs | Submit | A submission path requires a nonempty batch. Entity presence alone is insufficient. |
| F125 | Ground weapon lock request | Submit | One ground lock request path requires a linked object and a count of at least two. |
| F12F | Terrain comparison position and two elevation grids | Submit | Submission helper located. Outer trigger unresolved. |
| F143 | Benchmark mode setting | Submit | missionSetBenchmarkMode reads value. A nonzero global guard causes an early exit. |
| F152 | Firework sequence follow-up | Submit | Submission helper located. Outer trigger unresolved. |
| F155 | Strategy order queue snapshot for a slot | Submit | Slot lookup followed by object and reference checks. |
| F162 | Ship hit feedback · ricochet or non-penetration | Construct | Gate B. Ship HUD feedback selects non-penetration for 0 and ricochet for 1. |
| F163 | Press-to-rearm hint visibility | Submit | One reload prompt path sends on a state byte change. |
| F166 | Ship navigation target list | Submit | Ship pathfinding requires a linked object and nonzero flag. A network session also requires the role flag. |
| F170 | Reload group schedule reset | Submit | Reload group update tests unit flags and a time threshold. |
| F172 | Target reference relay | Submit | Submission helper located. Outer trigger unresolved. |
| F175 | Seeker tracking transitions | Submit | One seeker update path tests two tracking values for inequality. |
| F176 | Ship torpedo hit notification | Submit | Ship torpedo hit hints have a separate condition. A torpedo alone is insufficient. |
| F179 | Radio detection HUD notification | Submit | Radio notifications use multiple paths with count, threshold or change checks. |
