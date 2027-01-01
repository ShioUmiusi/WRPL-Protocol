---
title: MPI field audit
---

[Catalog](../catalog/) · [Field JSON](/WRPL-Protocol/mpi-field-audit.json) · [Members and formulas](../members/)

Each row represents a construction path. Counts cover listed fields, known roles, encoding, decoding, reference checks (including ruled-out references) and verified behavior on omission. Zero means no such field annotations yet.

Table fields follow the mask. In JSON, wire controls consumption of bits and consumerGate controls use. widthSeen only compares observed widths by field number. Null means unchecked and none rules out a reference. Roles are functional labels. Raw types describe wire representation only. Initializers and explicit zeroes do not establish omission behavior.

Partial rows cover selected inner structures. Unsegmented rows do not imply empty payloads. See the members page for F038 range L and direction formulas.

| ID and purpose | Scope | Fields | Roles | Encode | Decode | Refs | Omission |
|---|---|---:|---:|---:|---:|---:|---:|
| B001 Infantry synchronization ring read cursor | table | 1 | 1 | 1 | 1 | 1 | 0 |
| B00C ? | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B00D Player results processing | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B00E ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B013 Airburst projectile reconstruction | table | 4 | 0 | 1 | 1 | 1 | 0 |
| B01D ? | table | 21 | 0 | 3 | 3 | 3 | 0 |
| B01E Aircraft change result from host | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B02C Mission time scale and trigger clock | table | 2 | 0 | 1 | 1 | 1 | 0 |
| B03D Score and reward notification | table | 9 | 0 | 0 | 0 | 0 | 0 |
| B040 Air hit statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 Air position statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 Per-player model sync retry reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 Spectate request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B063 Vehicle control history confirmation or reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B065 Flight model control input | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 Flight model authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 Reflection variable selection | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B068 Mission event dispatch | table | 3 | 3 | 3 | 3 | 0 | 0 |
| B069 Unit delta compression packet confirmation and reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E Cumulative damage-part hit count | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B072 Relayed preset voice message | table | 8 | 0 | 1 | 1 | 1 | 0 |
| B07B F07A progress acknowledgement | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B07D F07C progress acknowledgement | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B083 Flight-model desynchronization statistics | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B085 Bailout timer expiry notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 Preset voice message request | table | 7 | 0 | 1 | 1 | 1 | 0 |
| B08B Vehicle control history packet | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C Vehicle authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D Sequenced batch with weapon states | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 Named integer property update | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B091 Unit version slot registration | table | 3 | 3 | 3 | 3 | 3 | 0 |
| B092 Unit version slot removal | table | 2 | 2 | 2 | 2 | 2 | 0 |
| B095 Ground vehicle desynchronization statistics | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B097 Ground vehicle exit request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 Respawn information and slot refresh | table | 8 | 0 | 2 | 2 | 2 | 0 |
| B0A2 Request respawn base resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 Partial unit physics snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 Client module inventory report | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 Host player ES update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA Client module inventory baseline | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 Winch eligibility and scope | table | 2 | 0 | 2 | 2 | 2 | 0 |
| B0C6 Rope connection creation | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0CE Walker physics controls | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0D0 Response trigger byte | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B0D1 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0D3 Team position marker response | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B0D4 Team position marker request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0DC Rocket controls by projectile index | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0E5 Authority state buffer version acknowledgment | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B0F5 Scouting request and view direction check | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B106 Mode-gated nested byte stream | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B107 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B10B Session kick reason and message | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B11D ? | table | 2 | 1 | 1 | 1 | 1 | 0 |
| B12E Terrain height comparison request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B13F Tracked mine detonation request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B145 Human control state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B16B Spatial reference point for direction calculation | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D002 Infantry member position | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D005 Infantry target assignment | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D006 Infantry member phase transition | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D007 Infantry member slot cleanup | table | 2 | 0 | 1 | 1 | 1 | 0 |
| D008 Infantry member state transition | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D009 Infantry object phase and cleanup gate | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D00A Infantry member reference position | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00B Infantry member motion multiplier | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00F Unit attachable configuration | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D01F Shell airburst effect | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D020 Linked turret two-component control update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D039 Deferred construction data for replicated objects | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E One 32-bit and three 96-bit fields | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D03F Cutscene timer state | table | 1 | 1 | 1 | 1 | 1 | 0 |
| D041 Weapon slot aim reference and angle cache control | table | 3 | 3 | 3 | 3 | 2 | 0 |
| D043 Replay camera parameters | table | 7 | 1 | 2 | 2 | 2 | 0 |
| D044 Camera control list slot synchronization | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D045 Set local player number | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D046 Unit weapon reload event | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D047 Per-slot aircraft engine state; RPM interpretation is a candidate, exact units undetermined | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 Aircraft collision-point effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A Cockpit instrument input snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 Asynchronous unit change notification | table | 2 | 0 | 1 | 1 | 1 | 0 |
| D089 Decal list processing mode | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D08E Oriented self-destruction effect | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D0AD Unit delayed-state synchronization | table | 1 | 1 | 1 | 1 | 1 | 0 |
| D0FE Hit replay record | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D11B Kill streak rule flag | table | 1 | 1 | 1 | 1 | 1 | 0 |
| D136 Replay reflectable object updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D137 Replay per-unit typed snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D146 Replay VR hand poses | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D171 Current selected target reference | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D178 Flight-model fuel stream | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F010 Leave mission request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F015 Conditional explosion and damage effects | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F016 Damage smoke effect | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F017 Damage fire effect | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F018 Simplified ground vehicle kill notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F01A Single-shot trigger group and member selection | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F01B Ground weapon start fire | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F01C Cease-fire event. Events can repeat, so counting them cannot establish shot counts. | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F026 Turret axis 0 override | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F027 Turret axis 1 override | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F028 Mission trigger action | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F02D Reflection data batch including player slot records | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F Unit respawn request | table | 3 | 3 | 3 | 3 | 1 | 0 |
| F030 Unit respawn | table | 11 | 3 | 5 | 5 | 3 | 0 |
| F031 Damage part state update | table | 4 | 2 | 4 | 4 | 2 | 0 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 Repair-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 Local target search timer for a detected unit | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F038 Owner player view direction and auxiliary state | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B Scripted HUD hint | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04B Unit death event. Death alone does not establish entity destruction. | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D Aircraft explosion event and fuel scaling | table | 5 | 2 | 5 | 5 | 4 | 0 |
| F04E Unit death position | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04F Damage fragment version check | table | 3 | 2 | 3 | 3 | 1 | 0 |
| F050 Unit bailout handling | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 Weapon slot azimuth and elevation | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F053 Unit resupply notification request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 Unit resupply notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 Mission outcomes by team | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F056 Critical hit report | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F058 Kill report | table | 16 | 0 | 1 | 1 | 1 | 0 |
| F05B Context object reference used in camera changes | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F05D End-of-match notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E Server quit notice | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 Gear-related state and three selectors | table | 6 | 4 | 6 | 6 | 5 | 0 |
| F06A Mission dialogue and team filter | table | 4 | 4 | 4 | 4 | 1 | 0 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F Receipt marker and latest flag | table | 1 | 0 | 1 | 1 | 1 | 0 |
| F070 Weapon slot azimuth and elevation | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F071 In-air rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 Batch position synchronization for ground units | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 Ground unit movement synchronization variant | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 Aircraft service fade trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 Logistics action summary trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 Logistics action mask | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F078 Streak unlock reward notification | table | 5 | 5 | 5 | 5 | 0 | 0 |
| F07A Team mission indicators | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F07C Shared mission timers | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F07E Aircraft radio speech request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F07F Target selection and view update | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F082 Unit damage effect parameters | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F08F Indexed unit transform registration | table | 4 | 3 | 4 | 3 | 3 | 0 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F092 Base destroyed | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 Unit version resynchronization | table | 8 | 2 | 4 | 4 | 3 | 0 |
| F093 Unit version resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 Base restored | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 Base reset | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F096 Mission waypoint marker removal | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 Capture-state reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 Unit-linked effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A Damage model part state delta | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B Part delta baseline acknowledgement | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C Weapon inventory count adjustment | table | 4 | 4 | 4 | 4 | 0 | 0 |
| F09D Local player modification update | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F09E Airfield rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F Gun belt reload completed | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0A0 Single-shot request for a ground weapon group | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A1 Weapon reload schedule update | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F0A5 Artillery target coordinates | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0A6 Artillery strike at a designated location | table | 4 | 4 | 4 | 4 | 2 | 0 |
| F0A7 Single-entry attack target reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0AA Single-record reflection update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB Damaged visual model node updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC Ground damage and destruction-model creation | table | 14 | 0 | 2 | 2 | 2 | 0 |
| F0B1 Unit single-shot event. Timing alone cannot identify the barrel during a salvo. | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0B2 Debug line drawing | table | 7 | 7 | 7 | 7 | 2 | 0 |
| F0B3 Debug sphere drawing | table | 8 | 3 | 8 | 8 | 2 | 0 |
| F0B6 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 Area effect reconstruction batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB Damage model event request (unused in this dispatch) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC Damage model event data | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F0BD Absolute weapon ammunition count update | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F0BF Race record increment | table | 3 | 3 | 3 | 3 | 1 | 0 |
| F0C0 Personal mission result | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F0C1 Local player ammunition initialization | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C2 Hit record with spatial references for both parties | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C3 Match initialization parameters | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C4 Request a kill streak reward | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C7 Clear a pending rope connection reference | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C8 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C9 Order request response | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0CA Prepare to assist repair | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F0CB Damage model snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC Unit view directions and reference state | table | 7 | 6 | 7 | 7 | 6 | 0 |
| F0CF Recovery state and per-slot geometry update | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F0D2 Order winner result | table | 5 | 5 | 5 | 5 | 1 | 0 |
| F0D5 Gunner and ship CIWS modes | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F0D6 Ground weapon start fire with a travel limit | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F0D7 Hit position indicator and two-object branch | table | 9 | 0 | 0 | 0 | 0 | 0 |
| F0D8 Map cell scalar enqueue | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0DB Batch of weapon positions | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD Ground vehicle trigger selection request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0DF Weather and skylight parameter synchronization | table | 4 | 0 | 1 | 1 | 1 | 0 |
| F0E0 Select crew healing part and update healing time | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 Driver and gunner replacement timer request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0E2 Ground vehicle repair request | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F0E3 Unit version gated state update | partial | 4 | 4 | 4 | 4 | 0 | 0 |
| F0E6 Tank local impulse and application point | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E7 Ground model kill effect and spatial clipping | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0E8 Ground-model transform update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E9 Unit hit effect notification | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0EC Show or hide a mission prompt | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0ED Local item pickup notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF Race range record sequence | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F0 Time fuse distance setting | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0F6 Scouting preset and outcome | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F0F7 Object physics state (long layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 Object physics state (short layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 Refueling-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA Conditional rewrite of the refueling summary flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB Ship single-shot request with turret grouping | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FD Alternate rate of fire | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FF Ship steam effect state | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F100 Separate engine controls | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F101 Prepare to request repair help | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F102 Shot statistics text and associated position | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F103 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F104 Hit damage text report | table | 4 | 4 | 4 | 4 | 1 | 0 |
| F108 IR projector switch | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F10A Night vision mode change | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F10C Visual torpedo reconstruction | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F Mission-scoped target designation request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F111 Mission result notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 Activate speed booster | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 Request turret aim direction by player slot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 Turret aim direction update | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F115 Race countdown reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 Mission success or failure | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F117 Hit feedback and event sequence | table | 3 | 2 | 3 | 3 | 3 | 0 |
| F118 Part depletion notification | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F119 Raise or lower optics | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F11A Grouped replay projectile state | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E Support unit activation and initial transform | table | 7 | 0 | 3 | 3 | 3 | 0 |
| F11F Stealth state request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F120 Friendly fire warning hint | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 Active protection entry and world position | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F122 Terrain deformation cell update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 Terrain modification patch runs | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 Requested dozer blade state | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F125 Ground weapon lock request | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F126 Ground weapon lock request | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F127 Prepare to assist extinguishing | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F128 Request extinguishing help | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F129 Support unit activation state and catapult | table | 5 | 0 | 2 | 2 | 2 | 0 |
| F12A Sight distance setting | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F12F Terrain comparison position and two elevation grids | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 Countermeasure trigger and smoke feedback | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 Current action bar selection | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F132 Shot failed while active protection was working | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 Unit-related explosion notification | table | 4 | 0 | 2 | 2 | 2 | 0 |
| F134 Support aircraft change request slot | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F139 Ship primary and secondary trigger coupling | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F13A Ground-model damage notification index and ratio | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F13B Replay damage model part snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C Hit feedback and event sequence | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F13D Ground vehicle wreck separation seed | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F13E Aircraft hit trail effect | table | 4 | 0 | 1 | 1 | 1 | 0 |
| F140 Unit control association release and target selection | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F141 UAV target designation point request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F142 Timed HUD and tactical map marker | table | 3 | 0 | 1 | 1 | 1 | 0 |
| F143 Benchmark mode setting | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F144 Unit hit direction and effect mask | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F148 Mission music event selection | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F14B Damage model entry state and effect selection | table | 6 | 0 | 3 | 3 | 3 | 0 |
| F14C Ship part damage effect control | table | 4 | 0 | 3 | 3 | 3 | 0 |
| F14D Periscope enable request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F14F Strategy order node insertion with slot | table | 7 | 0 | 1 | 1 | 1 | 0 |
| F150 Strategy order node cleanup with slot | table | 3 | 0 | 1 | 1 | 1 | 0 |
| F151 Firework use event | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 Firework sequence follow-up | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 Client message with unresolved purpose | table | 6 | 0 | 1 | 1 | 1 | 0 |
| F154 Shared submarine acoustic decoy and ship IRCM trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 Strategy order queue snapshot for a slot | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F156 Unit damage visual state and offender reference | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F157 Severe damage report | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F158 Mission support unit respawn | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F159 Ship hit and armor-block event | table | 3 | 1 | 1 | 1 | 0 | 0 |
| F15B Ship electronic warfare state update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D Fuse mode index | table | 1 | 1 | 1 | 1 | 0 | 0 |
| F15E Ship critical event and crew loss delta | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F15F Projectile hit and explosion replay snapshot | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F160 Ship electronic warfare · mark a projectile for suppression | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F161 Set rearm group flags | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 Ship hit feedback · ricochet or non-penetration | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F163 Press-to-rearm hint visibility | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F164 Strategy order node insertion without slot prefix | table | 5 | 0 | 1 | 1 | 1 | 0 |
| F165 Strategy order node cleanup without slot prefix | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F166 Ship navigation target list | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F167 Strategy mode ship action state | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F168 Deactivate smoke screen | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 Ground model crew-hit and update gate | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16A Camera sightline world point and HUD projection | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F16C Alternative tank control mode | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16D Ship counter-thrust control and reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16E Torpedo sight flag and two-component state | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F16F Rearm control flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 Reload group schedule reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F172 Target reference relay | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F173 Depth charge explosion depth setting | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F174 Seeker deactivation by trigger category | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F175 Seeker tracking transitions | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F176 Ship torpedo hit notification | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F177 FPV shell camera control | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F179 Radio detection HUD notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A Weapon object cache update | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F17B Weapon misfire and reload notification path | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F17C Projectile creation batches and bullet property keys | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D Apply or remove a weapon slot selection record | table | 4 | 4 | 4 | 4 | 1 | 0 |

## Field evidence including partial results for candidates

These are role labels. Candidate IDs have only local operations established.

B091 and B092 share a lookup key. The bitset path uses envelope slot s, word s >> 5 and bit 1 << (s & 31). B091 requires local tag == #2 and != #3. Given capacity or successful growth, it sets the bit, increments only on insertion and replaces a negative timer with 2. Another mode increments unconditionally and sets 4. B092 requires matching #2 and a valid set bit. It clears and decrements, resetting storage and setting −1 if the count becomes nonpositive. The local tag is the authority unit version. Timer units remain open.

- B001 (associated) · `1=ringReadCursor`
- B013 (associated) · `4=?`
- B01D (candidate) · `12=?, 15=?, 16=?`
- B02C (associated) · `2=?`
- B068 (associated) · `1=missionEvent, 2=eventArgA, 3=eventArgB`
- B072 (associated) · `2=?`
- B088 (associated) · `1=?`
- B091 (associated) · `1=unitKey, 2=requiredVersion, 3=excludedVersion`
- B092 (associated) · `1=unitKey, 2=requiredVersion`
- B098 (associated) · `5=?, 7=?`
- B0C5 (associated) · `1=?, 2=?`
- B11D (candidate) · `1=objectKey`
- D007 (associated) · `2=?`
- D03F (associated) · `1=cutsceneTimerState`
- D041 (associated) · `1=slot, 2=usePoint, 3=referencePoint`
- D043 (associated) · `6=?, 7=objectReference`
- D079 (associated) · `2=?`
- D0AD (associated) · `1=delayed`
- D11B (associated) · `1=useKillStreaks`
- F026 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F027 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F02F (associated) · `1=base, 2=onPlayer, 3=pos`
- F030 (associated) · `2=position, 6=?, 7=?, 8=spawnBase, 9=spawnArea`
- F031 (associated) · `1=partKey, 2=hashInput, 3=?, 4=?`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F04D (associated) · `1=mode, 2=fuelIndex, 3=?, 4=?, 5=?`
- F04F (associated) · `1=fragmentIndex, 2=unitVersion, 3=?`
- F052 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F055 (associated) · `1=?, 2=?`
- F058 (associated) · `8=?`
- F061 (associated) · `1=unitVersion, 2=pairSelectorA, 3=pairSelectorB, 4=pairSelectorC, 5=?, 6=?`
- F06A (associated) · `1=message, 2=speaker, 3=teamIdx, 4=showInGame`
- F06F (unknown) · `1=?`
- F070 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F078 (associated) · `1=playerId, 2=unlockKey, 3=stage, 4=wp, 5=exp`
- F07A (associated) · `1=updateSequence, 2=team, 3=innerStream`
- F07F (associated) · `1=targetRef, 2=direction, 3=scale`
- F082 (associated) · `1=countEffects, 2=delay, 3=offset, 4=radiusOffset`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F093 (associated) · `1=objectKey, 6=unitVersion, 7=?, 8=?`
- F09C (associated) · `1=economyKey, 2=lookupA, 3=lookupB, 4=quantityDelta`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0A1 (associated) · `1=triggerGroup, 2=reloadTime`
- F0A5 (associated) · `1=artilleryPoint`
- F0A6 (associated) · `1=targetCenter, 2=seed, 3=startTime, 4=lookupKey`
- F0AC (associated) · `1=?, 14=?`
- F0B2 (associated) · `1=p0, 2=p1, 3=color0, 4=color1, 5=color2, 6=color3, 7=displayParam`
- F0B3 (associated) · `1=center, 2=radius, 3=?, 4=?, 5=?, 6=?, 7=?, 8=displayParam`
- F0BC (associated) · `1=objectRef, 2=eventStream`
- F0BD (associated) · `1=weaponSlot, 2=ammoIndex, 3=ammoCount`
- F0BF (associated) · `1=recordIndex, 2=rangeId, 3=delta`
- F0C0 (associated) · `1=missionResultPath, 2=resultBit`
- F0CA (associated) · `1=repairAssistee, 2=requestedState`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0CF (associated) · `1=slot, 2=point, 3=transform, 4=updateHistory`
- F0D2 (associated) · `1=player, 2=orderId, 3=score, 4=wp, 5=exp`
- F0D5 (associated) · `1=mode, 2=branch`
- F0D6 (associated) · `1=trigger, 2=groupPair, 3=distanceLimit`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0DF (associated) · `4=?`
- F0E1 (associated) · `1=crewTimerRequest`
- F0E2 (associated) · `1=?, 2=?`
- F0E3 (associated) · `1=unitVersion, 2=stateScalar, 3=matchKey, 4=stateStream`
- F0F0 (associated) · `1=distanceMeters`
- F0F6 (associated) · `1=?, 2=?`
- F0FB (associated) · `1=singleShotByTurret`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F101 (associated) · `1=repairAssistant, 2=requestedState`
- F104 (associated) · `1=unitRef, 2=partNameIndex, 3=level, 4=source`
- F108 (associated) · `1=irProjectorEnabled`
- F10A (associated) · `1=requestedMode, 2=previousMode`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F118 (associated) · `1=unitRef, 2=partNameIndex`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11E (associated) · `1=?, 5=?, 6=?`
- F11F (associated) · `1=stealthEnabled`
- F124 (associated) · `1=shovelRequest`
- F125 (associated) · `1=?`
- F126 (associated) · `1=?`
- F127 (associated) · `1=extinguishAssistee, 2=requestedState`
- F128 (associated) · `1=extinguishAssistant, 2=requestedState`
- F129 (associated) · `1=?, 4=?`
- F12A (associated) · `1=sightDistance`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F133 (associated) · `2=?, 3=?`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F13E (associated) · `1=?`
- F140 (associated) · `1=?`
- F142 (associated) · `3=?`
- F143 (associated) · `1=forceBenchmark`
- F14B (associated) · `1=?, 2=?, 3=?`
- F14C (associated) · `3=?, 4=?, 5=?`
- F14D (associated) · `1=periscopeRequest`
- F14F (associated) · `2=?`
- F150 (associated) · `2=?`
- F153 (unknown) · `6=?`
- F158 (associated) · `1=?`
- F159 (associated) · `2=eventKey`
- F15D (associated) · `1=fuseModeIndex`
- F15E (associated) · `1=eventKey, 2=crewKilledDelta`
- F15F (associated) · `1=objectRefA, 2=innerStream, 3=objectRefB`
- F162 (associated) · `1=ricochetSelector`
- F163 (associated) · `1=hintVisibility`
- F164 (associated) · `1=?`
- F165 (associated) · `1=?`
- F167 (associated) · `1=shipStrategyAction`
- F169 (associated) · `1=crewHitUpdateFlag`
- F16A (associated) · `1=cameraScalar, 2=projectionEnabled, 3=worldPoint`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F16E (associated) · `1=enabled, 2=sightPair`
- F173 (associated) · `1=dcExplosionDepth`
- F175 (associated) · `1=trackingId, 2=triggerGroup, 3=time`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
- F17A (associated) · `1=weaponIndex, 2=cacheKey, 3=result`
- F17B (associated) · `1=weaponIndex, 2=addend`
- F17D (associated) · `1=key, 2=apply, 3=matchAndSlot, 4=timeCode`

## Field evidence and calculations

JSON keys combine ID, writer, reader and field number. W denotes a write group, R a direct reader case, A a handler trace and P a candidate store on a submit path. W/R/A use 2.63.0.50. P uses 2.63.0.54 and requires matching primitive signatures. P alone cannot establish the reaching value. Raw bit transfers do not establish units or quantization.

| Field | Role | Evidence | Encode → decode | Gate or effect |
|---|---|---|---|---|
| B001 #1 | ringReadCursor | WAP | u8 → u8 | — |
| B00C #1 | ? | WA | ? → ? | — |
| B00C #2 | ? | WA | ? → ? | — |
| B00C #3 | ? | W | ? → ? | — |
| B013 #1 | ? | WP | ? → ? | — |
| B013 #2 | ? | WR | ? → ? | — |
| B013 #3 | ? | WRAP | ? → ? | — |
| B013 #4 | ? | W | bit → bit | — |
| B01D #1 | ? | WR | ? → ? | — |
| B01D #2 | ? | WR | ? → ? | — |
| B01D #3 | ? | WR | ? → ? | — |
| B01D #4 | ? | WR | ? → ? | — |
| B01D #5 | ? | WR | ? → ? | — |
| B01D #6 | ? | WR | ? → ? | — |
| B01D #7 | ? | WR | ? → ? | — |
| B01D #8 | ? | WR | ? → ? | — |
| B01D #9 | ? | WR | ? → ? | — |
| B01D #10 | ? | WR | ? → ? | — |
| B01D #11 | ? | WR | ? → ? | — |
| B01D #12 | ? | W | bit → bit | — |
| B01D #13 | ? | WR | ? → ? | — |
| B01D #14 | ? | WR | ? → ? | — |
| B01D #15 | ? | W | bit → bit | — |
| B01D #16 | ? | W | bit → bit | — |
| B01D #17 | ? | WR | ? → ? | — |
| B01D #18 | ? | WR | ? → ? | — |
| B01D #19 | ? | WR | ? → ? | — |
| B01D #20 | ? | W | ? → ? | — |
| B01D #21 | ? | WR | ? → ? | — |
| B01E #1 | ? | WRA | ? → ? | — |
| B01E #2 | ? | WRA | ? → ? | — |
| B01E #3 | ? | WRA | ? → ? | — |
| B01E #4 | ? | WRA | ? → ? | — |
| B02C #1 | ? | WAP | ? → ? | — |
| B02C #2 | ? | W | bit → bit | — |
| B03D #1 | ? | WRA | ? → ? | — |
| B03D #2 | ? | WRA | ? → ? | — |
| B03D #3 | ? | WRA | ? → ? | — |
| B03D #4 | ? | WRA | ? → ? | — |
| B03D #5 | ? | WRA | ? → ? | — |
| B03D #6 | ? | WR | ? → ? | — |
| B03D #7 | ? | WRA | ? → ? | — |
| B03D #8 | ? | WR | ? → ? | — |
| B03D #9 | ? | WR | ? → ? | — |
| B062 #1 | ? | WAP | ? → ? | — |
| B063 #1 | ? | W | ? → ? | — |
| B067 #1 | ? | WAP | ? → ? | — |
| B067 #2 | ? | WAP | ? → ? | — |
| B068 #1 | missionEvent | WP | u32 → u32 | unsigned event &lt;= 13 |
| B068 #2 | eventArgA | WP | bits32 → bits32 | — |
| B068 #3 | eventArgB | WP | bits32 → bits32 | — |
| B06E #1 | ? | WAP | ? → ? | — |
| B06E #2 | ? | WAP | ? → ? | — |
| B072 #1 | ? | WRP | ? → ? | — |
| B072 #2 | ? | W | bit → bit | — |
| B072 #3 | ? | WRP | ? → ? | — |
| B072 #4 | ? | WRP | ? → ? | — |
| B072 #5 | ? | WRP | ? → ? | — |
| B072 #6 | ? | WR | ? → ? | — |
| B072 #7 | ? | WRP | ? → ? | — |
| B072 #8 | ? | WRP | ? → ? | — |
| B07B #1 | ? | WP | ? → ? | — |
| B07B #2 | ? | WP | ? → ? | — |
| B07B #3 | ? | WP | ? → ? | — |
| B07D #1 | ? | WP | ? → ? | — |
| B07D #2 | ? | WP | ? → ? | — |
| B083 #1 | ? | WRAP | ? → ? | — |
| B083 #2 | ? | WRAP | ? → ? | — |
| B083 #3 | ? | WRAP | ? → ? | — |
| B083 #4 | ? | WRAP | ? → ? | — |
| B083 #5 | ? | WRAP | ? → ? | — |
| B083 #6 | ? | WRAP | ? → ? | — |
| B083 #7 | ? | WRP | ? → ? | — |
| B088 #1 | ? | W | bit → bit | — |
| B088 #2 | ? | WRP | ? → ? | — |
| B088 #3 | ? | WRP | ? → ? | — |
| B088 #4 | ? | WRP | ? → ? | — |
| B088 #5 | ? | WR | ? → ? | — |
| B088 #6 | ? | WRP | ? → ? | — |
| B088 #7 | ? | WRP | ? → ? | — |
| B090 #1 | ? | WA | ? → ? | — |
| B090 #2 | ? | WA | ? → ? | — |
| B091 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds |
| B091 #2 | requiredVersion | WP | u8 → u8 | if mode & 4: tag == #2 |
| B091 #3 | excludedVersion | WP | u8 → u8 | if mode & 4: tag != #3 |
| B092 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds |
| B092 #2 | requiredVersion | WP | u8 → u8 | tag == #2 |
| B095 #1 | ? | WRAP | ? → ? | — |
| B095 #2 | ? | WRAP | ? → ? | — |
| B095 #3 | ? | WRAP | ? → ? | — |
| B095 #4 | ? | WRAP | ? → ? | — |
| B095 #5 | ? | WRAP | ? → ? | — |
| B095 #6 | ? | WRAP | ? → ? | — |
| B095 #7 | ? | WRP | ? → ? | — |
| B098 #1 | ? | WR | ? → ? | — |
| B098 #2 | ? | WR | ? → ? | — |
| B098 #3 | ? | WR | ? → ? | — |
| B098 #4 | ? | WR | ? → ? | — |
| B098 #5 | ? | W | bit → bit | — |
| B098 #6 | ? | WR | ? → ? | — |
| B098 #7 | ? | W | bit → bit | — |
| B098 #8 | ? | WR | ? → ? | — |
| B0C5 #1 | ? | W | bit → bit | — |
| B0C5 #2 | ? | W | bit → bit | — |
| B0C6 #1 | ? | W | ? → ? | — |
| B0C6 #2 | ? | WP | ? → ? | — |
| B0D0 #1 | ? | W | ? → ? | — |
| B0D1 #1 | ? | W | ? → ? | — |
| B0D1 #2 | ? | W | ? → ? | — |
| B0D3 #1 | ? | WRP | ? → ? | — |
| B0D3 #2 | ? | WRAP | ? → ? | — |
| B0D3 #3 | ? | WP | ? → ? | — |
| B0D3 #4 | ? | WRAP | ? → ? | — |
| B0D4 #1 | ? | WAP | ? → ? | — |
| B0D4 #2 | ? | WAP | ? → ? | — |
| B0E5 #1 | ? | WAP | ? → ? | — |
| B0F5 #1 | ? | W | ? → ? | — |
| B0F5 #2 | ? | W | ? → ? | — |
| B0F5 #3 | ? | WP | ? → ? | — |
| B106 #1 | ? | WA | ? → ? | — |
| B106 #2 | ? | WA | ? → ? | — |
| B107 #1 | ? | W | ? → ? | — |
| B107 #2 | ? | W | ? → ? | — |
| B10B #1 | ? | WA | ? → ? | — |
| B10B #2 | ? | WA | ? → ? | — |
| B11D #1 | objectKey | WA | u16 → u16 | checked path: (localWord & 2047) == #1 |
| B11D #2 | ? | W | ? → ? | — |
| B16B #1 | ? | WAP | ? → ? | — |
| B16B #2 | ? | WAP | ? → ? | — |
| D002 #1 | ? | WAP | ? → ? | — |
| D002 #2 | ? | WAP | ? → ? | — |
| D005 #1 | ? | WAP | ? → ? | — |
| D005 #2 | ? | W | ? → ? | — |
| D005 #3 | ? | WAP | ? → ? | — |
| D006 #1 | ? | WAP | ? → ? | — |
| D007 #1 | ? | WAP | ? → ? | — |
| D007 #2 | ? | W | bit → bit | — |
| D008 #1 | ? | WAP | ? → ? | — |
| D008 #2 | ? | WAP | ? → ? | — |
| D009 #1 | ? | WAP | ? → ? | — |
| D00A #1 | ? | WAP | ? → ? | — |
| D00A #2 | ? | WAP | ? → ? | — |
| D00B #1 | ? | WAP | ? → ? | — |
| D00B #2 | ? | WAP | ? → ? | — |
| D00F #1 | ? | W | ? → ? | — |
| D01F #1 | ? | WAP | ? → ? | — |
| D01F #2 | ? | WAP | ? → ? | — |
| D01F #3 | ? | WAP | ? → ? | — |
| D020 #1 | ? | WRAP | ? → ? | — |
| D020 #2 | ? | WRAP | ? → ? | — |
| D020 #3 | ? | WRAP | ? → ? | — |
| D020 #4 | ? | WRP | ? → ? | — |
| D03E #1 | ? | WR | ? → ? | — |
| D03E #2 | ? | W | ? → ? | — |
| D03E #3 | ? | W | ? → ? | — |
| D03E #4 | ? | W | ? → ? | — |
| D03F #1 | cutsceneTimerState | W | bit → bit | — |
| D041 #1 | slot | WAP | i16 → i16 | — |
| D041 #2 | usePoint | W | bit → bit | — |
| D041 #3 | referencePoint | WAP | 3*f32 → 3*f32 | — |
| D043 #1 | ? | WR | ? → ? | — |
| D043 #2 | ? | W | ? → ? | — |
| D043 #3 | ? | WR | ? → ? | — |
| D043 #4 | ? | W | ? → ? | — |
| D043 #5 | ? | W | ? → ? | — |
| D043 #6 | ? | W | bit → bit | — |
| D043 #7 | objectReference | WR | E → E | — |
| D044 #1 | ? | WP | ? → ? | — |
| D045 #1 | ? | WP | ? → ? | — |
| D045 #2 | ? | WP | ? → ? | — |
| D046 #1 | ? | WAP | ? → ? | — |
| D046 #2 | ? | WAP | ? → ? | — |
| D079 #1 | ? | WP | ? → ? | — |
| D079 #2 | ? | W | bit → bit | — |
| D089 #1 | ? | W | ? → ? | — |
| D089 #2 | ? | WA | ? → ? | — |
| D08E #1 | ? | WRAP | ? → ? | — |
| D08E #2 | ? | WAP | ? → ? | — |
| D08E #3 | ? | WRP | ? → ? | — |
| D08E #4 | ? | WP | ? → ? | — |
| D0AD #1 | delayed | W | bit → bit | — |
| D0FE #1 | ? | W | ? → ? | — |
| D11B #1 | useKillStreaks | W | bit → bit | — |
| D171 #1 | ? | W | ? → ? | — |
| F015 #1 | ? | WAP | ? → ? | — |
| F015 #2 | ? | WAP | ? → ? | — |
| F016 #1 | ? | WP | ? → ? | — |
| F017 #1 | ? | WP | ? → ? | — |
| F01A #1 | ? | WAP | ? → ? | — |
| F01A #2 | ? | WAP | ? → ? | — |
| F01B #1 | ? | WAP | ? → ? | — |
| F01B #2 | ? | WAP | ? → ? | — |
| F01C #1 | ? | WAP | ? → ? | — |
| F026 #1 | axisIndex | WAP | u32 → u32 | — |
| F026 #2 | axisSnapshot | WAP | f32 → f32 | — |
| F026 #3 | enabled | W | bit → bit | — |
| F027 #1 | axisIndex | WAP | u32 → u32 | — |
| F027 #2 | axisSnapshot | WAP | f32 → f32 | — |
| F027 #3 | enabled | W | bit → bit | — |
| F028 #1 | ? | WA | ? → ? | — |
| F028 #2 | ? | W | ? → ? | — |
| F028 #3 | ? | W | ? → ? | — |
| F02F #1 | base | WAP | i8 → i8 | — |
| F02F #2 | onPlayer | WAP | i32 → i32 | — |
| F02F #3 | pos | WAP | 3*f32 → 3*f32 | — |
| F030 #1 | ? | WRAP | ? → ? | — |
| F030 #2 | position | WAP | 3*f32 → 3*f32 | — |
| F030 #3 | ? | WRP | ? → ? | — |
| F030 #4 | ? | WAP | ? → ? | — |
| F030 #5 | ? | WRAP | ? → ? | — |
| F030 #6 | ? | W | bit → bit | — |
| F030 #7 | ? | W | bit → bit | — |
| F030 #8 | spawnBase | WRAP | bits32 → bits32 | — |
| F030 #9 | spawnArea | WRAP | bits32 → bits32 | — |
| F030 #10 | ? | WRAP | ? → ? | — |
| F030 #11 | ? | WRAP | ? → ? | — |
| F031 #1 | partKey | WRAP | u32 → u32 | — |
| F031 #2 | hashInput | WRAP | u32 → u32 | — |
| F031 #3 | ? | W | bit → bit | — |
| F031 #4 | ? | W | bit → bit | — |
| F037 #1 | ? | W | ? → ? | — |
| F037 #2 | ? | W | ? → ? | — |
| F03B #1 | ? | WA | ? → ? | — |
| F04D #1 | mode | W | bit → bit | — |
| F04D #2 | fuelIndex | WRAP | i32 → i32 | — |
| F04D #3 | ? | WP | 3*f32 → 3*f32 | — |
| F04D #4 | ? | WP | 3*f32 → 3*f32 | — |
| F04D #5 | ? | WP | 3*f32 → 3*f32 | — |
| F04E #1 | ? | WP | ? → ? | — |
| F04F #1 | fragmentIndex | WAP | index & 255 or constant 1 → u8 | unit version matches |
| F04F #2 | unitVersion | WAP | u8 → u8 | — |
| F04F #3 | ? | WP | f32(globalDouble) → f32 | — |
| F052 #1 | unitVersion | WRAP | u8 → u8 | — |
| F052 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count |
| F052 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F052 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F055 #1 | ? | W | bit → bit | — |
| F055 #2 | ? | W | bit → bit | — |
| F056 #1 | ? | WR | ? → ? | — |
| F056 #2 | ? | WRA | ? → ? | — |
| F056 #3 | ? | WR | ? → ? | — |
| F056 #4 | ? | WR | ? → ? | — |
| F056 #5 | ? | WRA | ? → ? | — |
| F056 #6 | ? | WRA | ? → ? | — |
| F058 #1 | ? | WRA | ? → ? | — |
| F058 #2 | ? | WRA | ? → ? | — |
| F058 #3 | ? | WR | ? → ? | — |
| F058 #4 | ? | WR | ? → ? | — |
| F058 #5 | ? | WRA | ? → ? | — |
| F058 #6 | ? | WRA | ? → ? | — |
| F058 #7 | ? | WRA | ? → ? | — |
| F058 #8 | ? | W | bit → bit | — |
| F058 #9 | ? | WRA | ? → ? | — |
| F058 #10 | ? | WRA | ? → ? | — |
| F058 #11 | ? | WRA | ? → ? | — |
| F058 #12 | ? | WRA | ? → ? | — |
| F058 #13 | ? | WRA | ? → ? | — |
| F058 #14 | ? | WRA | ? → ? | — |
| F058 #15 | ? | WRA | ? → ? | — |
| F058 #16 | ? | WRA | ? → ? | — |
| F05B #1 | ? | WAP | ? → ? | — |
| F061 #1 | unitVersion | WRAP | u8 → u8 | — |
| F061 #2 | pairSelectorA | W | bit → bit | — |
| F061 #3 | pairSelectorB | W | bit → bit | — |
| F061 #4 | pairSelectorC | W | bit → bit | — |
| F061 #5 | ? | W | bit → bit | — |
| F061 #6 | ? | W | bit → bit | — |
| F06A #1 | message | WRA | V → V | — |
| F06A #2 | speaker | WRA | V → V | — |
| F06A #3 | teamIdx | WRA | bits32 → bits32 | teamIdx == 0 &#124;&#124; teamIdx == localTeam |
| F06A #4 | showInGame | W | bit → bit | — |
| F06F #1 | ? | W | bit → bit | — |
| F070 #1 | unitVersion | WRAP | u8 → u8 | — |
| F070 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count |
| F070 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F070 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F077 #1 | ? | WAP | ? → ? | — |
| F078 #1 | playerId | WRA | bits32 → bits32 | — |
| F078 #2 | unlockKey | WR | V → V | — |
| F078 #3 | stage | WRA | bits32 → bits32 | — |
| F078 #4 | wp | WRA | bits32 → bits32 | — |
| F078 #5 | exp | WRA | bits32 → bits32 | — |
| F07A #1 | updateSequence | WA | u8 → u8 | — |
| F07A #2 | team | WA | u8 → u8 | — |
| F07A #3 | innerStream | W | S → S | — |
| F07C #1 | ? | WA | ? → ? | — |
| F07C #2 | ? | W | ? → ? | — |
| F07E #1 | ? | WAP | ? → ? | — |
| F07F #1 | targetRef | W | u16 → u16 | — |
| F07F #2 | direction | WAP | 3*f32 → 3*f32 | — |
| F07F #3 | scale | WAP | f32 → f32 | — |
| F082 #1 | countEffects | WRAP | i32 → i32 | — |
| F082 #2 | delay | WRAP | 2*f32 → 2*f32 | — |
| F082 #3 | offset | WAP | 3*f32 → 3*f32 | — |
| F082 #4 | radiusOffset | WRAP | 2*f32 → 2*f32 | — |
| F08F #1 | translation | WAP | 3*f32 → 3*f32 | — |
| F08F #2 | rotation | WRAP | 4*f32 → 4*f32 | allZero => identity |
| F08F #3 | registrationIndex | WRAP | i32 → i32 | index >= 0 |
| F08F #4 | ? | WRP | 1.0f on observed sender → ? | — |
| F091 #1 | ? | W | ? → ? | — |
| F091 #2 | ? | W | ? → ? | — |
| F093 #1 | objectKey | WRAP | u16 → u16 | — |
| F093 #2 | ? | WRP | ? → ? | — |
| F093 #3 | ? | WP | ? → ? | — |
| F093 #4 | ? | WR | ? → ? | — |
| F093 #5 | ? | WP | ? → ? | — |
| F093 #6 | unitVersion | WRP | u8 → u8 | — |
| F093 #7 | ? | W | bit → bit | — |
| F093 #8 | ? | W | bit → bit | — |
| F095 #1 | ? | WP | ? → ? | — |
| F095 #2 | ? | WP | ? → ? | — |
| F09C #1 | economyKey | WRA | bits64 → bits64 | — |
| F09C #2 | lookupA | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — |
| F09C #3 | lookupB | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — |
| F09C #4 | quantityDelta | WR | i32 → i32 | — |
| F09D #1 | ? | WA | ? → ? | — |
| F09D #2 | ? | W | ? → ? | — |
| F09D #3 | ? | W | ? → ? | — |
| F09F #1 | triggerNo | WAP | i16 → i16 | 0 &lt;= triggerNo &lt; groupCount |
| F09F #2 | gunNo | WAP | i16 → i16 | 0 &lt;= gunNo &lt; gunCount |
| F09F #3 | beltRounds | WAP | bits32 → bits32 | — |
| F0A0 #1 | ? | WAP | ? → ? | — |
| F0A1 #1 | triggerGroup | WAP | i8 → i8 | — |
| F0A1 #2 | reloadTime | WAP | bits32 → bits32 | — |
| F0A5 #1 | artilleryPoint | WAP | 3*f32 → 3*f32 | — |
| F0A6 #1 | targetCenter | WAP | 3*f32 → 3*f32 | — |
| F0A6 #2 | seed | WRAP | bits32 → bits32 | — |
| F0A6 #3 | startTime | WRAP | f32 → f32 | — |
| F0A6 #4 | lookupKey | WRAP | bits64 → bits64 | — |
| F0A7 #1 | ? | W | ? → ? | — |
| F0AC #1 | ? | W | bit → bit | — |
| F0AC #2 | ? | W | ? → ? | — |
| F0AC #3 | ? | WRAP | ? → ? | — |
| F0AC #4 | ? | WRA | ? → ? | — |
| F0AC #5 | ? | WRA | ? → ? | — |
| F0AC #6 | ? | WRA | ? → ? | — |
| F0AC #7 | ? | WRA | ? → ? | — |
| F0AC #8 | ? | WRA | ? → ? | — |
| F0AC #9 | ? | WRA | ? → ? | — |
| F0AC #10 | ? | WRA | ? → ? | — |
| F0AC #11 | ? | WRA | ? → ? | — |
| F0AC #12 | ? | WRAP | ? → ? | — |
| F0AC #13 | ? | WRA | ? → ? | — |
| F0AC #14 | ? | W | bit → bit | — |
| F0B1 #1 | ? | WAP | ? → ? | — |
| F0B1 #2 | ? | WAP | ? → ? | — |
| F0B1 #3 | ? | WAP | ? → ? | — |
| F0B2 #1 | p0 | WP | 3*f32 → 3*f32 | — |
| F0B2 #2 | p1 | WP | 3*f32 → 3*f32 | — |
| F0B2 #3 | color0 | WRP | u8 → u8 | — |
| F0B2 #4 | color1 | WR | u8 → u8 | — |
| F0B2 #5 | color2 | WR | u8 → u8 | — |
| F0B2 #6 | color3 | WR | u8 → u8 | — |
| F0B2 #7 | displayParam | WR | bits32 → bits32 | — |
| F0B3 #1 | center | WP | 3*f32 → 3*f32 | — |
| F0B3 #2 | radius | WRP | f32 → f32 | — |
| F0B3 #3 | ? | WRP | u8 → u8 | — |
| F0B3 #4 | ? | WR | u8 → u8 | — |
| F0B3 #5 | ? | WR | u8 → u8 | — |
| F0B3 #6 | ? | WR | u8 → u8 | — |
| F0B3 #7 | ? | WRP | u8 → u8 | — |
| F0B3 #8 | displayParam | WRP | bits32 → bits32 | — |
| F0BC #1 | objectRef | W | u16 → u16 | — |
| F0BC #2 | eventStream | W | S → S | — |
| F0BD #1 | weaponSlot | WAP | u8 → u8 | — |
| F0BD #2 | ammoIndex | WAP | u8 → u8 | — |
| F0BD #3 | ammoCount | WAP | bits32 → bits32 | — |
| F0BF #1 | recordIndex | WP | u8 → u8 | — |
| F0BF #2 | rangeId | WP | u16 → u16 | — |
| F0BF #3 | delta | WP | f32 → f32 | f32(previous+delta) |
| F0C0 #1 | missionResultPath | W | bit → bit | — |
| F0C0 #2 | resultBit | W | bit → bit | result=q+1 |
| F0C1 #1 | ? | WA | ? → ? | — |
| F0C1 #2 | ? | WA | ? → ? | — |
| F0C1 #3 | ? | WA | ? → ? | — |
| F0C2 #1 | ? | W | ? → ? | — |
| F0C2 #2 | ? | WA | ? → ? | — |
| F0C2 #3 | ? | W | ? → ? | — |
| F0C3 #1 | ? | WA | ? → ? | — |
| F0C3 #2 | ? | WA | ? → ? | — |
| F0C3 #3 | ? | W | ? → ? | — |
| F0C4 #1 | ? | WP | ? → ? | — |
| F0C7 #1 | ? | W | ? → ? | — |
| F0C8 #1 | ? | W | ? → ? | — |
| F0C9 #1 | ? | WP | ? → ? | — |
| F0CA #1 | repairAssistee | W | u16 → u16 | — |
| F0CA #2 | requestedState | W | bit → bit | — |
| F0CC #1 | rotation | WRA | 4*f32 → 4*f32 | — |
| F0CC #2 | relativeOffset | WA | 3*f32 → 3*f32 | — |
| F0CC #3 | direction | WA | 3*f32 → 3*f32 | — |
| F0CC #4 | ? | WRA | i16 → i16 | — |
| F0CC #5 | viewScalar | WRA | f32 → f32 | — |
| F0CC #6 | resolveReference | W | bit → bit | — |
| F0CC #7 | objectReference | WR | E → E | lookup only if #6 |
| F0CF #1 | slot | WRAP | u8 → u8 | — |
| F0CF #2 | point | W | 3*f32 → 3*f32 | — |
| F0CF #3 | transform | W | bit → bit | — |
| F0CF #4 | updateHistory | W | bit → bit | — |
| F0D2 #1 | player | WRA | i32 → i32 | on_order_result_received: player -> playerId |
| F0D2 #2 | orderId | WR | V → V | — |
| F0D2 #3 | score | WRA | f32 → f32 | on_order_result_received: param -> score |
| F0D2 #4 | wp | WRA | bits32 → bits32 | — |
| F0D2 #5 | exp | WRA | bits32 → bits32 | — |
| F0D5 #1 | mode | WAP | bits32 → bits32 | — |
| F0D5 #2 | branch | W | bit → bit | — |
| F0D6 #1 | trigger | WAP | u8 → u8 | — |
| F0D6 #2 | groupPair | WAP | u8 → triggerGroup=q>>4, ammoGroup=q&15 | — |
| F0D6 #3 | distanceLimit | WAP | u16 → f32(u16(q)) meters | — |
| F0D7 #1 | ? | WAP | ? → ? | — |
| F0D7 #2 | ? | WRAP | ? → ? | — |
| F0D7 #3 | ? | WRAP | ? → ? | — |
| F0D7 #4 | ? | WRAP | ? → ? | — |
| F0D7 #5 | ? | WRAP | ? → ? | — |
| F0D7 #6 | ? | WRP | ? → ? | — |
| F0D7 #8 | ? | WRAP | ? → ? | — |
| F0D7 #9 | ? | WRAP | ? → ? | — |
| F0D7 #10 | ? | WRAP | ? → ? | — |
| F0D8 #1 | mapPoint | W | 3*f32 → 3*f32 | mapReady && dx != 0 && dz != 0 => project; else origin |
| F0D8 #2 | queuedScalar | WA | f32 → f32 | — |
| F0D8 #3 | exclusionTag | WA | u8 → u8 | tag != localTag |
| F0DD #1 | ? | WAP | ? → ? | — |
| F0DF #1 | ? | WRA | ? → ? | — |
| F0DF #2 | ? | WR | ? → ? | — |
| F0DF #3 | ? | WRA | ? → ? | — |
| F0DF #4 | ? | W | bit → bit | — |
| F0E1 #1 | crewTimerRequest | W | bit → bit | — |
| F0E2 #1 | ? | W | bit → bit | — |
| F0E2 #2 | ? | W | bit → bit | — |
| F0E6 #1 | ? | WP | ? → ? | — |
| F0E6 #2 | ? | WP | ? → ? | — |
| F0E7 #1 | ? | WP | ? → ? | — |
| F0E7 #2 | ? | WP | ? → ? | — |
| F0E7 #3 | ? | WP | ? → ? | — |
| F0E8 #1 | ? | WP | ? → ? | — |
| F0E8 #2 | ? | WP | ? → ? | — |
| F0E8 #3 | ? | WP | ? → ? | — |
| F0E8 #4 | ? | WRP | ? → ? | — |
| F0E9 #1 | ? | W | ? → ? | — |
| F0EC #1 | ? | W | ? → ? | — |
| F0EF #1 | ? | W | ? → ? | — |
| F0EF #2 | ? | W | ? → ? | — |
| F0F0 #1 | distanceMeters | WAP | f32 → f32 | step &lt; 0: skip; d=f32(distance+offset); step == 0: d; else f32(trunc(f32(f32(d+f32(step*0.5))/step))*step) |
| F0F6 #1 | ? | W | bit → bit | — |
| F0F6 #2 | ? | W | bit → bit | — |
| F0FB #1 | singleShotByTurret | W | bit → bit | — |
| F0FD #1 | isAlternativeShotFreq | W | bit → bit | — |
| F0FF #1 | ? | WP | ? → ? | — |
| F100 #1 | isSeparatedEnginesControl | W | bit → bit | — |
| F101 #1 | repairAssistant | W | u16 → u16 | — |
| F101 #2 | requestedState | W | bit → bit | — |
| F102 #1 | ? | W | ? → ? | — |
| F102 #2 | ? | WR | ? → ? | — |
| F102 #3 | ? | WR | ? → ? | — |
| F102 #4 | ? | WR | ? → ? | — |
| F102 #5 | ? | WR | ? → ? | — |
| F102 #6 | ? | WR | ? → ? | — |
| F102 #7 | ? | WR | ? → ? | — |
| F102 #8 | ? | WR | ? → ? | — |
| F103 #1 | ? | WA | ? → ? | — |
| F104 #1 | unitRef | WR | u16 → u16 | — |
| F104 #2 | partNameIndex | WRAP | i16 → i16 | — |
| F104 #3 | level | WRAP | u8 → u8 | — |
| F104 #4 | source | WRAP | u8 → u8 | — |
| F108 #1 | irProjectorEnabled | W | bit → bit | — |
| F10A #1 | requestedMode | WAP | i32 → i32 | — |
| F10A #2 | previousMode | WAP | i32 → i32 | — |
| F10F #1 | ? | WAP | ? → ? | — |
| F114 #1 | ? | WP | ? → ? | — |
| F116 #1 | ? | WP | ? → ? | — |
| F117 #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — |
| F117 #2 | feedbackFlags | WA | u8 → u8 | — |
| F117 #3 | ? | WA | f32 → f32 | — |
| F118 #1 | unitRef | W | u16 → u16 | — |
| F118 #2 | partNameIndex | WAP | i16 → i16 | — |
| F119 #1 | opticsRequest | W | bit → bit | — |
| F11E #1 | ? | W | bit → bit | — |
| F11E #2 | ? | WRAP | ? → ? | — |
| F11E #3 | ? | WRAP | ? → ? | — |
| F11E #4 | ? | WRAP | ? → ? | — |
| F11E #5 | ? | W | bit → bit | — |
| F11E #6 | ? | W | bit → bit | — |
| F11E #7 | ? | WRP | ? → ? | — |
| F11F #1 | stealthEnabled | W | bit → bit | — |
| F121 #1 | ? | WAP | ? → ? | — |
| F121 #2 | ? | WP | ? → ? | — |
| F124 #1 | shovelRequest | W | bit → bit | — |
| F125 #1 | ? | W | bit → bit | — |
| F125 #2 | ? | WAP | ? → ? | — |
| F126 #1 | ? | W | bit → bit | — |
| F126 #2 | ? | WAP | ? → ? | — |
| F127 #1 | extinguishAssistee | W | u16 → u16 | — |
| F127 #2 | requestedState | W | bit → bit | — |
| F128 #1 | extinguishAssistant | W | u16 → u16 | — |
| F128 #2 | requestedState | W | bit → bit | — |
| F129 #1 | ? | W | bit → bit | — |
| F129 #2 | ? | WRAP | ? → ? | — |
| F129 #3 | ? | WRAP | ? → ? | — |
| F129 #4 | ? | W | bit → bit | — |
| F129 #5 | ? | WRAP | ? → ? | — |
| F12A #1 | sightDistance | WAP | f32 → f32 | unit valid && !isnan(q) && q != previous |
| F131 #1 | ? | WAP | ? → ? | — |
| F133 #1 | ? | WP | ? → ? | — |
| F133 #2 | ? | W | bit → bit | — |
| F133 #3 | ? | W | bit → bit | — |
| F133 #4 | ? | WR | ? → ? | — |
| F134 #1 | ? | WAP | ? → ? | — |
| F139 #1 | arePriSecTriggersCombined | W | bit → bit | — |
| F13A #2 | partIndex | WAP | i16 → i16 | 0 &lt;= index &lt; count |
| F13A #3 | ratio | WAP | trunc(f32(clamp(t,0,1)*255)) → f32(q/255) | — |
| F13C #1 | ? | WP | ? → ? | — |
| F13C #2 | ? | WRA | ? → ? | — |
| F13C #3 | ? | WRA | ? → ? | — |
| F13C #4 | ? | WRA | ? → ? | — |
| F13D #1 | ? | WAP | ? → ? | — |
| F13E #1 | ? | W | bit → bit | — |
| F13E #2 | ? | WRAP | ? → ? | — |
| F13E #3 | ? | WRAP | ? → ? | — |
| F13E #4 | ? | WP | ? → ? | — |
| F140 #1 | ? | W | bit → bit | — |
| F140 #2 | ? | WAP | ? → ? | — |
| F141 #1 | ? | W | ? → ? | — |
| F141 #2 | ? | WAP | ? → ? | — |
| F142 #1 | ? | WP | ? → ? | — |
| F142 #2 | ? | WAP | ? → ? | — |
| F142 #3 | ? | W | bit → bit | — |
| F143 #1 | forceBenchmark | W | bit → bit | — |
| F144 #1 | ? | WRAP | ? → ? | — |
| F144 #2 | ? | WRAP | ? → ? | — |
| F144 #3 | ? | WRAP | ? → ? | — |
| F144 #4 | ? | WRAP | ? → ? | — |
| F148 #1 | ? | WA | ? → ? | — |
| F14B #1 | ? | W | bit → bit | — |
| F14B #2 | ? | W | bit → bit | — |
| F14B #3 | ? | W | bit → bit | — |
| F14B #4 | ? | WRAP | ? → ? | — |
| F14B #5 | ? | WRAP | ? → ? | — |
| F14B #6 | ? | WP | ? → ? | — |
| F14C #1 | ? | WRAP | ? → ? | — |
| F14C #3 | ? | W | bit → bit | — |
| F14C #4 | ? | W | bit → bit | — |
| F14C #5 | ? | W | bit → bit | — |
| F14D #1 | periscopeRequest | W | bit → bit | q && periscopeCanBeEnabled |
| F14F #1 | ? | WRAP | ? → ? | — |
| F14F #2 | ? | W | bit → bit | — |
| F14F #3 | ? | WRAP | ? → ? | — |
| F14F #4 | ? | WRAP | ? → ? | — |
| F14F #5 | ? | WP | ? → ? | — |
| F14F #6 | ? | WRAP | ? → ? | — |
| F14F #7 | ? | WRAP | ? → ? | — |
| F150 #1 | ? | WAP | ? → ? | — |
| F150 #2 | ? | W | bit → bit | — |
| F150 #3 | ? | WAP | ? → ? | — |
| F153 #1 | ? | WR | ? → ? | — |
| F153 #2 | ? | WR | ? → ? | — |
| F153 #3 | ? | WR | ? → ? | — |
| F153 #4 | ? | WR | ? → ? | — |
| F153 #5 | ? | WR | ? → ? | — |
| F153 #6 | ? | W | bit → bit | — |
| F155 #1 | ? | WA | ? → ? | — |
| F155 #2 | ? | W | ? → ? | — |
| F156 #1 | ? | W | ? → ? | — |
| F157 #1 | ? | WR | ? → ? | — |
| F157 #2 | ? | WRA | ? → ? | — |
| F157 #3 | ? | WR | ? → ? | — |
| F157 #4 | ? | WR | ? → ? | — |
| F157 #5 | ? | WRA | ? → ? | — |
| F158 #1 | ? | W | bit → bit | — |
| F158 #2 | ? | WAP | ? → ? | — |
| F159 #1 | ? | W | ? → ? | — |
| F159 #2 | eventKey | WAP | bits32 → bits32 | blocked = size(blockSet) after deduplication |
| F159 #3 | ? | WP | ? → ? | — |
| F15D #1 | fuseModeIndex | WAP | i8 → i8 | 0 &lt;= q &lt;= 3 |
| F15E #1 | eventKey | WAP | bits32 → bits32 | — |
| F15E #2 | crewKilledDelta | WAP | bits32 → bits32 | crewKilled += delta independently of event deduplication |
| F15F #1 | objectRefA | W | u16 → u16 | — |
| F15F #2 | innerStream | W | S → S | — |
| F15F #3 | objectRefB | W | u16 → u16 | — |
| F160 #1 | ? | WA | ? → ? | — |
| F162 #1 | ricochetSelector | W | bit → bit | 0: nonpenetration; 1: ricochet |
| F163 #1 | hintVisibility | W | bit → bit | — |
| F164 #1 | ? | W | bit → bit | — |
| F164 #2 | ? | WRAP | ? → ? | — |
| F164 #3 | ? | WP | ? → ? | — |
| F164 #4 | ? | WRAP | ? → ? | — |
| F164 #5 | ? | WRAP | ? → ? | — |
| F165 #1 | ? | W | bit → bit | — |
| F165 #2 | ? | WAP | ? → ? | — |
| F166 #1 | ? | W | ? → ? | — |
| F167 #1 | shipStrategyAction | W | bit → bit | — |
| F169 #1 | crewHitUpdateFlag | W | inputByte == 1 → bit | — |
| F16A #1 | cameraScalar | WAP | f32 → f32 | — |
| F16A #2 | projectionEnabled | W | bit → bit | — |
| F16A #3 | worldPoint | WAP | 3*f32 → 3*f32 | — |
| F16C #1 | isEnableAlternativeTankControl | W | bit → bit | — |
| F16D #1 | ? | WAP | ? → ? | — |
| F16E #1 | enabled | W | bit → bit | — |
| F16E #2 | sightPair | WAP | 2*f32 → 2*f32 | — |
| F170 #1 | ? | WAP | ? → ? | — |
| F172 #1 | ? | W | ? → ? | — |
| F173 #1 | dcExplosionDepth | WAP | f32 → f32 | !isnan(q) && q != previous |
| F174 #1 | ? | WAP | ? → ? | — |
| F175 #1 | trackingId | WAP | bits32 → bits32 | — |
| F175 #2 | triggerGroup | WAP | i16 → i16 | index >= 0 && inRange && mapped && seeker |
| F175 #3 | time | WAP | f32 → f32 | — |
| F176 #1 | ? | WAP | ? → ? | — |
| F177 #1 | fpvShellCameraControlEnabled | W | bit → bit | capable && q |
| F17A #1 | weaponIndex | WAP | u8 → u8 | — |
| F17A #2 | cacheKey | WAP | u8 → u8 | — |
| F17A #3 | result | WP | u8 → u8 | — |
| F17B #1 | weaponIndex | WAP | u8 → u8 | — |
| F17B #2 | addend | WAP | f32 → f32 | — |
| F17D #1 | key | WRA | u8 → u8 | — |
| F17D #2 | apply | W | bit → bit | — |
| F17D #3 | matchAndSlot | WRA | u8 → match=q>>4, slot=q&15 | apply |
| F17D #4 | timeCode | WRA | u16 → f32(u16(q)) | apply |
