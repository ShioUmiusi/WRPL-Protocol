---
title: MPI field audit
---

[Catalog](../catalog/) · [Field JSON](/WRPL-Protocol/mpi-field-audit.json) · [Members and formulas](../members/)

**Omission and initialization**　Offline 2.63.0.54 probes inject a decoded mask and substitute primitive reads, lookups and nested calls. Zero and all-one inputs test destination writes. Omission means no field write on those paths. Reused storage may retain previous data. Application gates remain separate. Outer acceptance of arbitrary masks is unproven.

Initial bytes are fresh message storage in ascending address order. A question mark means unresolved. Pointers may differ in width from wire IDs. In JSON allMaskSubsets reports coverage of every subset of the known mask. F169 starts with a zero message byte but a one in business state. F0B2 #7 and F0B3 #8 start with cdcccc3d, approximately 0.1 as f32.

Each row represents a construction path. Counts cover listed fields, known roles, encoding, decoding, reference checks (including ruled-out references) and fields probed for omission. Zero means no such field annotations yet.

Table fields follow the mask. In JSON, wire controls consumption of bits and consumerGate controls use. widthSeen only compares observed widths by field number. Null means unchecked and none rules out a reference. Roles are functional labels. Raw types describe wire representation only. Initializers and explicit zeroes do not establish omission behavior.

Partial rows cover selected inner structures. Unsegmented rows do not imply empty payloads. See the members page for F038 range L and direction formulas.

