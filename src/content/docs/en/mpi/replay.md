---
title: MPI recording and playback index
---

[Look up send conditions](../triggers/)

Look up [recording and playback](../encoding/), receiver paths and write evidence by ID. The [bilingual JSON](/WRPL-Protocol/mpi-replay.json) includes field information and shared handlers. Predicates and routing refer to 2.63.0.54. Reader labels come from the [2.63.0.50 layout catalog](../catalog/). Verify field identity before applying them across builds.

## Recording conditions

These are first checks in ordinary mode. Without a network context only source requires FF. All other groups pass. With the replay check active every group accepts FE only. Tags are hexadecimal in-memory values. Object exclusions and writer availability still apply.

| Rule | Network role flag clear | Network role flag set |
| --- | --- | --- |
| source | FA or FF | FA or FF |
| ordinary | Pass | Pass |
| client | Reject | Pass. Unexpected sources may cause a warning |
| unit | Reject | FA or either associated unit matches the short reference |
| fm | Reject | unit passes, the extra lookup returns null, or the additional association matches |
| owner | Reject | FA or a valid source entry matches the resolved owner |
| alternative | Reject | unit passes or resolved entry pointers compare equal, including two nulls |
| permission | Reject | FA or a valid source entry has a matching selected unit or permission bit 5 set |

For alternative, use the first non-null direct owner pointer of two, falling back to an owner index lookup. The second session flag maps FA to entry zero. For permission, select the second unit reference when its ID is set, otherwise the first. Only the selected reference is compared.

## Playback and state writes

Type 4 resolves the object reference and message ID. FFFF in either position fails this factory path. A callback must resolve the receiver. The receiver must construct the message by ID and its reader must succeed before FE is assigned and dispatch begins. Body bits equal 8 × (rounded-up payload bytes − rounded-up bytes consumed). An empty reader returns success and may still trigger an event. Keep both F093 variants.

**Dispatch** shows listener tests with the FE replay tag. A, B and N denote three listener identities. X is an unrelated control object. Profiles list passing identities with no session, then session flags 00, 01, 10 and 11. Without a session N is another control. Passing does not establish registration or a state change. An asterisk means the existing dispatch index lacks an explicit receiver branch.

**Receiver evidence** lists a store, call, flow or unresolved path. **Write differences** lists fields whose individual variation changed a memory write. A dash means no evidence in this test. Neither test alone proves a final business state change. In the probed table readers an omitted field leaves the destination untouched. A fresh object starts with its constructor value and a reused object retains the previous value at this step. Later handlers can overwrite either. See the [field audit](../field-audit/) for initial bytes and probes. In JSON, sharedHandlers and sharedCalls identify other IDs sharing a handler or a call target. Shared functions alone do not prove mutual overwrites.

- L1 · A / A / A / A / A
- L2 · ABNX / ABNX / ABNX / ABNX / ABNX
- L3 · ABNX / ABNX / ABNX / ANX / ANX
- L4 · ABNX / ABX / ABX / ABNX / ABNX
- L5 · ABNX / ABX / ABX / ABX / ABX
- L6 · ANX / ANX / ANX / ANX / ANX
- L7 · ANX / AX / AX / AX / AX

### Interpreting writes

An unresolved path indicates a gap in the general receiver index. Check specialized analyses as well. D043 has camera field write probes. B065 and B0DC may insert interpolated queue entries. F0DB guidance uses a time check, so arrival order alone cannot determine replacement. See [members and calculations](../members/) and [playback state restoration](../encoding/). A missing receiver branch does not establish absence from recordings.

## Bxxx

