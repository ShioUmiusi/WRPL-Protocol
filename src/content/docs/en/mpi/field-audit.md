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
| B013 Airburst projectile reconstruction | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B01D ? | table | 21 | 0 | 0 | 0 | 0 | 0 |
| B01E Aircraft change result from host | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B02C Mission time scale and trigger clock | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B03D Score and reward notification | table | 9 | 0 | 0 | 0 | 0 | 0 |
| B040 Air hit statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 Air position statistics submission | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 Per-player model sync retry reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 Spectate request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B063 Vehicle control history confirmation or reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B065 Flight model control input | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 Flight model authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 Reflection variable selection | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B068 ? | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B069 Unit delta compression packet confirmation and reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E Cumulative damage-part hit count | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B072 Relayed preset voice message | table | 8 | 0 | 0 | 0 | 0 | 0 |
| B07B F07A progress acknowledgement | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B07D F07C progress acknowledgement | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B083 Flight-model desynchronization statistics | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B085 Bailout timer expiry notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 Preset voice message request | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B08B Vehicle control history packet | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C Vehicle authority-approved state | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D Sequenced batch with weapon states | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 Named integer property update | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B091 ? | table | 3 | 3 | 3 | 3 | 3 | 0 |
| B092 ? | table | 2 | 2 | 2 | 2 | 2 | 0 |
| B095 Ground vehicle desynchronization statistics | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B097 Ground vehicle exit request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 Respawn information and slot refresh | table | 8 | 0 | 0 | 0 | 0 | 0 |
| B0A2 Request respawn base resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 Partial unit physics snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 Client module inventory report | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 Host player ES update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA Client module inventory baseline | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 Winch eligibility and scope | table | 2 | 0 | 0 | 0 | 0 | 0 |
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
| D007 Infantry member slot cleanup | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D008 Infantry member state transition | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D009 Infantry object phase and cleanup gate | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D00A Infantry member reference position | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00B Infantry member motion multiplier | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00F Unit attachable configuration | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D01F Shell airburst effect | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D020 Linked turret two-component control update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D039 Deferred construction data for replicated objects | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E One 32-bit and three 96-bit fields | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D03F Cutscene timer state | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D041 Weapon slot aim reference and angle cache control | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D043 Replay camera parameters | table | 7 | 1 | 1 | 1 | 1 | 0 |
| D044 Camera control list slot synchronization | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D045 Set local player number | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D046 Unit weapon reload event | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D047 Per-slot aircraft engine state; RPM interpretation is a candidate, exact units undetermined | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 Aircraft collision-point effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A Cockpit instrument input snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 Asynchronous unit change notification | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D089 Decal list processing mode | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D08E Oriented self-destruction effect | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D0AD Unit delayed-state synchronization | table | 1 | 0 | 0 | 0 | 0 | 0 |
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
| F026 Turret axis 0 override | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F027 Turret axis 1 override | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F028 Mission trigger action | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F02D Reflection data batch including player slot records | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F Unit respawn request | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F030 Unit respawn | table | 11 | 0 | 0 | 0 | 0 | 0 |
| F031 Damage part state update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 Repair-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 Local target search timer for a detected unit | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F038 Owner player view direction and auxiliary state | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B Scripted HUD hint | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04B Unit death event. Death alone does not establish entity destruction. | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D Aircraft explosion event and fuel scaling | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F04E Unit death position | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04F Damage fragment version check | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F050 Unit bailout handling | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 Weapon slot azimuth and elevation | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F053 Unit resupply notification request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 Unit resupply notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 Mission outcomes by team | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F056 Critical hit report | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F058 Kill report | table | 16 | 0 | 0 | 0 | 0 | 0 |
| F05B Context object reference used in camera changes | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F05D End-of-match notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E Server quit notice | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 Gear-related state and three selectors | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F06A Mission dialogue and team filter | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F Receipt marker and latest flag | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F070 Weapon slot azimuth and elevation | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F071 In-air rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 Batch position synchronization for ground units | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 Ground unit movement synchronization variant | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 Aircraft service fade trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 Logistics action summary trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 Logistics action mask | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F078 Streak unlock reward notification | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F07A Team mission indicators | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F07C Shared mission timers | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F07E Aircraft radio speech request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F07F Target selection and view update | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F082 Unit damage effect parameters | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F08F Indexed unit transform registration | table | 4 | 3 | 4 | 3 | 3 | 0 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F092 Base destroyed | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 Unit version resynchronization | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F093 Unit version resynchronization | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 Base restored | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 Base reset | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F096 Mission waypoint marker removal | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 Capture-state reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 Unit-linked effect batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A Damage model part state delta | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B Part delta baseline acknowledgement | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C Weapon inventory count adjustment | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F09D Local player modification update | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F09E Airfield rearm request | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F Gun belt reload completed | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0A0 Single-shot request for a ground weapon group | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A1 Weapon reload schedule update | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0A5 Artillery target coordinates | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A6 Artillery strike at a designated location | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0A7 Single-entry attack target reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0AA Single-record reflection update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB Damaged visual model node updates | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC Ground damage and destruction-model creation | table | 14 | 0 | 0 | 0 | 0 | 0 |
| F0B1 Unit single-shot event. Timing alone cannot identify the barrel during a salvo. | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0B2 Debug line drawing | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F0B3 Debug sphere drawing | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F0B6 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 Area effect reconstruction batch | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB Damage model event request (unused in this dispatch) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC Damage model event data | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0BD Absolute weapon ammunition count update | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0BF Race record increment | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C0 Personal mission result | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0C1 Local player ammunition initialization | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C2 Hit record with spatial references for both parties | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C3 Match initialization parameters | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C4 Request a kill streak reward | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C7 Clear a pending rope connection reference | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C8 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C9 Order request response | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0CA Prepare to assist repair | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0CB Damage model snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC Unit view directions and reference state | table | 7 | 6 | 7 | 7 | 6 | 0 |
| F0CF Recovery state and per-slot geometry update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0D2 Order winner result | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F0D5 Gunner and ship CIWS modes | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0D6 Ground weapon start fire with a travel limit | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0D7 Hit position indicator and two-object branch | table | 9 | 0 | 0 | 0 | 0 | 0 |
| F0D8 Map cell scalar enqueue | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0DB Batch of weapon positions | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD Ground vehicle trigger selection request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0DF Weather and skylight parameter synchronization | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E0 Select crew healing part and update healing time | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 Driver and gunner replacement timer request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0E2 Ground vehicle repair request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E3 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E6 Tank local impulse and application point | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E7 Ground model kill effect and spatial clipping | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0E8 Ground-model transform update | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E9 Unit hit effect notification | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0EC Show or hide a mission prompt | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0ED Local item pickup notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF Race range record sequence | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F0 Time fuse distance setting | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0F6 Scouting preset and outcome | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F7 Object physics state (long layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 Object physics state (short layout) | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 Refueling-related notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA Conditional rewrite of the refueling summary flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB Ship single-shot request with turret grouping | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0FD Alternate rate of fire | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FF Ship steam effect state | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F100 Separate engine controls | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F101 Prepare to request repair help | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F102 Shot statistics text and associated position | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F103 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F104 Hit damage text report | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F108 IR projector switch | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F10A Night vision mode change | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F10C Visual torpedo reconstruction | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F Mission-scoped target designation request | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F111 Mission result notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 Activate speed booster | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 Request turret aim direction by player slot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 Turret aim direction update | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F115 Race countdown reset | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 Mission success or failure | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F117 Hit feedback and event sequence | table | 3 | 2 | 3 | 3 | 3 | 0 |
| F118 Part depletion notification | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F119 Raise or lower optics | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F11A Grouped replay projectile state | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E Support unit activation and initial transform | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F11F Stealth state request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F120 Friendly fire warning hint | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 Active protection entry and world position | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F122 Terrain deformation cell update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 Terrain modification patch runs | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 Requested dozer blade state | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F125 Ground weapon lock request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F126 Ground weapon lock request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F127 Prepare to assist extinguishing | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F128 Request extinguishing help | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F129 Support unit activation state and catapult | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F12A Sight distance setting | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F12F Terrain comparison position and two elevation grids | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 Countermeasure trigger and smoke feedback | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 Current action bar selection | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F132 Shot failed while active protection was working | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 Unit-related explosion notification | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F134 Support aircraft change request slot | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F139 Ship primary and secondary trigger coupling | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F13A Ground-model damage notification index and ratio | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F13B Replay damage model part snapshot | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C Hit feedback and event sequence | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F13D Ground vehicle wreck separation seed | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F13E Aircraft hit trail effect | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F140 Unit control association release and target selection | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F141 UAV target designation point request | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F142 Timed HUD and tactical map marker | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F143 Benchmark mode setting | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F144 Unit hit direction and effect mask | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F148 Mission music event selection | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F14B Damage model entry state and effect selection | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F14C Ship part damage effect control | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F14D Periscope enable request | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F14F Strategy order node insertion with slot | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F150 Strategy order node cleanup with slot | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F151 Firework use event | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 Firework sequence follow-up | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 Client message with unresolved purpose | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F154 Shared submarine acoustic decoy and ship IRCM trigger | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 Strategy order queue snapshot for a slot | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F156 Unit damage visual state and offender reference | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F157 Severe damage report | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F158 Mission support unit respawn | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F159 Ship hit and armor-block event | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F15B Ship electronic warfare state update | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D Fuse mode index | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F15E Ship critical event and crew loss delta | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F15F Projectile hit and explosion replay snapshot | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F160 Ship electronic warfare · mark a projectile for suppression | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F161 Set rearm group flags | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 Ship hit feedback · ricochet or non-penetration | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F163 Press-to-rearm hint visibility | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F164 Strategy order node insertion without slot prefix | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F165 Strategy order node cleanup without slot prefix | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F166 Ship navigation target list | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F167 Strategy mode ship action state | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F168 Deactivate smoke screen | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 Ground model crew-hit and update gate | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16A Camera sightline world point and HUD projection | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F16C Alternative tank control mode | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16D Ship counter-thrust control and reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16E Torpedo sight flag and two-component state | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F16F Rearm control flag | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 Reload group schedule reset | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F172 Target reference relay | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F173 Depth charge explosion depth setting | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F174 Seeker deactivation by trigger category | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F175 Seeker tracking transitions | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F176 Ship torpedo hit notification | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F177 FPV shell camera control | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F179 Radio detection HUD notification | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A Weapon object cache update | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F17B Weapon misfire and reload notification path | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F17C Projectile creation batches and bullet property keys | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D Apply or remove a weapon slot selection record | table | 4 | 0 | 0 | 0 | 0 | 0 |

## Field evidence including partial results for candidates

These are role labels. Candidate IDs have only local operations established.

B091 and B092 share a lookup key. The bitset path uses envelope slot s, word s >> 5 and bit 1 << (s & 31). B091 requires local tag == #2 and != #3. Given capacity or successful growth, it sets the bit, increments only on insertion and replaces a negative timer with 2. Another mode increments unconditionally and sets 4. B092 requires matching #2 and a valid set bit. It clears and decrements, resetting storage and setting −1 if the count becomes nonpositive. Gameplay and time units remain open.

- B001 (associated) · `1=ringReadCursor`
- B091 (candidate) · `1=lookupKey, 2=matchingTag, 3=excludedTag`
- B092 (candidate) · `1=lookupKey, 2=matchingTag`
- B11D (candidate) · `1=objectKey`
- D043 (associated) · `7=objectReference`
- D11B (associated) · `1=useKillStreaks`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0E1 (associated) · `1=crewTimerRequest`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F108 (associated) · `1=irProjectorEnabled`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11F (associated) · `1=stealthEnabled`
- F124 (associated) · `1=shovelRequest`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F143 (associated) · `1=forceBenchmark`
- F14D (associated) · `1=periscopeRequest`
- F163 (associated) · `1=hintVisibility`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