| ID and purpose | Scope | Fields | Roles | Encode | Decode | Refs | Omission |
|---|---|---:|---:|---:|---:|---:|---:|
| B001 Infantry synchronization ring read cursor | table | 1 | 1 | 1 | 1 | 1 | 1 |
| B00C Infantry sync ring update and cursor reply | table | 3 | 3 | 3 | 3 | 0 | 3 |
| B00D Player results processing | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B00E Replicated object batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B013 Airburst projectile reconstruction | table | 4 | 1 | 2 | 2 | 2 | 4 |
| B01D Aircraft and weapon change request | table | 21 | 0 | 21 | 21 | 0 | 21 |
| B01E Aircraft change result from host | table | 4 | 4 | 4 | 4 | 0 | 4 |
| B02C Mission time scale and trigger clock | table | 2 | 2 | 2 | 2 | 2 | 2 |
| B03D Score and reward notification | table | 9 | 1 | 1 | 1 | 1 | 9 |
| B040 Air hit statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 Air position statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 Per-player model sync retry reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 Spectate request | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B063 Vehicle control history confirmation or reset | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B065 Flight model control input | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 Flight model authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 Reflection variable selection | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B068 Mission event dispatch | table | 3 | 3 | 3 | 3 | 0 | 3 |
| B069 Unit delta compression packet confirmation and reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E Cumulative damage-part hit count | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B072 Relayed preset voice message | table | 8 | 6 | 6 | 6 | 2 | 8 |
| B07B F07A progress acknowledgement | table | 3 | 0 | 0 | 0 | 0 | 3 |
| B07D F07C progress acknowledgement | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B083 Flight-model desynchronization statistics | table | 7 | 0 | 0 | 0 | 0 | 7 |
| B085 Bailout timer expiry notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 Preset voice message request | table | 7 | 5 | 5 | 5 | 2 | 7 |
| B08B Vehicle control history packet | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C Vehicle authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D Sequenced batch with weapon states | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 Named integer property update | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B091 Unit version slot registration | table | 3 | 3 | 3 | 3 | 3 | 3 |
| B092 Unit version slot removal | table | 2 | 2 | 2 | 2 | 2 | 2 |
| B095 Ground vehicle desynchronization statistics | table | 7 | 6 | 7 | 7 | 0 | 7 |
| B097 Ground vehicle exit request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 Respawn information and slot refresh | table | 8 | 1 | 3 | 3 | 2 | 8 |
| B0A2 Request respawn base resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 Partial unit physics snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 Return stream during unit authority updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 Client module inventory report | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 Host player ES update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA Client module inventory baseline | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 Winch eligibility and scope | table | 2 | 0 | 2 | 2 | 2 | 2 |
| B0C6 Rope connection creation | table | 2 | 1 | 1 | 1 | 1 | 2 |
| B0CE Walker physics controls | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0D0 Response trigger byte | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B0D1 ? | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B0D3 Team position marker response | table | 4 | 4 | 4 | 4 | 2 | 4 |
| B0D4 Team position marker request | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B0DC Rocket controls by projectile index | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0E5 Authority state buffer version acknowledgment | table | 1 | 1 | 1 | 1 | 0 | 1 |
| B0F5 Scouting request and view direction check | table | 3 | 2 | 2 | 2 | 2 | 3 |
| B106 Mode-gated nested byte stream | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B107 AC client queue message | table | 2 | 2 | 2 | 2 | 0 | 2 |
| B10B Session kick reason and message | table | 2 | 2 | 2 | 2 | 0 | 2 |
| B11D Unit pair bitset in detection updates | table | 2 | 2 | 2 | 2 | 1 | 2 |
| B12E Terrain height comparison request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B13F Tracked mine detonation request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B145 Human control state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B16B Spatial reference point for direction calculation | table | 2 | 1 | 2 | 2 | 1 | 2 |
| D002 Infantry member position | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D005 Infantry target assignment | table | 3 | 2 | 3 | 3 | 2 | 3 |
| D006 Infantry member phase transition | table | 1 | 0 | 0 | 0 | 0 | 1 |
| D007 Infantry member slot cleanup | table | 2 | 0 | 1 | 1 | 1 | 2 |
| D008 Infantry member state transition | table | 2 | 2 | 2 | 2 | 0 | 2 |
| D009 Infantry object phase and cleanup gate | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D00A Infantry member reference position | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D00B Infantry member motion multiplier | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D00F Unit attachable configuration | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D01F Shell airburst effect | table | 3 | 3 | 3 | 3 | 2 | 3 |
| D020 Linked turret two-component control update | table | 4 | 3 | 3 | 3 | 3 | 4 |
| D039 Deferred construction data for replicated objects | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E One 32-bit and three 96-bit fields | table | 4 | 0 | 0 | 0 | 0 | 4 |
| D03F Cutscene timer state | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D041 Weapon slot aim reference and angle cache control | table | 3 | 3 | 3 | 3 | 2 | 3 |
| D043 Replay camera parameters | table | 7 | 7 | 7 | 7 | 7 | 7 |
| D044 Camera control list slot synchronization | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D045 Set local player number | table | 2 | 1 | 2 | 2 | 0 | 2 |
| D046 Unit weapon reload event | table | 2 | 0 | 0 | 0 | 0 | 2 |
| D047 Per-slot aircraft engine state; RPM interpretation is a candidate, exact units undetermined | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 Aircraft collision-point effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A Cockpit instrument input snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 Asynchronous unit change notification | table | 2 | 1 | 2 | 2 | 2 | 2 |
| D089 Decal list processing mode | table | 2 | 2 | 2 | 2 | 0 | 2 |
| D08E Oriented self-destruction effect | table | 4 | 4 | 4 | 4 | 3 | 4 |
| D0AD Unit delayed-state synchronization | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D0FE Hit replay record | table | 1 | 0 | 0 | 0 | 0 | 1 |
| D11B Kill streak rule flag | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D136 Replay reflectable object updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D137 Replay per-unit typed snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D146 Replay VR hand poses | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D171 Current selected target reference | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D178 Flight-model fuel stream | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F010 Leave mission request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F015 Conditional explosion and damage effects | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F016 Damage smoke effect | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F017 Damage fire effect | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F018 Simplified ground vehicle kill notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F01A Single-shot trigger group and member selection | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F01B Ground weapon start fire | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F01C Cease-fire event. Events can repeat, so counting them cannot establish shot counts. | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F026 Turret axis 0 override | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F027 Turret axis 1 override | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F028 Mission trigger action | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F02D Reflection data batch including player slot records | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F Unit respawn request | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F030 Unit respawn | table | 11 | 3 | 5 | 5 | 3 | 11 |
| F031 Damage part state update | table | 4 | 3 | 4 | 4 | 2 | 4 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 Repair-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 Local target search timer for a detected unit | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F038 Owner player view direction and auxiliary state | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B Scripted HUD hint | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F04B Unit death event. Death alone does not establish entity destruction. | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D Aircraft explosion event and fuel scaling | table | 5 | 2 | 5 | 5 | 4 | 5 |
| F04E Unit death position | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F04F Damage fragment version check | table | 3 | 2 | 3 | 3 | 1 | 3 |
| F050 Unit bailout handling | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 Weapon slot azimuth and elevation | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F053 Unit resupply notification request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 Unit resupply notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 Mission outcomes by team | table | 2 | 0 | 2 | 2 | 2 | 2 |
| F056 Critical hit report | table | 6 | 4 | 4 | 4 | 2 | 6 |
| F058 Kill report | table | 16 | 2 | 3 | 3 | 3 | 16 |
| F05B Context object reference used in camera changes | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F05D End-of-match notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E Server quit notice | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 Gear-related state and three selectors | table | 6 | 6 | 6 | 6 | 5 | 6 |
| F06A Mission dialogue and team filter | table | 4 | 4 | 4 | 4 | 1 | 4 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F Receipt marker and latest flag | table | 1 | 0 | 1 | 1 | 1 | 1 |
| F070 Weapon slot azimuth and elevation | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F071 In-air rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 Batch position synchronization for ground units | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 Ground unit movement synchronization variant | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 Aircraft service fade trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 Logistics action summary trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 Logistics action mask | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F078 Streak unlock reward notification | table | 5 | 5 | 5 | 5 | 0 | 5 |
| F07A Team mission indicators | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F07C Shared mission timers | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F07E Aircraft radio speech request | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F07F Target selection and view update | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F082 Unit damage effect parameters | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F08F Indexed unit transform registration | table | 4 | 3 | 4 | 3 | 3 | 4 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 2 |
| F092 Base destroyed | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 Unit version resynchronization | table | 8 | 2 | 4 | 4 | 3 | 8 |
| F093 Unit version resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 Base restored | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 Base reset | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F096 Mission waypoint marker removal | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 Capture-state reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 Unit-linked effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A Damage model part state delta | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B Part delta baseline acknowledgement | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C Weapon inventory count adjustment | table | 4 | 4 | 4 | 4 | 0 | 4 |
| F09D Local player modification update | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F09E Airfield rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F Gun belt reload completed | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0A0 Single-shot request for a ground weapon group | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F0A1 Weapon reload schedule update | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F0A5 Artillery target coordinates | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0A6 Artillery strike at a designated location | table | 4 | 4 | 4 | 4 | 2 | 4 |
| F0A7 Single-entry attack target reset | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0AA Single-record reflection update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB Damaged visual model node updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC Ground damage and destruction-model creation | table | 14 | 1 | 3 | 3 | 2 | 14 |
| F0B1 Unit single-shot event. Timing alone cannot identify the barrel during a salvo. | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0B2 Debug line drawing | table | 7 | 7 | 7 | 7 | 2 | 7 |
| F0B3 Debug sphere drawing | table | 8 | 3 | 8 | 8 | 2 | 8 |
| F0B6 Cutscene timer completion and flight camera update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 Area effect reconstruction batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB Damage model event request (unused in this dispatch) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC Damage model event data | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F0BD Absolute weapon ammunition count update | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F0BF Race record increment | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F0C0 Personal mission result | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0C1 Local player ammunition initialization | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0C2 Hit record with spatial references for both parties | table | 3 | 1 | 1 | 1 | 1 | 3 |
| F0C3 Match initialization parameters | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0C4 Request a kill streak reward | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0C7 Clear a pending rope connection reference | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0C8 Order item request and rejection reply | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F0C9 Order request response | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0CA Prepare to assist repair | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0CB Damage model snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC Unit view directions and reference state | table | 7 | 6 | 7 | 7 | 6 | 7 |
| F0CF Recovery state and per-slot geometry update | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F0D2 Order winner result | table | 5 | 5 | 5 | 5 | 1 | 5 |
| F0D5 Gunner and ship CIWS modes | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F0D6 Ground weapon start fire with a travel limit | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F0D7 Hit position indicator and two-object branch | table | 9 | 6 | 8 | 8 | 2 | 9 |
| F0D8 Map cell scalar enqueue | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0DB Batch of weapon positions | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD Ground vehicle trigger selection request | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0DF Weather and skylight parameter synchronization | table | 4 | 0 | 1 | 1 | 1 | 4 |
| F0E0 Select crew healing part and update healing time | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 Driver and gunner replacement timer request | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0E2 Ground vehicle repair request | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0E3 Unit version gated state update | partial | 4 | 4 | 4 | 4 | 0 | 0 |
| F0E6 Tank local impulse and application point | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0E7 Ground model kill effect and spatial clipping | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0E8 Ground-model transform update | table | 4 | 0 | 0 | 0 | 0 | 4 |
| F0E9 Unit hit effect notification | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0EC Show or hide a mission prompt | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0ED Local item pickup notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF Race range record sequence | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F0F0 Time fuse distance setting | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0F6 Scouting preset and outcome | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0F7 Object physics state (long layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 Object physics state (short layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 Refueling-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA Conditional rewrite of the refueling summary flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB Ship single-shot request with turret grouping | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0FD Alternate rate of fire | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0FF Ship steam effect state | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F100 Separate engine controls | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F101 Prepare to request repair help | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F102 Shot statistics text and associated position | table | 8 | 0 | 0 | 0 | 0 | 8 |
| F103 Console command text | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F104 Hit damage text report | table | 4 | 4 | 4 | 4 | 1 | 4 |
| F108 IR projector switch | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F10A Night vision mode change | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F10C Visual torpedo reconstruction | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F Mission-scoped target designation request | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F111 Mission result notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 Activate speed booster | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 Request turret aim direction by player slot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 Turret aim direction update | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F115 Race countdown reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 Mission success or failure | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F117 Hit feedback and event sequence | table | 3 | 2 | 3 | 3 | 3 | 3 |
| F118 Part depletion notification | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F119 Raise or lower optics | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F11A Grouped replay projectile state | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E Support unit activation and initial transform | table | 7 | 2 | 7 | 7 | 3 | 7 |
| F11F Stealth state request | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F120 Friendly fire warning hint | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 Active protection entry and world position | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F122 Terrain deformation cell update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 Terrain modification patch runs | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 Requested dozer blade state | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F125 Ground weapon lock request | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F126 Ground weapon lock request | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F127 Prepare to assist extinguishing | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F128 Request extinguishing help | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F129 Support unit activation state and catapult | table | 5 | 5 | 5 | 5 | 3 | 5 |
| F12A Sight distance setting | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F12F Terrain comparison position and two elevation grids | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 Countermeasure trigger and smoke feedback | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 Current action bar selection | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F132 Shot failed while active protection was working | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 Unit-related explosion notification | table | 4 | 1 | 3 | 3 | 3 | 4 |
| F134 Support aircraft change request slot | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F139 Ship primary and secondary trigger coupling | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F13A Ground-model damage notification index and ratio | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F13B Replay damage model part snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C Hit feedback and event sequence | table | 4 | 3 | 4 | 4 | 1 | 4 |
| F13D Ground vehicle wreck separation seed | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F13E Aircraft hit trail effect | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F140 Unit control association release and target selection | table | 2 | 0 | 1 | 1 | 1 | 2 |
| F141 UAV target designation point request | table | 2 | 1 | 1 | 1 | 1 | 2 |
| F142 Timed HUD and tactical map marker | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F143 Benchmark mode setting | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F144 Unit hit direction and effect mask | table | 4 | 4 | 4 | 4 | 0 | 4 |
| F148 Mission music event selection | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F14B Damage model entry state and effect selection | table | 6 | 3 | 6 | 6 | 5 | 6 |
| F14C Ship part damage effect control | table | 4 | 1 | 4 | 4 | 4 | 4 |
| F14D Periscope enable request | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F14F Strategy order node insertion with slot | table | 7 | 7 | 7 | 7 | 2 | 7 |
| F150 Strategy order node cleanup with slot | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F151 Firework use event | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 Firework sequence follow-up | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 Client message with unresolved purpose | table | 6 | 0 | 1 | 1 | 1 | 6 |
| F154 Shared submarine acoustic decoy and ship IRCM trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 Strategy order queue snapshot for a slot | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F156 Unit damage visual state and offender reference | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F157 Severe damage report | table | 5 | 2 | 2 | 2 | 2 | 5 |
| F158 Mission support unit respawn | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F159 Ship hit and armor-block event | table | 3 | 2 | 2 | 2 | 1 | 3 |
| F15B Ship electronic warfare state update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D Fuse mode index | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F15E Ship critical event and crew loss delta | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F15F Projectile hit and explosion replay snapshot | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F160 Ship electronic warfare · mark a projectile for suppression | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F161 Set rearm group flags | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 Ship hit feedback · ricochet or non-penetration | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F163 Press-to-rearm hint visibility | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F164 Strategy order node insertion without slot prefix | table | 5 | 5 | 5 | 5 | 2 | 5 |
| F165 Strategy order node cleanup without slot prefix | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F166 Ship navigation target list | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F167 Strategy mode ship action state | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F168 Deactivate smoke screen | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 Ground model crew-hit and update gate | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16A Camera sightline world point and HUD projection | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F16C Alternative tank control mode | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16D Ship counter-thrust control and reset | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16E Torpedo sight flag and two-component state | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F16F Rearm control flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 Reload group schedule reset | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F172 Target reference relay | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F173 Depth charge explosion depth setting | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F174 Seeker deactivation by trigger category | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F175 Seeker tracking transitions | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F176 Ship torpedo hit notification | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F177 FPV shell camera control | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F179 Radio detection HUD notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A Weapon object cache update | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F17B Weapon misfire and reload notification path | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F17C Projectile creation batches and bullet property keys | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D Apply or remove a weapon slot selection record | table | 4 | 4 | 4 | 4 | 1 | 4 |

## Field evidence including partial results for candidates

These are role labels. Candidate IDs have only local operations established.

B091 and B092 share a lookup key. The bitset path uses envelope slot s, word s >> 5 and bit 1 << (s & 31). B091 requires local tag == #2 and != #3. Given capacity or successful growth, it sets the bit, increments only on insertion and replaces a negative timer with 2. Another mode increments unconditionally and sets 4. B092 requires matching #2 and a valid set bit. It clears and decrements, resetting storage and setting −1 if the count becomes nonpositive. The local tag is the authority unit version. Timer units remain open.

- B001 (associated) · `1=ringReadCursor`
- B00C (associated) · `1=firstCursor, 2=secondCursor, 3=syncStream`
- B013 (associated) · `2=objectReference, 4=?`
- B01D (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=?, 9=?, 10=?, 11=?, 12=?, 13=?, 14=?, 15=?, 16=?, 17=?, 18=?, 19=?, 20=?, 21=?`
- B01E (associated) · `1=resultReason, 2=selectionText1, 3=selectionText2, 4=selectionValue`
- B02C (associated) · `1=speed, 2=realtimeTriggers`
- B03D (associated) · `6=objectReference`
- B068 (associated) · `1=missionEvent, 2=eventArgA, 3=eventArgB`
- B072 (associated) · `1=senderIndex, 2=flag, 3=category, 4=packedCommand, 5=selector, 6=objectReference`
- B088 (associated) · `1=flag, 2=category, 3=packedCommand, 4=selector, 5=objectReference`
- B091 (associated) · `1=unitKey, 2=requiredVersion, 3=excludedVersion`
- B092 (associated) · `1=unitKey, 2=requiredVersion`
- B095 (associated) · `1=processed, 2=unmatched, 3=untestable, 4=smallDeviation, 5=largeDeviation, 6=duplicate, 7=?`
- B098 (associated) · `3=unitName, 5=?, 7=?`
- B0C5 (associated) · `1=?, 2=?`
- B0C6 (associated) · `1=objectReference`
- B0D3 (associated) · `1=sourceIndex, 2=category, 3=scatteredPosition, 4=blinkDuration`
- B0E5 (associated) · `1=confirmedVersion`
- B0F5 (associated) · `1=objectReference, 2=objectReference`
- B107 (associated) · `1=queueStream, 2=queueTag`
- B10B (associated) · `1=message, 2=kickReason`
- B11D (associated) · `1=unitKey, 2=detectionBits`
- B16B (associated) · `1=referencePoint, 2=?`
- D002 (associated) · `1=memberIndex, 2=position`
- D005 (associated) · `1=memberIndex, 2=objectReference, 3=?`
- D007 (associated) · `2=?`
- D008 (associated) · `1=memberIndex, 2=stateInput`
- D009 (associated) · `1=phaseCode`
- D00A (associated) · `1=memberIndex, 2=referencePosition`
- D00B (associated) · `1=memberIndex, 2=motionMultiplier`
- D00F (associated) · `1=attachablesBlock`
- D01F (associated) · `1=position, 2=scale, 3=effectId`
- D020 (associated) · `1=turretIndex, 2=control0, 3=control1`
- D03F (associated) · `1=cutsceneTimerState`
- D041 (associated) · `1=slot, 2=usePoint, 3=referencePoint`
- D043 (associated) · `1=cameraOrientation, 2=cameraOffset, 3=projectionScale, 4=cameraLocalOffset, 5=aimDirection, 6=cameraStateBit, 7=objectReference`
- D044 (associated) · `1=cameraListSlot`
- D045 (associated) · `1=localPlayer, 2=?`
- D079 (associated) · `1=unitKey, 2=?`
- D089 (associated) · `1=decalBlock, 2=mode`
- D08E (associated) · `1=effectId, 2=position, 3=scale, 4=direction`
- D0AD (associated) · `1=delayed`
- D11B (associated) · `1=useKillStreaks`
- D171 (associated) · `1=objectReference`
- F015 (associated) · `1=effectCondition, 2=selector + data`
- F016 (associated) · `1=partIndex`
- F017 (associated) · `1=partIndex`
- F01A (associated) · `1=triggerGroup, 2=memberSelector`
- F01B (associated) · `1=trigger, 2=groupAndAmmo`
- F01C (associated) · `1=weaponGroup`
- F026 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F027 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F02F (associated) · `1=base, 2=onPlayer, 3=pos`
- F030 (associated) · `2=position, 6=?, 7=?, 8=spawnBase, 9=spawnArea`
- F031 (associated) · `1=partKey, 2=hashInput, 3=stateSelector, 4=?`
- F037 (associated) · `1=objectReference, 2=objectReference`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F04D (associated) · `1=mode, 2=fuelIndex, 3=?, 4=?, 5=?`
- F04E (associated) · `1=deathPosition`
- F04F (associated) · `1=fragmentIndex, 2=unitVersion, 3=?`
- F052 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F055 (associated) · `1=?, 2=?`
- F056 (associated) · `1=objectReference, 4=objectReference, 5=burnReport, 6=reportByte`
- F058 (associated) · `3=objectReference, 4=objectReference, 8=?`
- F061 (associated) · `1=unitVersion, 2=pairSelectorA, 3=pairSelectorB, 4=pairSelectorC, 5=gearControlBit, 6=gearUpdateMode`
- F06A (associated) · `1=message, 2=speaker, 3=teamIdx, 4=showInGame`
- F06F (unknown) · `1=?`
- F070 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F077 (associated) · `1=actionFlags`
- F078 (associated) · `1=playerId, 2=unlockKey, 3=stage, 4=wp, 5=exp`
- F07A (associated) · `1=updateSequence, 2=team, 3=innerStream`
- F07C (associated) · `1=updateSequence, 2=timers`
- F07F (associated) · `1=targetRef, 2=direction, 3=scale`
- F082 (associated) · `1=countEffects, 2=delay, 3=offset, 4=radiusOffset`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F093 (associated) · `1=objectKey, 6=unitVersion, 7=?, 8=?`
- F095 (associated) · `1=team, 2=disableAfter`
- F09C (associated) · `1=economyKey, 2=lookupA, 3=lookupB, 4=quantityDelta`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0A0 (associated) · `1=trigger`
- F0A1 (associated) · `1=triggerGroup, 2=reloadTime`
- F0A5 (associated) · `1=artilleryPoint`
- F0A6 (associated) · `1=targetCenter, 2=seed, 3=startTime, 4=lookupKey`
- F0A7 (associated) · `1=objectReference`
- F0AC (associated) · `1=?, 12=damageTypeInput, 14=?`
- F0B1 (associated) · `1=weaponSlot, 2=beltIdx, 3=beltCounterPhase`
- F0B2 (associated) · `1=p0, 2=p1, 3=color0, 4=color1, 5=color2, 6=color3, 7=displayParam`
- F0B3 (associated) · `1=center, 2=radius, 3=?, 4=?, 5=?, 6=?, 7=?, 8=displayParam`
- F0BC (associated) · `1=objectRef, 2=eventStream`
- F0BD (associated) · `1=weaponSlot, 2=ammoIndex, 3=ammoCount`
- F0BF (associated) · `1=recordIndex, 2=rangeId, 3=delta`
- F0C0 (associated) · `1=missionResultPath, 2=resultBit`
- F0C2 (associated) · `1=objectReference`
- F0C7 (associated) · `1=objectReference`
- F0C8 (associated) · `1=orderItem`
- F0CA (associated) · `1=repairAssistee, 2=requestedState`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0CF (associated) · `1=slot, 2=point, 3=transform, 4=updateHistory`
- F0D2 (associated) · `1=player, 2=orderId, 3=score, 4=wp, 5=exp`
- F0D5 (associated) · `1=mode, 2=branch`
- F0D6 (associated) · `1=trigger, 2=groupPair, 3=distanceLimit`
- F0D7 (associated) · `1=markerPoint, 2=?, 3=?, 4=rangeSelector, 5=markerScalar, 8=markerType, 9=objectKeyA, 10=objectKeyB`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0DF (associated) · `4=?`
- F0E1 (associated) · `1=crewTimerRequest`
- F0E2 (associated) · `1=start, 2=withMedkit`
- F0E3 (associated) · `1=unitVersion, 2=stateScalar, 3=matchKey, 4=stateStream`
- F0E6 (associated) · `1=localImpulse, 2=localPoint`
- F0E9 (associated) · `1=hitEffectStream`
- F0EF (associated) · `1=recordIndex, 2=recordValues`
- F0F0 (associated) · `1=distanceMeters`
- F0F6 (associated) · `1=onlyBinocularUse, 2=success`
- F0FB (associated) · `1=singleShotByTurret`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F0FF (associated) · `1=steamState`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F101 (associated) · `1=repairAssistant, 2=requestedState`
- F103 (associated) · `1=consoleText`
- F104 (associated) · `1=unitRef, 2=partNameIndex, 3=level, 4=source`
- F108 (associated) · `1=irProjectorEnabled`
- F10A (associated) · `1=requestedMode, 2=previousMode`
- F10F (associated) · `1=designation`
- F114 (associated) · `1=aimDirection`
- F116 (associated) · `1=statusInput`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F118 (associated) · `1=unitRef, 2=partNameIndex`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11E (associated) · `1=?, 2=slotSelector, 3=?, 4=branch, 5=?, 6=?, 7=?`
- F11F (associated) · `1=stealthEnabled`
- F121 (associated) · `1=protectionIndex, 2=worldPoint`
- F124 (associated) · `1=shovelRequest`
- F125 (associated) · `1=lockRequest, 2=weaponTrigger`
- F126 (associated) · `1=lockRequest, 2=weaponTrigger`
- F127 (associated) · `1=extinguishAssistee, 2=requestedState`
- F128 (associated) · `1=extinguishAssistant, 2=requestedState`
- F129 (associated) · `1=enabled, 2=supportSlot, 3=catapult, 4=switchRequested, 5=supportState`
- F12A (associated) · `1=sightDistance`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F131 (associated) · `1=actionIndex`
- F133 (associated) · `1=weaponReferencePair, 2=?, 3=?`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F13C (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=feedbackParam, 4=?`
- F13D (associated) · `1=wreckSeed`
- F13E (associated) · `1=effectSelector, 2=partIndex, 3=durationSeconds, 4=localPoint`
- F140 (associated) · `1=?`
- F141 (associated) · `1=objectReference`
- F142 (associated) · `1=worldPoint, 2=markerId, 3=markerType`
- F143 (associated) · `1=forceBenchmark`
- F144 (associated) · `1=directionByteA, 2=directionByteB, 3=directionByteC, 4=effectFlags`
- F148 (associated) · `1=evName`
- F14B (associated) · `1=?, 2=?, 3=?, 4=damageObjectIndex, 5=damageEntryIndex, 6=entryArgument`
- F14C (associated) · `1=entryKey, 3=?, 4=?, 5=?`
- F14D (associated) · `1=periscopeRequest`
- F14F (associated) · `1=slot, 2=flag, 3=command, 4=extra, 5=position, 6=nodeParam, 7=sequence`
- F150 (associated) · `1=slot, 2=flag, 3=nodeParam`
- F153 (unknown) · `6=?`
- F155 (associated) · `1=slot, 2=commandQueue`
- F156 (associated) · `1=groupStream`
- F157 (associated) · `1=objectReference, 4=objectReference`
- F158 (associated) · `1=respawnFlag, 2=matchValue`
- F159 (associated) · `1=objectReference, 2=eventKey`
- F15D (associated) · `1=fuseModeIndex`
- F15E (associated) · `1=eventKey, 2=crewKilledDelta`
- F15F (associated) · `1=objectRefA, 2=innerStream, 3=objectRefB`
- F162 (associated) · `1=ricochetSelector`
- F163 (associated) · `1=hintVisibility`
- F164 (associated) · `1=flag, 2=command, 3=position, 4=nodeParam, 5=sequence`
- F165 (associated) · `1=flag, 2=nodeParam`
- F167 (associated) · `1=shipStrategyAction`
- F169 (associated) · `1=crewHitUpdateFlag`
- F16A (associated) · `1=cameraScalar, 2=projectionEnabled, 3=worldPoint`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F16D (associated) · `1=engineControl`
- F16E (associated) · `1=enabled, 2=sightPair`
- F170 (associated) · `1=groupIndex`
- F172 (associated) · `1=objectRef`
- F173 (associated) · `1=dcExplosionDepth`
- F174 (associated) · `1=triggerCategory`
- F175 (associated) · `1=trackingId, 2=triggerGroup, 3=time`
- F176 (associated) · `1=hintSelector`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
- F17A (associated) · `1=weaponIndex, 2=cacheKey, 3=result`
- F17B (associated) · `1=weaponIndex, 2=addend`
- F17D (associated) · `1=key, 2=apply, 3=matchAndSlot, 4=timeCode`

## Single-field handler tests

Change one field at a time and compare handler traces with synthetic objects and globals. Reader omission tests are separate. In JSON, sharedLoad identifies a load seen in both static and dispatch traces. The checks list identifies specific assertions, without implying every condition or formula was validated.

Dispatch means the field was read from the handler entry. Local means a separate load-site test without proof of reachability. Unread includes early returns, unmet conditions and calls that pass an address without reading it. No entry means the handler is unresolved.

Differences cover writes, branches, arithmetic or bit operations and call snapshots. A changed register or stack snapshot does not establish script execution. Probes stop at unknown calls. F114 uses a substitute atan2. F0C8 stops before submission and sends nothing.

The table uses stateProbe. Comparisons and null references guide fixture generation. Each trial changes one field with the fixture held fixed. sharedLoad marks an entry read also found in the static index. differential preserves the earlier baseline. Wider stack capture can expose additional differences.

F056 #5 selects a regular critical hit at zero and a burn report otherwise. #6 passes through unchanged. F061 #5 stores 0.0 or 1.0 with unit flag 0x10 set. Otherwise the handler stores −1.0 before version processing. F163 updates the rearm hint only with 0x100 set and 0x10 clear.

**Cross-call comparison**　crossProbe varies one field at fixed initial state. executed follows the callee. assumed supplies a return value inferred from caller checks. ✓ means at least one pair returned. Changes are pooled across paths and may precede an interruption. They do not establish event delivery. Earlier labels describe the original probes.

**F061 gear update**　With unit flag 0x10 clear and post-version state 1, let b be field #5. A clear #6 writes one slot. A set #6 writes 1.0 to three slots when the controller mode byte differs from 1. In mode 1 use the effective bounds [L,H] from the bounds helper. Set y=b inside the inclusive interval and y=1−b outside. Store y in three slots. With a linked object, mode 1 computes q=clamp(trunc(255y),0,255) and the new flag is q/255 > 0.01. Other modes use true. A flag transition enters change handling. The later onGearStateChange path does not imply delivery on receipt.

## Field evidence and calculations

JSON keys combine ID, writer, reader and field number. W denotes a write group, R a direct reader case, A a handler trace and P a candidate store on a submit path. W/R/A use 2.63.0.50. P uses 2.63.0.54 and requires matching primitive signatures. P alone cannot establish the reaching value. Raw bit transfers do not establish units or quantization.

| Field | Role | Evidence | Encode → decode | Gate or effect | Initial bytes | Probe and differences |
|---|---|---|---|---|---|---|
| B001 #1 | ringReadCursor | WAP | u8 → u8 | — | 00 | local |
| B00C #1 | firstCursor | WA | u8 → u8 | — | 00 | dispatch · calls / cross-call branch, calls, write / assumed return ✓ calls |
| B00C #2 | secondCursor | WA | u8 → u8 | — | 00 | dispatch · calls / cross-call calls, write / assumed return ✓ calls |
| B00C #3 | syncStream | W | S → S | — | ? | unread |
| B013 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| B013 #2 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch |
| B013 #3 | ? | WRAP | ? → ? | — | 0000 | local |
| B013 #4 | ? | W | bit → bit | — | 00 | local |
| B01D #1 | ? | WR | T → T | — | ? | no entry |
| B01D #2 | ? | WR | T → T | — | ? | no entry |
| B01D #3 | ? | WR | B → B | — | ? | no entry |
| B01D #4 | ? | WR | T → T | — | ? | no entry |
| B01D #5 | ? | WR | B → B | — | ? | no entry |
| B01D #6 | ? | WR | u8 → u8 | — | ? | no entry |
| B01D #7 | ? | WR | S → S | — | ? | no entry |
| B01D #8 | ? | WR | bits32 → bits32 | — | ? | no entry |
| B01D #9 | ? | WR | bits32 → bits32 | — | ? | no entry |
| B01D #10 | ? | WR | f32 → f32 | — | ? | no entry |
| B01D #11 | ? | WR | f32 → f32 | — | ? | no entry |
| B01D #12 | ? | W | bit → bit | — | ? | no entry |
| B01D #13 | ? | WR | f32 → f32 | — | ? | no entry |
| B01D #14 | ? | WR | bits16 → bits16 | — | ? | no entry |
| B01D #15 | ? | W | bit → bit | — | ? | no entry |
| B01D #16 | ? | W | bit → bit | — | ? | no entry |
| B01D #17 | ? | WR | T → T | — | ? | no entry |
| B01D #18 | ? | WR | T → T | — | ? | no entry |
| B01D #19 | ? | WR | bits32 → bits32 | — | ? | no entry |
| B01D #20 | ? | W | bits96 → bits96 | — | ? | no entry |
| B01D #21 | ? | WR | bits32 → bits32 | — | ? | no entry |
| B01E #1 | resultReason | WRA | u8 → u8 | accept iff resultReason == 0; notify on rejection too | 00 | dispatch · branch · calls · math · write / cross-call branch, calls, math, write / assumed return ✓ branch, calls, math, write |
| B01E #2 | selectionText1 | WRA | T → T | resultReason == 0 | ? | dispatch · branch · calls · math · write |
| B01E #3 | selectionText2 | WRA | T → T | resultReason == 0 | ? | dispatch · branch · calls · math · write |
| B01E #4 | selectionValue | WRA | bits32 → bits32 | resultReason == 0 | 00000000 | dispatch · write / cross-call write / assumed return ✓ calls, write |
| B02C #1 | speed | WAP | f32 → f32 | enabled and 0 &lt;= speed &lt; 10 | 00000000 | dispatch · calls · math · write / cross-call ✓ branch, calls, math, write |
| B02C #2 | realtimeTriggers | W | bit → bit | — | 00 | dispatch · calls · write / cross-call ✓ branch, calls, math, write |
| B03D #1 | ? | WRA | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B03D #2 | ? | WRA | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B03D #3 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls |
| B03D #4 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls |
| B03D #5 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls |
| B03D #6 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | dispatch · calls / cross-call calls |
| B03D #7 | ? | WRA | ? → ? | — | ? | dispatch · write |
| B03D #8 | ? | WR | ? → ? | — | ? | dispatch · write |
| B03D #9 | ? | WR | ? → ? | — | ? | unread |
| B062 #1 | ? | WAP | ? → ? | — | 00000000 | local / assumed return ✓ branch, calls, math |
| B063 #1 | ? | W | ? → ? | — | ? | unread / cross-call branch, math |
| B067 #1 | ? | WAP | ? → ? | — | 0000 | dispatch · branch · calls · math / assumed return ✓ calls |
| B067 #2 | ? | WAP | ? → ? | — | 00 | local |
| B068 #1 | missionEvent | WP | u32 → u32 | unsigned event &lt;= 13 | 00000000 | local / cross-call branch, calls, math |
| B068 #2 | eventArgA | WP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls |
| B068 #3 | eventArgB | WP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls |
| B06E #1 | ? | WAP | ? → ? | — | 00000000 | dispatch · branch · calls |
| B06E #2 | ? | WAP | ? → ? | — | 00000000 | dispatch / cross-call ✓ calls |
| B072 #1 | senderIndex | WRP | bits32 → bits32 | — | 00000000 | unread |
| B072 #2 | flag | W | bit → bit | — | 00 | unread |
| B072 #3 | category | WRP | bits32 → bits32 | — | 00000000 | unread |
| B072 #4 | packedCommand | WRP | bits32 → bits32 | — | 00000000 | unread / cross-call ✓ branch |
| B072 #5 | selector | WRP | bits32 → bits32 | — | 00000000 | unread / cross-call ✓ branch |
| B072 #6 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | unread |
| B072 #7 | ? | WRP | ? → ? | — | 00000000 | unread |
| B072 #8 | ? | WRP | ? → ? | — | 00000000 | unread |
| B07B #1 | ? | WP | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B07B #2 | ? | WP | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B07B #3 | ? | WP | ? → ? | — | 00 | dispatch / cross-call  |
| B07D #1 | ? | WP | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B07D #2 | ? | WP | ? → ? | — | 00 | dispatch · calls / cross-call calls |
| B083 #1 | ? | WRAP | ? → ? | — | 00000000 | dispatch |
| B083 #2 | ? | WRAP | ? → ? | — | 00000000 | local |
| B083 #3 | ? | WRAP | ? → ? | — | 00000000 | dispatch · branch |
| B083 #4 | ? | WRAP | ? → ? | — | 00000000 | dispatch · branch |
| B083 #5 | ? | WRAP | ? → ? | — | 00000000 | dispatch · branch |
| B083 #6 | ? | WRAP | ? → ? | — | 00000000 | local |
| B083 #7 | ? | WRP | ? → ? | — | 00 | unread |
| B088 #1 | flag | W | bit → bit | — | 00 | local |
| B088 #2 | category | WRP | bits32 → bits32 | — | 00000000 | local |
| B088 #3 | packedCommand | WRP | bits32 → bits32 | — | 00000000 | dispatch · branch · math |
| B088 #4 | selector | WRP | bits32 → bits32 | — | 00000000 | dispatch · branch |
| B088 #5 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local |
| B088 #6 | ? | WRP | ? → ? | — | 00000000 | local |
| B088 #7 | ? | WRP | ? → ? | — | 00000000 | local |
| B090 #1 | ? | WA | ? → ? | — | 0000000000000000 | dispatch · calls / cross-call branch, calls, math |
| B090 #2 | ? | WA | ? → ? | — | 00000000 | dispatch · calls / cross-call calls |
| B091 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds | 0000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| B091 #2 | requiredVersion | WP | u8 → u8 | if mode & 4: tag == #2 | 00 | local / assumed return ✓ calls |
| B091 #3 | excludedVersion | WP | u8 → u8 | if mode & 4: tag != #3 | 00 | local / assumed return ✓ branch, calls, math |
| B092 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds | 0000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| B092 #2 | requiredVersion | WP | u8 → u8 | tag == #2 | 00 | local / assumed return ✓ branch, calls |
| B095 #1 | processed | WRAP | u32 → u32 | — | 00000000 | dispatch |
| B095 #2 | unmatched | WRAP | u32 → u32 | — | 00000000 | local |
| B095 #3 | untestable | WRAP | u32 → u32 | — | 00000000 | local |
| B095 #4 | smallDeviation | WRAP | u32 → u32 | — | 00000000 | local |
| B095 #5 | largeDeviation | WRAP | u32 → u32 | — | 00000000 | local |
| B095 #6 | duplicate | WRAP | u32 → u32 | — | 00000000 | local |
| B095 #7 | ? | WRP | u8 → u8 | — | 00 | unread |
| B098 #1 | ? | WR | ? → ? | — | 00000000 | unread |
| B098 #2 | ? | WR | ? → ? | — | 00000000 | unread |
| B098 #3 | unitName | WR | V → V | respawnInfoUpdated -> unitName lookup | ? | unread |
| B098 #4 | ? | WR | ? → ? | — | 00000000 | unread |
| B098 #5 | ? | W | bit → bit | — | 00 | unread |
| B098 #6 | ? | WR | ? → ? | — | 00000000 | unread |
| B098 #7 | ? | W | bit → bit | — | 00 | unread |
| B098 #8 | ? | WR | ? → ? | — | 00000000 | unread |
| B0C5 #1 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call branch, calls, math, write |
| B0C5 #2 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| B0C6 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local / cross-call branch, calls / assumed return branch, calls |
| B0C6 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | unread / cross-call ✓ branch, math |
| B0D0 #1 | ? | W | ? → ? | — | 00 | unread |
| B0D1 #1 | ? | W | ? → ? | — | 00 | no entry |
| B0D1 #2 | ? | W | ? → ? | — | ? | no entry |
| B0D3 #1 | sourceIndex | WRP | u32 → u32 | — | 00000000 | unread |
| B0D3 #2 | category | WRAP | u32 → u32 | 0 &lt;= category &lt;= 7 · cache category, position and duration without source index | 00000000 | dispatch · branch · calls · math / cross-call ✓ calls, write |
| B0D3 #3 | scatteredPosition | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread / cross-call ✓ write |
| B0D3 #4 | blinkDuration | WRAP | f32 → f32 | — | 00000000 | dispatch · calls / cross-call ✓ calls, write |
| B0D4 #1 | ? | WAP | ? → ? | — | 00000000 | dispatch · branch · calls / cross-call  |
| B0D4 #2 | ? | WAP | ? → ? | — | 000000000000000000000000 | local |
| B0E5 #1 | confirmedVersion | WAP | u8 → u8 | — | 00 | dispatch · write |
| B0F5 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| B0F5 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local / cross-call calls / assumed return calls |
| B0F5 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| B106 #1 | ? | WA | ? → ? | — | ? | unread |
| B106 #2 | ? | WA | ? → ? | — | 00 | dispatch |
| B107 #1 | queueStream | W | S → S | — | ? | no entry |
| B107 #2 | queueTag | W | u8 → u8 | — | 00 | no entry |
| B10B #1 | message | WA | T → T | — | 0000000000000000 | dispatch · branch · calls · math · write |
| B10B #2 | kickReason | WA | u8 → u8 | — | 00 | dispatch · write |
| B11D #1 | unitKey | WA | unitId & 2047 → u16 | — | 0000 | dispatch · calls / cross-call calls |
| B11D #2 | detectionBits | W | S → S | i != j: hi=max(i,j); lo=min(i,j); idx=hi*(hi-1)/2+lo; if in bounds pairs[idx]=1-inputBit[j] | ? | unread / cross-call branch, calls, math |
| B16B #1 | referencePoint | WAP | 3*f32 → 3*f32 | delta = referencePoint - objectPosition | 000000000000000000000000 | dispatch · branch · math · write |
| B16B #2 | ? | WAP | bits32 → bits32 | (flags & 0x100) == 0 | 00000000 | dispatch · write |
| D002 #1 | memberIndex | WAP | bits32 → bits32 | — | ? | dispatch |
| D002 #2 | position | WAP | 3*f32 → 3*f32 | cleanup: if squaredDistance > 10000 use reference + memberOffset | ? | local |
| D005 #1 | memberIndex | WAP | u32 → u32 | unsigned index &lt; count | 00000000 | dispatch |
| D005 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local |
| D005 #3 | ? | WAP | bits32 → bits32 | — | 00000000 | local |
| D006 #1 | ? | WAP | ? → ? | — | 00000000 | dispatch · branch · calls · math · write / cross-call math, write |
| D007 #1 | ? | WAP | ? → ? | — | 00000000 | dispatch · branch · calls · math / cross-call math |
| D007 #2 | ? | W | bit → bit | — | 00 | dispatch · branch · math · write / cross-call  |
| D008 #1 | memberIndex | WAP | bits32 → bits32 | — | 00000000 | dispatch · branch · math · write |
| D008 #2 | stateInput | WAP | i32 → i32 | y = x if old not in (7,8) or x >= 12 else (8 if 4 &lt;= x &lt;= 6 else 7). Clear non-null member link for old in (7,8). Reset group slot if y in (4,5) or (y == 6 and groupFlag). Store y in both slots. | 00000000 | dispatch · math · write |
| D009 #1 | phaseCode | WAP | i32 → i32 | phase >= 12 permits later cleanup | 00000000 | dispatch · write |
| D00A #1 | memberIndex | WAP | bits32 → bits32 | — | ? | dispatch · branch · math · write |
| D00A #2 | referencePosition | WAP | 3*f32 → 3*f32 | producer path for state &lt; 12: input + memberOffset; copy once | ? | dispatch · write |
| D00B #1 | memberIndex | WAP | bits32 → bits32 | — | 00000000 | dispatch · branch · math · write |
| D00B #2 | motionMultiplier | WAP | f32 → f32 | member.motionMultiplier = x | 00000000 | dispatch · write |
| D00F #1 | attachablesBlock | W | B → B | — | ? | unread |
| D01F #1 | position | WAP | 3*f32 → 3*f32 | — | ? | dispatch / cross-call  / assumed return  |
| D01F #2 | scale | WAP | f32 → f32 | — | ? | dispatch / cross-call  / assumed return  |
| D01F #3 | effectId | WAP | i32 → i32 | — | 00000000 | dispatch / cross-call branch, calls, math / assumed return  |
| D020 #1 | turretIndex | WRAP | bits32 → bits32 | — | ? | dispatch · branch · calls · math · write / cross-call ✓ math, write / assumed return ✓ math, write |
| D020 #2 | control0 | WRAP | f32 → f32 | — | ? | dispatch · write / cross-call ✓ write / assumed return ✓ write |
| D020 #3 | control1 | WRAP | f32 → f32 | — | ? | dispatch · write / cross-call ✓ write / assumed return ✓ write |
| D020 #4 | ? | WRP | ? → ? | — | ? | unread |
| D03E #1 | ? | WR | ? → ? | — | ? | unread |
| D03E #2 | ? | W | ? → ? | — | ? | unread |
| D03E #3 | ? | W | ? → ? | — | ? | unread |
| D03E #4 | ? | W | ? → ? | — | ? | unread |
| D03F #1 | cutsceneTimerState | W | bit → bit | — | 00 | dispatch · branch · calls · math · write |
| D041 #1 | slot | WAP | i16 → i16 | — | 0000 | dispatch · branch · math · write |
| D041 #2 | usePoint | W | bit → bit | — | 00 | dispatch · write |
| D041 #3 | referencePoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · write |
| D043 #1 | cameraOrientation | WR | 4*f32 → 4*f32 | xyzw to camera basis, zero quaternion uses identity on the matrix path | ? | dispatch · write |
| D043 #2 | cameraOffset | W | 3*f32 → 3*f32 | eye = resolved origin + world-axis offset before smoothing | ? | dispatch · write |
| D043 #3 | projectionScale | WR | f32 → f32 | FOV degrees = 2 * atan(1 / scale) * 180 / pi for positive scale | ? | dispatch · write |
| D043 #4 | cameraLocalOffset | W | 3*f32 → 3*f32 | unit-local fallback, camera-specific override possible | ? | dispatch · write |
| D043 #5 | aimDirection | W | 3*f32 → 3*f32 | (cos(a)cos(b), sin(b), -sin(a)cos(b)), inactive branch (1,0,0) | ? | dispatch · write |
| D043 #6 | cameraStateBit | W | bit → bit | does not gate #7 | ? | dispatch · write |
| D043 #7 | objectReference | WR | E → E | start at bit 481 for mask 0xFE, consume 16, 24 or 32 bits according to EID tag | ? | dispatch · write |
| D044 #1 | cameraListSlot | WP | bits32 → bits32 | — | 00000000 | dispatch · write |
| D045 #1 | localPlayer | WP | i32 → i32 | — | 00000000 | dispatch · branch · calls · math / cross-call  |
| D045 #2 | ? | WP | bits32 → bits32 | — | 00000000 | local |
| D046 #1 | ? | WAP | ? → ? | — | 0000 | dispatch · branch |
| D046 #2 | ? | WAP | ? → ? | — | 0000 | dispatch · branch |
| D079 #1 | unitKey | WP | u32 → u32 | — | 00000000 | no entry |
| D079 #2 | ? | W | bit → bit | — | 00 | no entry |
| D089 #1 | decalBlock | W | B → B | — | ? | unread / assumed return branch |
| D089 #2 | mode | WA | u32 → u32 | 0 &lt;= mode &lt;= 3 | ? | dispatch · calls / cross-call calls / assumed return branch, calls, math |
| D08E #1 | effectId | WRAP | i32 → i32 | — | ? | local / cross-call ✓ branch, calls, math / assumed return  |
| D08E #2 | position | WAP | 3*f32 → 3*f32 | — | ? | dispatch / cross-call ✓ calls / assumed return calls |
| D08E #3 | scale | WRP | f32 → f32 | — | ? | unread |
| D08E #4 | direction | WP | 3*f32 → 3*f32 | direction feeds basis construction only when supplied | ? | unread / cross-call ✓ branch, calls, math / assumed return branch, calls, math |
| D0AD #1 | delayed | W | bit → bit | — | 00 | dispatch · calls |
| D0FE #1 | ? | W | ? → ? | — | ? | no entry |
| D11B #1 | useKillStreaks | W | bit → bit | — | 00 | dispatch · write |
| D171 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch · write |
| F015 #1 | effectCondition | WAP | i32 → i32 | — | ? | dispatch / cross-call branch, calls, math, write |
| F015 #2 | selector + data | WAP | 16 + 32 → 16 + 32 | — | ? | dispatch · write / cross-call write |
| F016 #1 | partIndex | WP | bits32 → bits32 | — | 00000000 | unread |
| F017 #1 | partIndex | WP | bits32 → bits32 | — | 00000000 | unread |
| F01A #1 | triggerGroup | WAP | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ branch, calls, math |
| F01A #2 | memberSelector | WAP | i32 → i32 | -1 visits the group, otherwise match the member ordinal | 00000000 | dispatch · calls / cross-call ✓ branch, calls, math |
| F01B #1 | trigger | WAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F01B #2 | groupAndAmmo | WAP | u8 → triggerGroup = q >> 4, ammoGroup = q & 15 | trigger and triggerGroup match · request ammunition group change | 00 | dispatch · calls / cross-call ✓ branch, calls, math |
| F01C #1 | weaponGroup | WAP | u8 → u8 | — | 00 | dispatch · branch · math |
| F026 #1 | axisIndex | WAP | u32 → u32 | — | 00000000 | dispatch · branch · math · write |
| F026 #2 | axisSnapshot | WAP | f32 → f32 | — | 00000000 | dispatch · write |
| F026 #3 | enabled | W | bit → bit | — | 00 | dispatch · branch · math · write |
| F027 #1 | axisIndex | WAP | u32 → u32 | — | 00000000 | dispatch · branch · math · write |
| F027 #2 | axisSnapshot | WAP | f32 → f32 | — | 00000000 | dispatch · write |
| F027 #3 | enabled | W | bit → bit | — | 00 | dispatch · branch · math · write |
| F028 #1 | ? | WA | ? → ? | — | ? | local / cross-call calls, math / assumed return ✓ calls, math |
| F028 #2 | ? | W | ? → ? | — | ? | unread / cross-call branch, calls, math / assumed return branch, calls, math, write |
| F028 #3 | ? | W | ? → ? | — | ? | unread / assumed return math |
| F02F #1 | base | WAP | i8 → i8 | — | 00 | local |
| F02F #2 | onPlayer | WAP | i32 → i32 | — | 00000000 | local |
| F02F #3 | pos | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | local |
| F030 #1 | ? | WRAP | ? → ? | — | ? | local |
| F030 #2 | position | WAP | 3*f32 → 3*f32 | — | ? | unread |
| F030 #3 | ? | WRP | ? → ? | — | ? | local |
| F030 #4 | ? | WAP | ? → ? | — | ? | local |
| F030 #5 | ? | WRAP | ? → ? | — | ? | local |
| F030 #6 | ? | W | bit → bit | — | ? | local |
| F030 #7 | ? | W | bit → bit | — | ? | local |
| F030 #8 | spawnBase | WRAP | bits32 → bits32 | — | ? | local / cross-call calls |
| F030 #9 | spawnArea | WRAP | bits32 → bits32 | — | ? | local / cross-call  |
| F030 #10 | ? | WRAP | ? → ? | — | ? | local |
| F030 #11 | ? | WRAP | ? → ? | — | ? | local |
| F031 #1 | partKey | WRAP | u32 → u32 | — | 00000000 | dispatch · calls / cross-call branch, calls, math, write |
| F031 #2 | hashInput | WRAP | u32 → u32 | — | 00000000 | dispatch · calls / cross-call calls |
| F031 #3 | stateSelector | W | bit → bit | — | 00 | dispatch · calls / cross-call calls |
| F031 #4 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call calls |
| F037 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch |
| F037 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local |
| F03B #1 | ? | WA | ? → ? | — | ? | local |
| F04D #1 | mode | W | bit → bit | — | 00 | local |
| F04D #2 | fuelIndex | WRAP | i32 → i32 | — | 00000000 | local |
| F04D #3 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread |
| F04D #4 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread |
| F04D #5 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread |
| F04E #1 | deathPosition | WP | 3*f32 → 3*f32 | explosion path requires y - surfaceHeight > 10 | 000000000000000000000000 | unread / cross-call branch, calls, math / assumed return branch, calls, math, write |
| F04F #1 | fragmentIndex | WAP | index & 255 or constant 1 → u8 | unit version matches | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F04F #2 | unitVersion | WAP | u8 → u8 | — | 00 | dispatch · branch · calls |
| F04F #3 | ? | WP | f32(globalDouble) → f32 | — | 00000000 | unread |
| F052 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | dispatch · branch · calls · math · write |
| F052 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count | 0000 | dispatch · branch · calls · math · write / cross-call ✓ branch, calls, math, write |
| F052 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=0 | 0000 | dispatch · calls · write / cross-call ✓ calls, write |
| F052 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=0 | 0000 | dispatch · calls · write / cross-call ✓ calls, write |
| F055 #1 | ? | W | bit → bit | — | 00 | local |
| F055 #2 | ? | W | bit → bit | — | 00 | local |
| F056 #1 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call branch, calls, math / assumed return branch, calls, math |
| F056 #2 | ? | WRA | ? → ? | — | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F056 #3 | ? | WR | ? → ? | — | ? | unread |
| F056 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call calls / assumed return calls |
| F056 #5 | burnReport | WRA | u8 → u8 | HUD key = burn if x != 0 else crit | 00 | dispatch · calls / cross-call calls / assumed return calls |
| F056 #6 | reportByte | WRA | u8 → u8 | pass byte unchanged to critical hit report | 00 | dispatch · calls / cross-call calls / assumed return calls |
| F058 #1 | ? | WRA | ? → ? | — | ? | dispatch · branch · calls · math / cross-call branch, calls, math / assumed return branch, calls, math |
| F058 #2 | ? | WRA | ? → ? | — | ? | local |
| F058 #3 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | dispatch · calls / cross-call branch, calls, math / assumed return branch, calls, math |
| F058 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | dispatch · calls / cross-call calls / assumed return calls |
| F058 #5 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls / assumed return calls |
| F058 #6 | ? | WRA | ? → ? | — | ? | dispatch · branch · calls · math / cross-call branch, calls, math / assumed return branch, calls, math |
| F058 #7 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls / assumed return calls |
| F058 #8 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call calls / assumed return calls |
| F058 #9 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls / assumed return calls |
| F058 #10 | ? | WRA | ? → ? | — | ? | local |
| F058 #11 | ? | WRA | ? → ? | — | ? | dispatch / cross-call  / assumed return  |
| F058 #12 | ? | WRA | ? → ? | — | ? | unread |
| F058 #13 | ? | WRA | ? → ? | — | ? | local |
| F058 #14 | ? | WRA | ? → ? | — | ? | local |
| F058 #15 | ? | WRA | ? → ? | — | ? | dispatch / cross-call  / assumed return  |
| F058 #16 | ? | WRA | ? → ? | — | ? | local |
| F05B #1 | ? | WAP | ? → ? | — | 0000 | dispatch · branch · math |
| F061 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F061 #2 | pairSelectorA | W | bit → bit | — | 00 | dispatch / cross-call ✓ write |
| F061 #3 | pairSelectorB | W | bit → bit | — | 00 | dispatch / cross-call ✓ write |
| F061 #4 | pairSelectorC | W | bit → bit | — | 00 | dispatch / cross-call ✓ write |
| F061 #5 | gearControlBit | W | bit → bit | initial gear control = float(bit) if (unitFlags & 0x10) else -1.0 before version processing | 00 | dispatch · branch · math · write / cross-call ✓ branch, math, write |
| F061 #6 | gearUpdateMode | W | bit → bit | post-version state 1: false writes one control slot, true runs three-slot update | 00 | dispatch / cross-call ✓ branch, calls, write |
| F06A #1 | message | WRA | V → V | — | ? | local |
| F06A #2 | speaker | WRA | V → V | — | ? | local |
| F06A #3 | teamIdx | WRA | bits32 → bits32 | teamIdx == 0 &#124;&#124; teamIdx == localTeam | 00000000 | dispatch · branch · calls · math |
| F06A #4 | showInGame | W | bit → bit | — | 00 | dispatch · calls / cross-call calls |
| F06F #1 | ? | W | bit → bit | received=1; latest=(input==1) | 00 | dispatch · branch · write |
| F070 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | dispatch · branch · calls · math · write |
| F070 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count | 0000 | dispatch · branch · calls · math · write / cross-call ✓ branch, calls, math, write |
| F070 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=1 | 0000 | dispatch · calls · write / cross-call ✓ calls, write |
| F070 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=1 | 0000 | dispatch · calls · write / cross-call ✓ calls, write |
| F077 #1 | actionFlags | WAP | u8 → repair=q&1; resupply=(q>>1)&1; refuel=(q>>2)&1 | — | 00 | local / cross-call ✓ branch, calls, math |
| F078 #1 | playerId | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| F078 #2 | unlockKey | WR | V → V | — | ? | unread |
| F078 #3 | stage | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| F078 #4 | wp | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| F078 #5 | exp | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| F07A #1 | updateSequence | WA | u8 → u8 | — | 00 | dispatch · calls / cross-call calls |
| F07A #2 | team | WA | u8 → u8 | — | 00 | dispatch · calls / cross-call calls |
| F07A #3 | innerStream | W | S → S | — | ? | unread / cross-call math |
| F07C #1 | updateSequence | WA | u8 → u8 | — | 00 | dispatch · calls / cross-call calls |
| F07C #2 | timers | W | S → S | — | ? | unread / cross-call math |
| F07E #1 | ? | WAP | ? → ? | — | 00 | dispatch · calls |
| F07F #1 | targetRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | local |
| F07F #2 | direction | WAP | 3*f32 → 3*f32 | finite v: reject dot(v,v) below 0.001, otherwise normalize v | ? | local / cross-call ✓ branch, calls, math, write / assumed return ✓ branch, calls, math, write |
| F07F #3 | scale | WAP | f32 → f32 | finite x: clamp(x, 0.5, 4.0) after direction validation | 00000000 | local / cross-call ✓ branch, math / assumed return ✓ branch, math |
| F082 #1 | countEffects | WRAP | i32 → i32 | — | 00000000 | dispatch · branch · math · write |
| F082 #2 | delay | WRAP | 2*f32 → 2*f32 | — | 0000000000000000 | dispatch · write |
| F082 #3 | offset | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · write |
| F082 #4 | radiusOffset | WRAP | 2*f32 → 2*f32 | — | 0000000000000000 | dispatch · write |
| F08F #1 | translation | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · write / cross-call  |
| F08F #2 | rotation | WRAP | 4*f32 → 4*f32 | allZero => identity | 00000000000000000000000000000000 | dispatch · branch · calls · math · write / cross-call branch, calls, math |
| F08F #3 | registrationIndex | WRAP | i32 → i32 | index >= 0 | 00000000 | dispatch · branch · calls · math · write / cross-call calls |
| F08F #4 | ? | WRP | 1.0f on observed sender → ? | — | 00000000 | unread |
| F091 #1 | ? | W | ? → ? | — | 00000000 | unread |
| F091 #2 | ? | W | ? → ? | — | 00000000 | unread |
| F093 #1 | objectKey | WRAP | u16 → u16 | — | 0000 | dispatch · calls / cross-call ✓ calls / assumed return ✓ calls |
| F093 #2 | ? | WRP | ? → ? | — | 00000000 | unread |
| F093 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F093 #4 | ? | WR | ? → ? | — | 00000000000000000000000000000000 | unread |
| F093 #5 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F093 #6 | unitVersion | WRP | u8 → u8 | — | 00 | unread / assumed return branch, calls, math |
| F093 #7 | ? | W | bit → bit | — | 00 | unread |
| F093 #8 | ? | W | bit → bit | — | 00 | unread |
| F095 #1 | team | WP | u8 → u8 | — | 00 | dispatch · branch · write / cross-call branch, calls, write |
| F095 #2 | disableAfter | WP | i32 → i32 | — | 00000000 | dispatch · write / cross-call calls, write |
| F09C #1 | economyKey | WRA | bits64 → bits64 | — | 0000000000000000 | dispatch · branch · calls |
| F09C #2 | lookupA | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — | ? | unread |
| F09C #3 | lookupB | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — | ? | unread |
| F09C #4 | quantityDelta | WR | i32 → i32 | — | 00000000 | unread |
| F09D #1 | ? | WA | ? → ? | — | ? | dispatch · branch · calls · math |
| F09D #2 | ? | W | ? → ? | — | ? | unread |
| F09D #3 | ? | W | ? → ? | — | ? | unread |
| F09F #1 | triggerNo | WAP | i16 → i16 | 0 &lt;= triggerNo &lt; groupCount | 0000 | dispatch · branch · calls · math · write |
| F09F #2 | gunNo | WAP | i16 → i16 | 0 &lt;= gunNo &lt; gunCount | 0000 | dispatch · branch · calls · math · write |
| F09F #3 | beltRounds | WAP | bits32 → bits32 | — | 00000000 | dispatch · calls · write / cross-call calls, write |
| F0A0 #1 | trigger | WAP | i32 → i32 | visit non-null weapons in the trigger group | 00000000 | dispatch · branch · calls · math |
| F0A1 #1 | triggerGroup | WAP | i8 → i8 | — | 00 | dispatch · branch · write |
| F0A1 #2 | reloadTime | WAP | bits32 → bits32 | — | 00000000 | dispatch · branch · calls · math · write |
| F0A5 #1 | artilleryPoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | local / cross-call ✓ branch, math |
| F0A6 #1 | targetCenter | WAP | 3*f32 → 3*f32 | — | ? | local |
| F0A6 #2 | seed | WRAP | bits32 → bits32 | — | ? | local |
| F0A6 #3 | startTime | WRAP | f32 → f32 | — | ? | local |
| F0A6 #4 | lookupKey | WRAP | bits64 → bits64 | — | 0000000000000000 | local |
| F0A7 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local |
| F0AC #1 | ? | W | bit → bit | — | 00 | local / cross-call calls / assumed return branch, calls, math, write |
| F0AC #2 | ? | W | ? → ? | — | 000000000000000000000000 | unread / cross-call calls, math / assumed return calls, math |
| F0AC #3 | ? | WRAP | ? → ? | — | 00000000 | local / cross-call branch, calls, math, write / assumed return branch, calls, math, write |
| F0AC #4 | ? | WRA | ? → ? | — | 0000000000000000 | dispatch / cross-call  / assumed return ✓  |
| F0AC #5 | ? | WRA | ? → ? | — | 00000000 | dispatch / cross-call  / assumed return ✓  |
| F0AC #6 | ? | WRA | ? → ? | — | 00000000 | dispatch · calls / cross-call calls / assumed return ✓ calls |
| F0AC #7 | ? | WRA | ? → ? | — | 00000000 | local / cross-call  / assumed return  |
| F0AC #8 | ? | WRA | ? → ? | — | 00000000 | local / cross-call math / assumed return math |
| F0AC #9 | ? | WRA | ? → ? | — | 00000000 | local / cross-call  / assumed return  |
| F0AC #10 | ? | WRA | ? → ? | — | 00000000 | local / cross-call calls / assumed return calls |
| F0AC #11 | ? | WRA | ? → ? | — | 00000000 | local / cross-call calls / assumed return calls |
| F0AC #12 | damageTypeInput | WRAP | i32 → -1 if x &lt; 0 else x before validation | — | 00000000 | dispatch · calls / cross-call branch, calls, math, write / assumed return ✓ calls |
| F0AC #13 | ? | WRA | ? → ? | — | 00000000 | local / cross-call  / assumed return  |
| F0AC #14 | ? | W | bit → bit | — | 00 | local / cross-call branch, calls / assumed return branch, calls |
| F0B1 #1 | weaponSlot | WAP | u8 → u8 | slot &lt; count and weapon present with expected type | 00 | dispatch |
| F0B1 #2 | beltIdx | WAP | u8 → u8 | beltIdx &lt; beltCount · store selected belt | 00 | local |
| F0B1 #3 | beltCounterPhase | WAP | u8 → u8 | d = q - old % max(1,period). If d != 0 store (old + d) & 65535 | 00 | local |
| F0B2 #1 | p0 | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | no entry |
| F0B2 #2 | p1 | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | no entry |
| F0B2 #3 | color0 | WRP | u8 → u8 | — | 00 | no entry |
| F0B2 #4 | color1 | WR | u8 → u8 | — | 00 | no entry |
| F0B2 #5 | color2 | WR | u8 → u8 | — | 00 | no entry |
| F0B2 #6 | color3 | WR | u8 → u8 | — | 00 | no entry |
| F0B2 #7 | displayParam | WR | bits32 → bits32 | — | cdcccc3d | no entry |
| F0B3 #1 | center | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | no entry |
| F0B3 #2 | radius | WRP | f32 → f32 | — | 00000000 | no entry |
| F0B3 #3 | ? | WRP | u8 → u8 | — | 00 | no entry |
| F0B3 #4 | ? | WR | u8 → u8 | — | 00 | no entry |
| F0B3 #5 | ? | WR | u8 → u8 | — | 00 | no entry |
| F0B3 #6 | ? | WR | u8 → u8 | — | 00 | no entry |
| F0B3 #7 | ? | WRP | u8 → u8 | — | 00 | no entry |
| F0B3 #8 | displayParam | WRP | bits32 → bits32 | — | cdcccc3d | no entry |
| F0BC #1 | objectRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local / assumed return branch, calls, math |
| F0BC #2 | eventStream | W | S → S | — | ? | unread / assumed return branch, calls, math, write |
| F0BD #1 | weaponSlot | WAP | u8 → u8 | — | 00 | dispatch |
| F0BD #2 | ammoIndex | WAP | u8 → u8 | — | 00 | local |
| F0BD #3 | ammoCount | WAP | bits32 → bits32 | — | 00000000 | local |
| F0BF #1 | recordIndex | WP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ calls |
| F0BF #2 | rangeId | WP | u16 → u16 | — | 0000 | dispatch · calls / cross-call ✓ calls |
| F0BF #3 | delta | WP | f32 → f32 | f32(previous+delta) | 00000000 | dispatch · calls / cross-call ✓ calls |
| F0C0 #1 | missionResultPath | W | bit → bit | — | 00 | dispatch · branch · calls · math |
| F0C0 #2 | resultBit | W | bit → bit | result=q+1 | 00 | dispatch · calls · math / cross-call calls, math |
| F0C1 #1 | ? | WA | ? → ? | — | 0000000000000000 | dispatch · branch · calls · math |
| F0C1 #2 | ? | WA | ? → ? | — | ? | local |
| F0C1 #3 | ? | WA | ? → ? | — | ? | local |
| F0C2 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | local / assumed return ✓ branch, calls |
| F0C2 #2 | ? | WA | ? → ? | — | 00000000 | dispatch / cross-call  / assumed return ✓  |
| F0C2 #3 | ? | W | ? → ? | — | ? | unread / cross-call branch, calls, math / assumed return branch, calls, math |
| F0C3 #1 | ? | WA | ? → ? | — | 0000000000000000 | dispatch · calls / cross-call calls |
| F0C3 #2 | ? | WA | ? → ? | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math |
| F0C3 #3 | ? | W | ? → ? | — | ? | unread |
| F0C4 #1 | ? | WP | ? → ? | — | 00 | local |
| F0C7 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch · math · write |
| F0C8 #1 | orderItem | W | T → T | null pointer -> empty string; rejection result = 1 | 0000000000000000 | dispatch · calls |
| F0C9 #1 | ? | WP | ? → ? | — | 00 | dispatch · calls |
| F0CA #1 | repairAssistee | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch · calls |
| F0CA #2 | requestedState | W | bit → bit | — | 00 | local |
| F0CC #1 | rotation | WRA | 4*f32 → 4*f32 | — | 00000000000000000000000000000000 | dispatch · branch · math · write |
| F0CC #2 | relativeOffset | WA | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · math · write |
| F0CC #3 | direction | WA | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · branch · math · write |
| F0CC #4 | ? | WRA | i16 → i16 | — | 0000 | dispatch · write |
| F0CC #5 | viewScalar | WRA | f32 → f32 | — | 00000000 | dispatch · math · write |
| F0CC #6 | resolveReference | W | bit → bit | — | 00 | dispatch · branch · calls · math · write |
| F0CC #7 | objectReference | WR | E → E | lookup only if #6 | ? | local |
| F0CF #1 | slot | WRAP | u8 → u8 | — | 00 | dispatch |
| F0CF #2 | point | W | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread |
| F0CF #3 | transform | W | bit → bit | — | 00 | local |
| F0CF #4 | updateHistory | W | bit → bit | — | 00 | local |
| F0D2 #1 | player | WRA | i32 → i32 | on_order_result_received: player -> playerId | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F0D2 #2 | orderId | WR | V → V | — | ? | unread |
| F0D2 #3 | score | WRA | f32 → f32 | on_order_result_received: param -> score | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F0D2 #4 | wp | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F0D2 #5 | exp | WRA | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F0D5 #1 | mode | WAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ branch, calls, math |
| F0D5 #2 | branch | W | bit → bit | — | 00 | dispatch · branch · calls · math |
| F0D6 #1 | trigger | WAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F0D6 #2 | groupPair | WAP | u8 → triggerGroup=q>>4, ammoGroup=q&15 | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math |
| F0D6 #3 | distanceLimit | WAP | u16 → f32(u16(q)) meters | — | 0000 | dispatch · calls / cross-call ✓ calls, math |
| F0D7 #1 | markerPoint | WAP | 3*f32 → 3*f32 | one producer adds unit__invulnerabilityOffset componentwise | 000000000000000000000000 | dispatch · branch · calls · math / cross-call ✓ branch, calls, math, write |
| F0D7 #2 | ? | WRAP | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls, write |
| F0D7 #3 | ? | WRAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ calls, write |
| F0D7 #4 | rangeSelector | WRAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ calls, write |
| F0D7 #5 | markerScalar | WRAP | f32 → f32 | — | 00000000 | dispatch · calls / cross-call ✓ calls, write |
| F0D7 #6 | ? | WRP | ? → ? | — | 00 | unread |
| F0D7 #8 | markerType | WRAP | u8 → u8 | type 7 uses object keys #9 and #10, first object required | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F0D7 #9 | objectKeyA | WRAP | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call ✓ calls, write |
| F0D7 #10 | objectKeyB | WRAP | bits32 → bits32 | — | 00000000 | local |
| F0D8 #1 | mapPoint | W | 3*f32 → 3*f32 | mapReady && dx != 0 && dz != 0 => project; else origin | 000000000000000000000000 | unread |
| F0D8 #2 | queuedScalar | WA | f32 → f32 | — | 00000000 | local |
| F0D8 #3 | exclusionTag | WA | u8 → u8 | tag != localTag | 00 | local |
| F0DD #1 | ? | WAP | ? → ? | — | 00000000 | dispatch · branch |
| F0DF #1 | ? | WRA | ? → ? | — | ? | local / cross-call branch, calls, math / assumed return branch, calls, math |
| F0DF #2 | ? | WR | ? → ? | — | ? | unread / cross-call branch, calls, math / assumed return branch, calls, math |
| F0DF #3 | ? | WRA | ? → ? | — | ? | dispatch · calls / cross-call calls, math / assumed return calls, math |
| F0DF #4 | ? | W | bit → bit | — | ? | dispatch · branch · calls · math |
| F0E1 #1 | crewTimerRequest | W | bit → bit | — | 00 | local |
| F0E2 #1 | start | W | bit → bit | — | 00 | unread / cross-call calls |
| F0E2 #2 | withMedkit | W | bit → bit | — | 00 | unread / cross-call calls |
| F0E6 #1 | localImpulse | WP | 3*f32 → 3*f32 | worldImpulse = R * J | 000000000000000000000000 | unread |
| F0E6 #2 | localPoint | WP | 3*f32 → 3*f32 | worldPoint = R * p + t before geometry processing | 000000000000000000000000 | unread |
| F0E7 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E7 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E7 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E8 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E8 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E8 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | unread |
| F0E8 #4 | ? | WRP | ? → ? | — | 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 | unread |
| F0E9 #1 | hitEffectStream | W | S → S | — | ? | unread / cross-call math / assumed return math |
| F0EC #1 | ? | W | ? → ? | — | ? | unread / cross-call branch, calls, math / assumed return branch, calls, math |
| F0EF #1 | recordIndex | W | u8 → u8 | — | 00 | local / assumed return calls |
| F0EF #2 | recordValues | W | S → S | read i16 and sign extend to i32, bounded by local count | ? | unread / cross-call math |
| F0F0 #1 | distanceMeters | WAP | f32 → f32 | step &lt; 0: skip; d=f32(distance+offset); step == 0: d; else f32(trunc(f32(f32(d+f32(step*0.5))/step))*step) | 00000000 | dispatch · calls / cross-call ✓ calls |
| F0F6 #1 | onlyBinocularUse | W | bit → bit | — | 00 | dispatch · branch |
| F0F6 #2 | success | W | bit → bit | — | 00 | local |
| F0FB #1 | singleShotByTurret | W | bit → bit | — | 00 | dispatch |
| F0FD #1 | isAlternativeShotFreq | W | bit → bit | — | 00 | dispatch · calls / cross-call branch, calls, math |
| F0FF #1 | steamState | WP | bits32 → bits32 | — | 00000000 | dispatch · write |
| F100 #1 | isSeparatedEnginesControl | W | bit → bit | — | 00 | dispatch · branch · calls · write |
| F101 #1 | repairAssistant | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, write |
| F101 #2 | requestedState | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ calls |
| F102 #1 | ? | W | ? → ? | — | 000000000000000000000000 | no entry |
| F102 #2 | ? | WR | ? → ? | — | ? | no entry |
| F102 #3 | ? | WR | ? → ? | — | 00 | no entry |
| F102 #4 | ? | WR | ? → ? | — | 00 | no entry |
| F102 #5 | ? | WR | ? → ? | — | 00 | no entry |
| F102 #6 | ? | WR | ? → ? | — | 00 | no entry |
| F102 #7 | ? | WR | ? → ? | — | 00000000 | no entry |
| F102 #8 | ? | WR | ? → ? | — | 00000000 | no entry |
| F103 #1 | consoleText | WA | T → T | local console setting · null pointer -> empty string | 0000000000000000 | local |
| F104 #1 | unitRef | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, math |
| F104 #2 | partNameIndex | WRAP | i16 → i16 | — | 0000 | dispatch · calls / cross-call ✓ calls |
| F104 #3 | level | WRAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ calls |
| F104 #4 | source | WRAP | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ calls |
| F108 #1 | irProjectorEnabled | W | bit → bit | — | 00 | dispatch · branch · calls |
| F10A #1 | requestedMode | WAP | i32 → i32 | — | 00000000 | dispatch · branch · calls · math |
| F10A #2 | previousMode | WAP | i32 → i32 | — | 00000000 | dispatch |
| F10F #1 | designation | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | local |
| F114 #1 | aimDirection | WP | 3*f32 → 3*f32 | radians: yaw=0 if max(abs(x),abs(z)) &lt; f32(1e-7) else -atan2(z,x); pitch=atan2(y,sqrt(x*x+z*z)) | 000000000000000000000000 | dispatch · branch · calls · math · write |
| F116 #1 | statusInput | WP | bits32 → bits32 | SUCCESS if value == 2 else FAIL | 00000000 | dispatch |
| F117 #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — | ? | unread / cross-call branch, math |
| F117 #2 | feedbackFlags | WA | u8 → u8 | — | ? | dispatch · calls / cross-call ✓ calls |
| F117 #3 | ? | WA | f32 → f32 | — | ? | dispatch · calls / cross-call ✓ calls |
| F118 #1 | unitRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, math |
| F118 #2 | partNameIndex | WAP | i16 → i16 | — | 0000 | dispatch · calls / cross-call ✓ calls |
| F119 #1 | opticsRequest | W | bit → bit | — | 00 | unread / cross-call branch, calls, math |
| F11E #1 | ? | W | bit → bit | — | 00 | local |
| F11E #2 | slotSelector | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ branch / assumed return ✓ branch |
| F11E #3 | ? | WRAP | i32 → i32 | — | 00000000 | local |
| F11E #4 | branch | WRAP | u8 → u8 | — | 00 | local / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F11E #5 | ? | W | bit → bit | — | 00 | local |
| F11E #6 | ? | W | bit → bit | — | 00 | local |
| F11E #7 | ? | WRP | 12*f32 → 12*f32 | — | 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 | unread / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F11F #1 | stealthEnabled | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math |
| F121 #1 | protectionIndex | WAP | i32 → i32 | — | 00000000 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F121 #2 | worldPoint | WP | 3*f32 → 3*f32 | direction from unit to worldPoint | 000000000000000000000000 | unread / cross-call ✓  |
| F124 #1 | shovelRequest | W | bit → bit | — | 00 | dispatch / cross-call ✓  |
| F125 #1 | lockRequest | W | bit → bit | if request != (state > 0): pending = !applied | 00 | dispatch · branch · math · write |
| F125 #2 | weaponTrigger | WAP | i32 → i32 | 0 &lt;= slot &lt;= 7 | 00000000 | dispatch · branch · math |
| F126 #1 | lockRequest | W | bit → bit | if request != (state > 0): pending = !applied | 00 | dispatch · branch · math · write |
| F126 #2 | weaponTrigger | WAP | i32 → i32 | only decode wire trigger for mask & 4, require mapped seeker slot in 0..7 | 00000000 | dispatch · branch · math |
| F127 #1 | extinguishAssistee | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · branch · calls |
| F127 #2 | requestedState | W | bit → bit | — | 00 | local |
| F128 #1 | extinguishAssistant | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, write |
| F128 #2 | requestedState | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ calls |
| F129 #1 | enabled | W | bit → bit | — | 00 | dispatch · calls |
| F129 #2 | supportSlot | WRAP | i32 → i32 | — | 00000000 | local |
| F129 #3 | catapult | WRAP | i32 → i32 | skip catapult for negative index | 00000000 | dispatch · calls |
| F129 #4 | switchRequested | W | bit → bit | — | 00 | unread |
| F129 #5 | supportState | WRAP | f32 → f32 | — | 00000000 | local |
| F12A #1 | sightDistance | WAP | f32 → f32 | unit valid && !isnan(q) && q != previous | 00000000 | dispatch · branch · calls · math |
| F131 #1 | actionIndex | WAP | i32 → i32 | — | 00000000 | dispatch · write |
| F133 #1 | weaponReferencePair | WP | u16 + u32 → shortId + weaponKey | — | ? | unread |
| F133 #2 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call ✓ branch, calls, math |
| F133 #3 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call ✓ calls, math |
| F133 #4 | ? | WR | ? → ? | — | ? | unread |
| F134 #1 | ? | WAP | ? → ? | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F139 #1 | arePriSecTriggersCombined | W | bit → bit | — | 00 | dispatch · branch · calls |
| F13A #2 | partIndex | WAP | i16 → i16 | 0 &lt;= index &lt; count | 0000 | dispatch · branch · calls · math |
| F13A #3 | ratio | WAP | trunc(f32(clamp(t,0,1)*255)) → f32(q/255) | — | 00 | dispatch · calls · math / cross-call ✓ calls, math |
| F13C #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — | ? | unread / cross-call branch, math |
| F13C #2 | feedbackFlags | WRA | u8 → u8 | — | ? | dispatch · calls / cross-call ✓ calls |
| F13C #3 | feedbackParam | WRA | u8 → u8 | — | ? | dispatch · calls / cross-call ✓ calls |
| F13C #4 | ? | WRA | f32 → f32 | — | ? | dispatch · calls / cross-call ✓ calls |
| F13D #1 | wreckSeed | WAP | u32 → u32 | s=(seed+0x9e3779b9)&0xffffffff; p=(s^(s>>16))*0x21f0aaad; first=(((p^(p>>32))&0xffffffff)>>9)/8388608 | 00000000 | dispatch · calls / cross-call ✓ calls / assumed return calls |
| F13E #1 | effectSelector | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ calls, write / assumed return ✓ calls |
| F13E #2 | partIndex | WRAP | i32(i16(index)) → i32 | — | 00000000 | dispatch · calls / cross-call ✓ calls, write / assumed return ✓ calls |
| F13E #3 | durationSeconds | WRAP | f32 → f32 | regular queue: remaining -= frameTime | 00000000 | dispatch · calls / cross-call ✓ calls, write / assumed return ✓ calls |
| F13E #4 | localPoint | WP | 3*f32 → 3*f32 | world = objectTransform(localPoint) | 000000000000000000000000 | unread / cross-call ✓ write |
| F140 #1 | ? | W | bit → bit | — | 00 | dispatch · branch · calls · math |
| F140 #2 | ? | WAP | ? → ? | — | 00000000 | dispatch · calls / cross-call ✓ calls |
| F141 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F141 #2 | ? | WAP | ? → ? | — | 000000000000000000000000 | local |
| F142 #1 | worldPoint | WP | 3*f32 → 3*f32 | map uses (x,z), HUD projects (x,y,z) | 000000000000000000000000 | unread / cross-call ✓ write |
| F142 #2 | markerId | WAP | bits32 → bits32 | — | 00000000 | dispatch · calls / cross-call branch, calls, math, write |
| F142 #3 | markerType | W | bit → bit | — | 00 | dispatch · branch · calls / cross-call ✓ branch, calls, math, write |
| F143 #1 | forceBenchmark | W | bit → bit | — | 00 | dispatch · write |
| F144 #1 | directionByteA | WRAP | u8 → u8 | — | 00 | dispatch / cross-call calls, math |
| F144 #2 | directionByteB | WRAP | u8 → u8 | — | 00 | dispatch / cross-call calls, math |
| F144 #3 | directionByteC | WRAP | u8 → u8 | — | 00 | dispatch / cross-call branch, calls, math |
| F144 #4 | effectFlags | WRAP | u8 → accumulated flags, crew hit = (q & 4) != 0 | — | 00 | local / cross-call calls |
| F148 #1 | evName | WA | V → V | — | ? | local |
| F14B #1 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call ✓ branch, calls |
| F14B #2 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call ✓ branch, calls |
| F14B #3 | ? | W | bit → bit | — | ? | dispatch · calls / cross-call ✓ branch, calls |
| F14B #4 | damageObjectIndex | WRAP | bits32 → bits32 | — | ? | dispatch · calls / cross-call ✓ calls |
| F14B #5 | damageEntryIndex | WRAP | bits32 → bits32 | — | ? | dispatch · calls / cross-call ✓ calls |
| F14B #6 | entryArgument | WP | u16 + u32 → ref16 + aux32 | — | ? | unread |
| F14C #1 | entryKey | WRAP | u8 → u8 | — | 00 | dispatch · branch · calls · math |
| F14C #3 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ branch, calls, write |
| F14C #4 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ branch, calls, write |
| F14C #5 | ? | W | bit → bit | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math, write |
| F14D #1 | periscopeRequest | W | bit → bit | q && periscopeCanBeEnabled | 00 | local |
| F14F #1 | slot | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F14F #2 | flag | W | bit → bit | — | 00 | local / cross-call ✓ calls / assumed return ✓ calls |
| F14F #3 | command | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F14F #4 | extra | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F14F #5 | position | WP | 3*f32 → 3*f32 | valid slot: y=slot.y | 000000000000000000000000 | unread |
| F14F #6 | nodeParam | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F14F #7 | sequence | WRAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F150 #1 | slot | WAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F150 #2 | flag | W | bit → bit | — | 00 | local / cross-call ✓ calls / assumed return ✓ calls |
| F150 #3 | nodeParam | WAP | bits32 → bits32 | — | 00000000 | local / cross-call ✓ calls / assumed return ✓ calls |
| F153 #1 | ? | WR | ? → ? | — | 00 | no entry |
| F153 #2 | ? | WR | ? → ? | — | 0000 | no entry |
| F153 #3 | ? | WR | ? → ? | — | 0000 | no entry |
| F153 #4 | ? | WR | ? → ? | — | 0000 | no entry |
| F153 #5 | ? | WR | ? → ? | — | 00000000 | no entry |
| F153 #6 | ? | W | bit → bit | — | 00 | no entry |
| F155 #1 | slot | WA | bits32 → bits32 | — | 00000000 | local / cross-call ✓ branch, calls, math / assumed return ✓ branch, calls, math |
| F155 #2 | commandQueue | W | S → S | — | ? | unread |
| F156 #1 | groupStream | W | S → S | — | ? | unread / cross-call branch, calls, math |
| F157 #1 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call branch, calls, math / assumed return branch, calls, math |
| F157 #2 | ? | WRA | ? → ? | — | 00000000 | dispatch · calls / cross-call calls / assumed return calls |
| F157 #3 | ? | WR | ? → ? | — | ? | unread |
| F157 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call calls / assumed return calls |
| F157 #5 | ? | WRA | ? → ? | — | 00 | dispatch · calls / cross-call calls / assumed return calls |
| F158 #1 | respawnFlag | W | bit → bit | — | 00 | local |
| F158 #2 | matchValue | WAP | bits32 → bits32 | local != 0 and local == matchValue and timeGate | 00000000 | dispatch · branch · calls · math |
| F159 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | unread |
| F159 #2 | eventKey | WAP | bits32 → bits32 | blocked = size(blockSet) after deduplication | 00000000 | local |
| F159 #3 | ? | WP | ? → ? | — | 00000000 | unread |
| F15D #1 | fuseModeIndex | WAP | i8 → i8 | 0 &lt;= q &lt;= 3 | 00 | dispatch · calls / cross-call ✓ branch, calls |
| F15E #1 | eventKey | WAP | bits32 → bits32 | — | 00000000 | local |
| F15E #2 | crewKilledDelta | WAP | bits32 → bits32 | crewKilled += delta independently of event deduplication | 00000000 | local |
| F15F #1 | objectRefA | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call calls |
| F15F #2 | innerStream | W | S → S | — | ? | unread |
| F15F #3 | objectRefB | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call calls |
| F160 #1 | ? | WA | ? → ? | — | 00000000 | local / assumed return calls |
| F162 #1 | ricochetSelector | W | bit → bit | 0: nonpenetration; 1: ricochet | 00 | dispatch · calls / cross-call ✓ calls |
| F163 #1 | hintVisibility | W | bit → bit | (unitFlags & 0x110) == 0x100 · store visibility bit for press_to_rearm | 00 | dispatch · write |
| F164 #1 | flag | W | bit → bit | — | 00 | local |
| F164 #2 | command | WRAP | bits32 → bits32 | — | 00000000 | local |
| F164 #3 | position | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | unread |
| F164 #4 | nodeParam | WRAP | bits32 → bits32 | — | 00000000 | local |
| F164 #5 | sequence | WRAP | bits32 → bits32 | — | 00000000 | local |
| F165 #1 | flag | W | bit → bit | — | 00 | local |
| F165 #2 | nodeParam | WAP | bits32 → bits32 | — | 00000000 | local |
| F166 #1 | ? | W | ? → ? | — | ? | unread |
| F167 #1 | shipStrategyAction | W | bit → bit | — | 00 | local |
| F169 #1 | crewHitUpdateFlag | W | inputByte == 1 → bit | — | 00 | dispatch · write |
| F16A #1 | cameraScalar | WAP | f32 → f32 | — | 00000000 | dispatch · write |
| F16A #2 | projectionEnabled | W | bit → bit | — | 00 | dispatch · write |
| F16A #3 | worldPoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | dispatch · write |
| F16C #1 | isEnableAlternativeTankControl | W | bit → bit | — | 00 | dispatch · branch · calls |
| F16D #1 | engineControl | WAP | f32 → f32 | !isnan(value) | 00000000 | dispatch · branch · math · write |
| F16E #1 | enabled | W | bit → bit | — | 00 | dispatch · write |
| F16E #2 | sightPair | WAP | 2*f32 → 2*f32 | — | 0000000000000000 | dispatch · branch · math · write |
| F170 #1 | groupIndex | WAP | i8 → i8 | — | 00 | dispatch · branch · math · write |
| F172 #1 | objectRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | dispatch · calls / cross-call ✓ branch, calls, write |
| F173 #1 | dcExplosionDepth | WAP | f32 → f32 | !isnan(q) && q != previous | 00000000 | dispatch · branch · calls · math / cross-call calls, math |
| F174 #1 | triggerCategory | WAP | u32 → u32 | — | 00000000 | dispatch · calls / cross-call ✓ branch, calls, math |
| F175 #1 | trackingId | WAP | bits32 → bits32 | — | 00000000 | dispatch |
| F175 #2 | triggerGroup | WAP | i16 → i16 | index >= 0 && inRange && mapped && seeker | 0000 | dispatch · branch · math |
| F175 #3 | time | WAP | f32 → f32 | — | 00000000 | dispatch |
| F176 #1 | hintSelector | WAP | bits32 → bits32 | — | 00000000 | dispatch · branch · calls |
| F177 #1 | fpvShellCameraControlEnabled | W | bit → bit | capable && q | 00 | local / assumed return branch, calls, math |
| F17A #1 | weaponIndex | WAP | u8 → u8 | — | 00 | dispatch |
| F17A #2 | cacheKey | WAP | u8 → u8 | — | 00 | local |
| F17A #3 | result | WP | u8 → u8 | — | 00 | unread |
| F17B #1 | weaponIndex | WAP | u8 → u8 | — | 00 | dispatch |
| F17B #2 | addend | WAP | f32 → f32 | — | 00000000 | local |
| F17D #1 | key | WRA | u8 → u8 | — | 00 | dispatch · calls / cross-call ✓ branch, calls, math |
| F17D #2 | apply | W | bit → bit | — | 00 | dispatch · branch · calls |
| F17D #3 | matchAndSlot | WRA | u8 → match=q>>4, slot=q&15 | apply | 00 | local |
| F17D #4 | timeCode | WRA | u16 → f32(u16(q)) | apply | 0000 | local |