| ID | Meaning | Rule | Dispatch | Reader | Receiver evidence | Write differences |
|---|---|---|---|---|---|---|
| B001 | Infantry synchronization ring read cursor | client | L6 | R023 | store | — |
| B00C | Infantry sync ring update and cursor reply | source | L6 | R065 | call | — |
| B00D | Player results processing | source | L6 | R122 | call | — |
| B00E | Replicated object batch | source | L6 | R001 | call | — |
| B013 | Airburst projectile reconstruction | source | L6 | R056 | call | — |
| B01D | Aircraft and weapon change request | client | L6∗ | R083 | none | — |
| B01E | Aircraft change result from host | source | L6 | R084 | store | 1,2,3,4 |
| B02C | Mission time scale and trigger clock | source | L6 | R046 | store | 1,2 |
| B03D | Score and reward notification | source | L6 | R095 | store | 7,8 |
| B040 | Air hit statistics submission | client | L6∗ | R001 | none | — |
| B042 | Air position statistics submission | client | L6∗ | R001 | none | — |
| B060 | Per-player model sync retry reset | client | L6 | R001 | call | — |
| B062 | Spectate request | unit | L6 | R020 | call | — |
| B063 | Vehicle control history confirmation or reset | source | L6 | R033 | call | — |
| B065 | Flight model control input | fm | L6 | R012 | call | — |
| B066 | Flight model authority-approved state | source | L6 | R013 | call | — |
| B067 | Reflection variable selection | client | L6 | R039 | call | — |
| B068 | Mission event dispatch | source | L6 | R061 | none | — |
| B069 | Unit delta compression packet confirmation and reset | client | L6 | R001 | call | — |
| B06E | Cumulative damage-part hit count | source | L6 | R011 | store | — |
| B072 | Relayed preset voice message | source | L6 | R063 | none | — |
| B07B | F07A progress acknowledgement | client | L6 | R066 | none | — |
| B07D | F07C progress acknowledgement | client | L6 | R021 | none | — |
| B083 | Flight-model desynchronization statistics | unit | L6 | R015 | call | — |
| B085 | Bailout timer expiry notification | unit | L6 | R001 | call | — |
| B088 | Preset voice message request | client | L6 | R064 | none | — |
| B08B | Vehicle control history packet | owner | L6 | R012 | call | — |
| B08C | Vehicle authority-approved state | source | L6 | R013 | call | — |
| B08D | Sequenced batch with weapon states | source | L6 | R008 | call | — |
| B090 | Named integer property update | source | L6 | R097 | call | — |
| B091 | Unit version slot registration | client | L6 | R075 | none | — |
| B092 | Unit version slot removal | client | L6 | R039 | none | — |
| B095 | Ground vehicle desynchronization statistics | unit | L6 | R015 | call | — |
| B097 | Ground vehicle exit request | unit | L6 | R001 | call | — |
| B098 | Respawn information and slot refresh | source | L6 | R096 | call | — |
| B0A2 | Request respawn base resynchronization | client | L6∗ | R001 | none | — |
| B0A3 | Partial unit physics snapshot | source | L6 | R014 | call | — |
| B0A8 | Return stream during unit authority updates | unit | L6∗ | R008 | none | — |
| B0B4 | Client module inventory report | client | L6∗ | R001 | none | — |
| B0B7 | Host player ES update | source | L6 | R037 | call | — |
| B0BA | Client module inventory baseline | client | L6∗ | R001 | none | — |
| B0C5 | Winch eligibility and scope | unit | L6 | R028 | call | — |
| B0C6 | Rope connection creation | unit | L6 | R079 | call | — |
| B0CE | Walker physics controls | unit | L6 | R012 | call | — |
| B0D0 | Response trigger byte | source | L6 | R023 | call | — |
| B0D1 | Unknown | client | L6∗ | R040 | none | — |
| B0D3 | Team position marker response | source | L6 | R071 | call | — |
| B0D4 | Team position marker request | client | L6 | R070 | call | — |
| B0DC | Rocket controls by projectile index | unit | L6 | R014 | call | — |
| B0E5 | Authority state buffer version acknowledgment | alternative | L6 | R023 | store | 1 |
| B0F5 | Scouting request and view direction check | client | L6 | R077 | call | — |
| B106 | Mode-gated nested byte stream | source | L6 | R042 | call | — |
| B107 | AC client queue message | client | L6∗ | R042 | none | — |
| B10B | Session kick reason and message | source | L6 | R043 | store | 1,2 |
| B11D | Unit pair bitset in detection updates | client | L6 | R081 | call | — |
| B12E | Terrain height comparison request | client | L6 | R001 | none | — |
| B13F | Tracked mine detonation request | unit | L6 | R001 | call | — |
| B145 | Human control state | unit | L6 | R012 | call | — |
| B16B | Spatial reference point for direction calculation | unit | L6 | R032 | store | 1,2 |

## Dxxx

| ID | Meaning | Rule | Dispatch | Reader | Receiver evidence | Write differences |
|---|---|---|---|---|---|---|
| D002 | Infantry member position | ordinary | L5 | R070 | store | — |
| D005 | Infantry target assignment | ordinary | L5 | R123 | store | — |
| D006 | Infantry member phase transition | ordinary | L5 | R020 | call | 1 |
| D007 | Infantry member slot cleanup | ordinary | L5 | R046 | call | 2 |
| D008 | Infantry member state transition | ordinary | L5 | R011 | store | 1,2 |
| D009 | Infantry object phase and cleanup gate | ordinary | L5 | R020 | store | 1 |
| D00A | Infantry member reference position | ordinary | L5 | R070 | store | 1,2 |
| D00B | Infantry member motion multiplier | ordinary | L5 | R011 | store | 1,2 |
| D00F | Unit attachable configuration | ordinary | L5 | R074 | call | — |
| D01F | Shell airburst effect | ordinary | L5 | R057 | call | — |
| D020 | Linked turret two-component control update | ordinary | L7 | R025 | store | 1,2,3 |
| D039 | Deferred construction data for replicated objects | ordinary | L5 | R001 | call | — |
| D03E | One 32-bit and three 96-bit fields | ordinary | L1 | R089 | none | — |
| D03F | Cutscene timer state | ordinary | L1 | R027 | none | 1 |
| D041 | Weapon slot aim reference and angle cache control | ordinary | L1 | R090 | store | 1,2,3 |
| D043 | Replay camera parameters | ordinary | L1 | R045 | none | 1,2,3,4,5,6,7 |
| D044 | Camera control list slot synchronization | ordinary | L1 | R020 | none | 1 |
| D045 | Set local player number | ordinary | L1 | R011 | none | — |
| D046 | Unit weapon reload event | ordinary | L1 | R114 | flow | — |
| D047 | Per-slot aircraft engine state; RPM interpretation is a candidate, exact units undetermined | ordinary | L1 | R008 | call | — |
| D048 | Aircraft collision-point effect batch | ordinary | L1 | R001 | call | — |
| D04A | Cockpit instrument input snapshot | ordinary | L1 | R008 | none | — |
| D079 | Asynchronous unit change notification | ordinary | L1∗ | R046 | none | — |
| D089 | Decal list processing mode | ordinary | L5 | R036 | call | — |
| D08E | Oriented self-destruction effect | ordinary | L5 | R004 | call | — |
| D0AD | Unit delayed-state synchronization | ordinary | L1 | R027 | call | — |
| D0FE | Hit replay record | ordinary | L1∗ | R033 | none | — |
| D11B | Kill streak rule flag | ordinary | L1 | R027 | none | 1 |
| D136 | Replay reflectable object updates | ordinary | L5 | R001 | call | — |
| D137 | Replay per-unit typed snapshot | ordinary | L5 | R001 | call | — |
| D146 | Replay VR hand poses | ordinary | L1 | R008 | call | — |
| D171 | Current selected target reference | ordinary | L1 | R047 | none | 1 |
| D178 | Flight-model fuel stream | ordinary | L1 | R008 | call | — |

## Fxxx

| ID | Meaning | Rule | Dispatch | Reader | Receiver evidence | Write differences |
|---|---|---|---|---|---|---|
| F010 | Leave mission request | client | L6 | R001 | none | — |
| F015 | Conditional explosion and damage effects | source | L2 | R019 | store | 2 |
| F016 | Damage smoke effect | source | L2 | R020 | call | — |
| F017 | Damage fire effect | source | L2 | R020 | call | — |
| F018 | Simplified ground vehicle kill notification | source | L2 | R001 | call | — |
| F01A | Single-shot trigger group and member selection | source | L2 | R011 | call | — |
| F01B | Ground weapon start fire | source | L2 | R021 | call | — |
| F01C | Cease-fire event. Events can repeat, so counting them cannot establish shot counts. | source | L2 | R023 | flow | — |
| F026 | Turret axis 0 override | ordinary | L4 | R116 | store | 1,2,3 |
| F027 | Turret axis 1 override | ordinary | L4 | R116 | store | 1,2,3 |
| F028 | Mission trigger action | source | L2 | R058 | call | — |
| F02D | Reflection data batch including player slot records | source | L2 | R001 | call | — |
| F02F | Unit respawn request | unit | L6 | R053 | call | — |
| F030 | Unit respawn | source | L2 | R100 | store | — |
| F031 | Damage part state update | source | L2 | R092 | call | — |
| F032 | Unknown | unit | L6∗ | R001 | none | — |
| F033 | Repair-related notification | source | L2 | R001 | none | — |
| F037 | Local target search timer for a detected unit | source | L2 | R059 | call | — |
| F038 | Owner player view direction and auxiliary state | unit | L6 | R001 | call | — |
| F03B | Scripted HUD hint | source | L2 | R060 | flow | — |
| F04B | Unit death event. Death alone does not establish entity destruction. | source | L2 | R001 | call | — |
| F04D | Aircraft explosion event and fuel scaling | source | L2 | R101 | call | — |
| F04E | Unit death position | source | L2 | R055 | call | — |
| F04F | Damage fragment version check | source | L2 | R007 | call | — |
| F050 | Unit bailout handling | source | L2 | R001 | none | — |
| F052 | Weapon slot azimuth and elevation | source | L2 | R094 | call | 1,2,3,4 |
| F053 | Unit resupply notification request | unit | L6 | R001 | call | — |
| F054 | Unit resupply notification | source | L2 | R001 | none | — |
| F055 | Mission outcomes by team | source | L2 | R028 | call | — |
| F056 | Critical hit report | source | L2 | R010 | call | — |
| F058 | Kill report | source | L2 | R054 | store | — |
| F05B | Context object reference used in camera changes | client | L6 | R038 | call | — |
| F05D | End-of-match notification | ordinary | L2 | R001 | call | — |
| F05E | Server quit notice | source | L2 | R001 | call | — |
| F061 | Gear-related state and three selectors | source | L2 | R087 | call | 5 |
| F06A | Mission dialogue and team filter | source | L2 | R062 | flow | — |
| F06B | Unknown | client | L6 | R001 | none | — |
| F06F | Receipt marker and latest flag | source | L2 | R027 | none | 1 |
| F070 | Weapon slot azimuth and elevation | ordinary | L4 | R094 | call | 1,2,3,4 |
| F071 | In-air rearm request | unit | L6 | R001 | call | — |
| F073 | Batch position synchronization for ground units | source | L3 | R008 | call | — |
| F074 | Ground unit movement synchronization variant | ordinary | L1 | R008 | call | — |
| F075 | Aircraft service fade trigger | source | L2 | R001 | none | — |
| F076 | Logistics action summary trigger | unit | L6 | R001 | call | — |
| F077 | Logistics action mask | source | L2 | R023 | call | — |
| F078 | Streak unlock reward notification | source | L2 | R068 | call | — |
| F07A | Team mission indicators | source | L2 | R065 | call | — |
| F07C | Shared mission timers | source | L2 | R040 | call | — |
| F07E | Aircraft radio speech request | source | L2 | R023 | flow | — |
| F07F | Target selection and view update | unit | L6 | R085 | store | — |
| F082 | Unit damage effect parameters | source | L2 | R026 | store | 1,2,3,4 |
| F08F | Indexed unit transform registration | source | L2 | R086 | call | 1,2,3 |
| F091 | Unknown | source | L2 | R011 | none | — |
| F092 | Base destroyed | source | L2 | R001 | none | — |
| F093 | Unit version resynchronization | source | L2 | R076/R001 | call | — |
| F094 | Base restored | source | L2 | R001 | none | — |
| F095 | Base reset | source | L2 | R052 | none | 1,2 |
| F096 | Mission waypoint marker removal | source | L2 | R001 | call | — |
| F097 | Capture-state reset | source | L2 | R001 | call | — |
| F099 | Unit-linked effect batch | source | L2 | R008 | call | — |
| F09A | Damage model part state delta | source | L2 | R008 | call | — |
| F09B | Part delta baseline acknowledgement | client | L6 | R008 | call | — |
| F09C | Weapon inventory count adjustment | source | L2 | R002 | call | — |
| F09D | Local player modification update | source | L2 | R098 | call | — |
| F09E | Airfield rearm request | unit | L6 | R001 | none | — |
| F09F | Gun belt reload completed | source | L2 | R091 | store | 1,2,3 |
| F0A0 | Single-shot request for a ground weapon group | source | L2 | R020 | call | — |
| F0A1 | Weapon reload schedule update | source | L2 | R052 | store | 1,2 |
| F0A5 | Artillery target coordinates | unit | L6 | R055 | call | — |
| F0A6 | Artillery strike at a designated location | source | L2 | R113 | store | — |
| F0A7 | Single-entry attack target reset | unit | L6 | R047 | call | — |
| F0AA | Single-record reflection update | source | L2 | R001 | call | — |
| F0AB | Damaged visual model node updates | source | L2 | R008 | call | — |
| F0AC | Ground damage and destruction-model creation | source | L2 | R005 | call | — |
| F0B1 | Unit single-shot event. Timing alone cannot identify the barrel during a salvo. | ordinary | L4 | R066 | call | — |
| F0B2 | Debug line drawing | source | L2∗ | R048 | none | — |
| F0B3 | Debug sphere drawing | source | L2∗ | R049 | none | — |
| F0B6 | Cutscene timer completion and flight camera update | source | L2 | R001 | none | — |
| F0B8 | Area effect reconstruction batch | source | L2 | R008 | call | — |
| F0BB | Damage model event request (unused in this dispatch) | permission | L6 | R001 | call | — |
| F0BC | Damage model event data | source | L2 | R111 | call | — |
| F0BD | Absolute weapon ammunition count update | source | L2 | R007 | store | — |
| F0BF | Race record increment | source | L2 | R121 | none | — |
| F0C0 | Personal mission result | source | L2 | R028 | none | — |
| F0C1 | Local player ammunition initialization | source | L2 | R099 | call | — |
| F0C2 | Hit record with spatial references for both parties | source | L2 | R050 | call | — |
| F0C3 | Match initialization parameters | source | L2 | R044 | call | — |
| F0C4 | Request a kill streak reward | client | L6 | R023 | none | — |
| F0C7 | Clear a pending rope connection reference | source | L2 | R047 | call | 1 |
| F0C8 | Order item request and rejection reply | client | L6 | R041 | none | — |
| F0C9 | Order request response | source | L2 | R023 | none | — |
| F0CA | Prepare to assist repair | unit | L6 | R104 | call | — |
| F0CB | Damage model snapshot | source | L2 | R008 | call | — |
| F0CC | Unit view directions and reference state | source | L2 | R112 | store | 1,2,3,4,5,6 |
| F0CF | Recovery state and per-slot geometry update | source | L2 | R124 | call | — |
| F0D2 | Order winner result | source | L2 | R068 | call | — |
| F0D5 | Gunner and ship CIWS modes | unit | L6 | R046 | call | — |
| F0D6 | Ground weapon start fire with a travel limit | source | L2 | R022 | call | — |
| F0D7 | Hit position indicator and two-object branch | source | L2 | R072 | call | — |
| F0D8 | Map cell scalar enqueue | source | L2 | R073 | call | — |
| F0DB | Batch of weapon positions | source | L3 | R008 | call | — |
| F0DD | Ground vehicle trigger selection request | unit | L6 | R020 | flow | — |
| F0DF | Weather and skylight parameter synchronization | source | L2 | R009 | call | — |
| F0E0 | Select crew healing part and update healing time | unit | L6 | R001 | call | — |
| F0E1 | Driver and gunner replacement timer request | unit | L6 | R027 | call | — |
| F0E2 | Ground vehicle repair request | unit | L6 | R028 | call | — |
| F0E3 | Unit version gated state update | source | L2 | R115 | call | — |
| F0E6 | Tank local impulse and application point | ordinary | L2 | R016 | none | — |
| F0E7 | Ground model kill effect and spatial clipping | ordinary | L2 | R017 | call | — |
| F0E8 | Ground-model transform update | ordinary | L2 | R018 | call | — |
| F0E9 | Unit hit effect notification | source | L2 | R033 | call | — |
| F0EC | Show or hide a mission prompt | source | L2 | R074 | call | — |
| F0ED | Local item pickup notification | source | L2 | R006 | call | — |
| F0EF | Race range record sequence | source | L2 | R040 | none | — |
| F0F0 | Time fuse distance setting | unit | L6 | R020 | call | — |
| F0F6 | Scouting preset and outcome | source | L2 | R028 | call | — |
| F0F7 | Object physics state (long layout) | source | L2 | R014 | call | — |
| F0F8 | Object physics state (short layout) | source | L2 | R014 | call | — |
| F0F9 | Refueling-related notification | source | L2 | R001 | none | — |
| F0FA | Conditional rewrite of the refueling summary flag | unit | L6 | R001 | call | — |
| F0FB | Ship single-shot request with turret grouping | unit | L6 | R027 | none | — |
| F0FD | Alternate rate of fire | unit | L6 | R027 | call | — |
| F0FF | Ship steam effect state | source | L2 | R020 | none | 1 |
| F100 | Separate engine controls | unit | L6 | R027 | none | 1 |
| F101 | Prepare to request repair help | unit | L6 | R104 | call | — |
| F102 | Shot statistics text and associated position | source | L2∗ | R069 | none | — |
| F103 | Console command text | client | L6 | R041 | call | — |
| F104 | Hit damage text report | ordinary | L4 | R067 | call | — |
| F108 | IR projector switch | unit | L6 | R027 | call | — |
| F10A | Night vision mode change | unit | L6 | R011 | call | — |
| F10C | Visual torpedo reconstruction | source | L2 | R008 | call | — |
| F10F | Mission-scoped target designation request | client | L6 | R055 | call | — |
| F111 | Mission result notification | source | L2 | R001 | none | — |
| F112 | Activate speed booster | unit | L6 | R001 | none | — |
| F113 | Request turret aim direction by player slot | client | L6 | R001 | none | — |
| F114 | Turret aim direction update | source | L2 | R055 | none | 1 |
| F115 | Race countdown reset | source | L2 | R001 | none | — |
| F116 | Mission success or failure | source | L2 | R020 | none | — |
| F117 | Hit feedback and event sequence | source | L2 | R102 | call | — |
| F118 | Part depletion notification | source | L2 | R080 | call | — |
| F119 | Raise or lower optics | unit | L6 | R027 | call | — |
| F11A | Grouped replay projectile state | ordinary | L1 | R008 | call | — |
| F11E | Support unit activation and initial transform | unit | L6 | R105 | call | — |
| F11F | Stealth state request | unit | L6 | R027 | call | — |
| F120 | Friendly fire warning hint | source | L2 | R001 | call | — |
| F121 | Active protection entry and world position | source | L2 | R070 | call | — |
| F122 | Terrain deformation cell update | source | L2 | R008 | call | — |
| F123 | Terrain modification patch runs | source | L2 | R008 | call | — |
| F124 | Requested dozer blade state | unit | L6 | R027 | call | — |
| F125 | Ground weapon lock request | source | L2 | R029 | flow | 1 |
| F126 | Ground weapon lock request | source | L2 | R029 | flow | 1 |
| F127 | Prepare to assist extinguishing | unit | L6 | R104 | call | — |
| F128 | Request extinguishing help | unit | L6 | R104 | call | — |
| F129 | Support unit activation state and catapult | source | L2 | R109 | store | — |
| F12A | Sight distance setting | unit | L6 | R020 | call | — |
| F12F | Terrain comparison position and two elevation grids | source | L2 | R008 | call | — |
| F130 | Countermeasure trigger and smoke feedback | unit | L6 | R001 | call | — |
| F131 | Current action bar selection | unit | L6 | R020 | store | 1 |
| F132 | Shot failed while active protection was working | source | L2 | R001 | call | — |
| F133 | Unit-related explosion notification | source | L2 | R003 | call | — |
| F134 | Support aircraft change request slot | unit | L6 | R020 | call | — |
| F139 | Ship primary and secondary trigger coupling | unit | L6 | R027 | call | — |
| F13A | Ground-model damage notification index and ratio | source | L2 | R030 | call | — |
| F13B | Replay damage model part snapshot | ordinary | L1 | R008 | call | — |
| F13C | Hit feedback and event sequence | source | L2 | R103 | call | — |
| F13D | Ground vehicle wreck separation seed | source | L2 | R020 | call | — |
| F13E | Aircraft hit trail effect | source | L2 | R093 | call | — |
| F140 | Unit control association release and target selection | unit | L6 | R029 | call | — |
| F141 | UAV target designation point request | client | L6 | R079 | call | — |
| F142 | Timed HUD and tactical map marker | source | L2 | R078 | call | — |
| F143 | Benchmark mode setting | source | L2 | R027 | none | 1 |
| F144 | Unit hit direction and effect mask | source | L2 | R110 | call | — |
| F148 | Mission music event selection | source | L2 | R060 | call | — |
| F14B | Damage model entry state and effect selection | source | L2 | R118 | call | — |
| F14C | Ship part damage effect control | source | L2 | R031 | call | — |
| F14D | Periscope enable request | unit | L6 | R027 | call | — |
| F14F | Strategy order node insertion with slot | unit | L6 | R106 | call | — |
| F150 | Strategy order node cleanup with slot | unit | L6 | R107 | call | — |
| F151 | Firework use event | unit | L6 | R001 | call | — |
| F152 | Firework sequence follow-up | source | L2 | R001 | call | — |
| F153 | Client message with unresolved purpose | client | L6∗ | R082 | none | — |
| F154 | Shared submarine acoustic decoy and ship IRCM trigger | unit | L6 | R001 | call | — |
| F155 | Strategy order queue snapshot for a slot | source | L2 | R108 | call | — |
| F156 | Unit damage visual state and offender reference | source | L2 | R033 | call | — |
| F157 | Severe damage report | source | L2 | R035 | call | — |
| F158 | Mission support unit respawn | unit | L6 | R029 | call | — |
| F159 | Ship hit and armor-block event | source | L2 | R051 | call | — |
| F15B | Ship electronic warfare state update | unit | L6 | R001 | call | — |
| F15D | Fuse mode index | unit | L6 | R023 | call | — |
| F15E | Ship critical event and crew loss delta | source | L2 | R011 | call | — |
| F15F | Projectile hit and explosion replay snapshot | source | L2 | R119 | call | — |
| F160 | Ship electronic warfare · mark a projectile for suppression | unit | L6 | R020 | call | — |
| F161 | Set rearm group flags | unit | L6 | R001 | none | — |
| F162 | Ship hit feedback · ricochet or non-penetration | source | L2 | R027 | call | — |
| F163 | Press-to-rearm hint visibility | source | L2 | R027 | none | 1 |
| F164 | Strategy order node insertion without slot prefix | unit | L6 | R117 | call | — |
| F165 | Strategy order node cleanup without slot prefix | unit | L6 | R029 | call | — |
| F166 | Ship navigation target list | source | L2 | R033 | call | — |
| F167 | Strategy mode ship action state | unit | L6 | R027 | call | — |
| F168 | Deactivate smoke screen | unit | L6 | R001 | call | — |
| F169 | Ground model crew-hit and update gate | unit | L6 | R027 | none | 1 |
| F16A | Camera sightline world point and HUD projection | ordinary | L1 | R088 | store | 1,2,3 |
| F16C | Alternative tank control mode | unit | L6 | R027 | call | — |
| F16D | Ship counter-thrust control and reset | unit | L6 | R020 | store | 1 |
| F16E | Torpedo sight flag and two-component state | unit | L6 | R034 | store | 1,2 |
| F16F | Rearm control flag | unit | L6 | R001 | none | — |
| F170 | Reload group schedule reset | source | L2 | R023 | flow | 1 |
| F172 | Target reference relay | source | L2 | R047 | call | — |
| F173 | Depth charge explosion depth setting | unit | L6 | R020 | call | — |
| F174 | Seeker deactivation by trigger category | unit | L6 | R020 | call | — |
| F175 | Seeker tracking transitions | source | L2 | R120 | flow | — |
| F176 | Ship torpedo hit notification | source | L2 | R020 | call | — |
| F177 | FPV shell camera control | unit | L6 | R027 | call | — |
| F179 | Radio detection HUD notification | source | L2 | R001 | call | — |
| F17A | Weapon object cache update | ordinary | L4 | R066 | store | — |
| F17B | Weapon misfire and reload notification path | ordinary | L4 | R052 | call | — |
| F17C | Projectile creation batches and bullet property keys | source | L3 | R008 | call | — |
| F17D | Apply or remove a weapon slot selection record | source | L3 | R024 | call | — |
