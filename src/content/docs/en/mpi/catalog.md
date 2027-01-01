---
title: Static MPI type catalog
---

Look up hexadecimal IDs from construction paths in client 2.63.0.50, including types without replay validation. Locate the ID using the [object reference rules](../encoding/) and compare the [replay index](../../reference/mpi-index/). [Field audit](../field-audit/) · [Download JSON](/WRPL-Protocol/mpi-catalog.json).

**Reading a row** — W/R identify shared writer and reader functions within this catalog build. The mask is the integer constructed by the writer. For table messages, read a little-endian u16 table offset and a ULEB128 mask, then visit set bits in ascending order. Entries show field number=width in bits. For example, F13A has mask 0xC and only fields #2 and #3, totaling 24 data bits. Use the packet width table for actual sizes. V, S, T, B and E identify distinct codec pairs with no implied fixed width. D043 uses E for a 16- or 24-bit object reference.

**Choosing a branch** — stream delegates to an inner bitstream, custom uses a dedicated codec, and stub returns immediately. A stub alone cannot establish an empty packet. F093 has two variants. Check the actual offset, mask and length. Static construction paths do not establish replay reachability or exhaustive coverage.

Associated, hypothesis and unknown follow the replay index. Candidate aliases are community labels from [wrpl-inspector](https://github.com/maxsupermanhd/wrpl-inspector) without native name confirmation. Identical encodings can serve different purposes.

Custom rows list widths and codecs in sequence. B? in B00D occurs only when a writer-side mode value equals 4. Its source is unresolved.

**Payload evidence for stub writers (2.63.0.54)**　The field column summarizes pre-submission operations for the matching stub variant. “No write found” covers traced paths only. “Unresolved” means no submission chain was established. Neither label alone proves an empty payload.

[Consumers and formulas](../consumers/) · [Arguments and receiver calculations](../arguments/) · [Members and defaults](../members/)

|ID|Write / read|Mask or branch|Field=bits|Semantic evidence|
|---|---|---|---|---|
|B001|W025 / R023|0x2|1=8|associated · Infantry synchronization ring read cursor|
|B00C|W065 / R065|0xe|1=8 2=8 3=S|associated · Infantry sync ring update and cursor reply|
|B00D|W122 / R122|custom|B → 1 → 1 → B?|associated · Player results processing|
|B00E|W001 / R001|stub|direct / helper / buffer handoff|associated · Replicated object batch|
|B013|W056 / R056|0x1e|1=96 2=16 3=16 4=1|associated · Airburst projectile reconstruction|
|B01D|W083 / R083|0x3ffffe|1=T 2=T 3=B 4=T 5=B 6=8 7=S 8=32 9=32 10=32 11=32 12=1 13=32 14=16 15=1 16=1 17=T 18=T 19=32 20=96 21=32|associated · Aircraft and weapon change request|
|B01E|W084 / R084|0x1e|1=8 2=T 3=T 4=32|associated · Aircraft change result from host|
|B02C|W046 / R046|0x6|1=32 2=1|associated · Mission time scale and trigger clock|
|B03D|W095 / R095|0x3fe|1=8 2=8 3=32 4=32 5=32 6=16 7=32 8=32 9=V|associated · Score and reward notification|
|B040|W001 / R001|stub|direct|associated · Air hit statistics submission|
|B042|W001 / R001|stub|helper|associated · Air position statistics submission|
|B060|W001 / R001|stub|direct|associated · Per-player model sync retry reset|
|B062|W011 / R020|0x2|1=32|associated · Spectate request|
|B063|W033 / R033|0x2|1=S|associated · Vehicle control history confirmation or reset|
|B065|W017 / R012|custom|8 → S|associated · Flight model control input|
|B066|W018 / R013|custom|8 → 8 → 32 → S|associated · Flight model authority-approved state|
|B067|W039 / R039|0x6|1=16 2=8|associated · Reflection variable selection|
|B068|W061 / R061|0xe|1=32 2=32 3=32|associated · Mission event dispatch|
|B069|W001 / R001|stub|buffer handoff|associated · Unit delta compression packet confirmation and reset|
|B06E|W012 / R011|0x6|1=32 2=32|associated · Cumulative damage-part hit count|
|B072|W063 / R063|0x1fe|1=32 2=1 3=32 4=32 5=32 6=16 7=32 8=32|associated · Relayed preset voice message|
|B07B|W066 / R066|0xe|1=8 2=8 3=8|associated · F07A progress acknowledgement|
|B07D|W023 / R021|0x6|1=8 2=8|associated · F07C progress acknowledgement|
|B083|W015 / R015|0xfe|1=32 2=32 3=32 4=32 5=32 6=32 7=8|associated · Flight-model desynchronization statistics|
|B085|W001 / R001|stub|no write found|associated · Bailout timer expiry notification|
|B088|W064 / R064|0xfe|1=1 2=32 3=32 4=32 5=16 6=32 7=32|associated · Preset voice message request|
|B08B|W017 / R012|custom|8 → S|associated · Vehicle control history packet|
|B08C|W018 / R013|custom|8 → 8 → 32 → S|associated · Vehicle authority-approved state|
|B08D|W008 / R008|stream|—|associated · Sequenced batch with weapon states|
|B090|W097 / R097|0x6|1=T 2=32|associated · Named integer property update|
|B091|W075 / R075|0xe|1=16 2=8 3=8|associated · Unit version slot registration|
|B092|W039 / R039|0x6|1=16 2=8|associated · Unit version slot removal|
|B095|W015 / R015|0xfe|1=32 2=32 3=32 4=32 5=32 6=32 7=8|associated · Ground vehicle desynchronization statistics|
|B097|W001 / R001|stub|no write found|associated · Ground vehicle exit request|
|B098|W096 / R096|0x1fe|1=32 2=32 3=V 4=32 5=1 6=32 7=1 8=32|associated · Respawn information and slot refresh|
|B0A2|W001 / R001|stub|no write found|associated · Request respawn base resynchronization|
|B0A3|W019 / R014|custom|8 → 32 → S|associated · Partial unit physics snapshot|
|B0A8|W008 / R008|stream|—|associated · Return stream during unit authority updates|
|B0B4|W001 / R001|stub|delegated|associated · Client module inventory report|
|B0B7|W038 / R037|custom|32 → 32 → 1 → 32 → 32 → 32 → 32 → 32 → S|associated · Host player ES update|
|B0BA|W001 / R001|stub|delegated|associated · Client module inventory baseline|
|B0C5|W029 / R028|0x6|1=1 2=1|associated · Winch eligibility and scope|
|B0C6|W079 / R079|0x6|1=16 2=96|associated · Rope connection creation|
|B0CE|W017 / R012|custom|8 → S|associated · Walker physics controls|
|B0D0|W025 / R023|0x2|1=8|unknown · Response trigger byte|
|B0D1|W040 / R040|0x6|1=8 2=S|candidate · ResponseChallenge|
|B0D3|W071 / R071|0x1e|1=32 2=32 3=96 4=32|associated · Team position marker response|
|B0D4|W070 / R070|0x6|1=32 2=96|associated · Team position marker request|
|B0DC|W019 / R014|custom|8 → 32 → S|associated · Rocket controls by projectile index|
|B0E5|W025 / R023|0x2|1=8|associated · Authority state buffer version acknowledgment|
|B0F5|W077 / R077|0xe|1=16 2=16 3=96|associated · Scouting request and view direction check|
|B106|W042 / R042|0x6|1=S 2=8|unknown · Mode-gated nested byte stream|
|B107|W042 / R042|0x6|1=S 2=8|associated · AC client queue message|
|B10B|W043 / R043|0x6|1=T 2=8|associated · Session kick reason and message|
|B11D|W081 / R081|0x6|1=16 2=S|associated · Unit pair bitset in detection updates|
|B12E|W001 / R001|stub|unresolved|associated · Terrain height comparison request|
|B13F|W001 / R001|stub|no write found|associated · Tracked mine detonation request|
|B145|W017 / R012|custom|8 → S|associated · Human control state|
|B16B|W032 / R032|0x6|1=96 2=32|associated · Spatial reference point for direction calculation|
|D002|W070 / R070|0x6|1=32 2=96|associated · Infantry member position|
|D005|W123 / R123|0xe|1=32 2=16 3=32|associated · Infantry target assignment|
|D006|W011 / R020|0x2|1=32|associated · Infantry member phase transition|
|D007|W046 / R046|0x6|1=32 2=1|associated · Infantry member slot cleanup|
|D008|W012 / R011|0x6|1=32 2=32|associated · Infantry member state transition|
|D009|W011 / R020|0x2|1=32|associated · Infantry object phase and cleanup gate|
|D00A|W070 / R070|0x6|1=32 2=96|associated · Infantry member reference position|
|D00B|W012 / R011|0x6|1=32 2=32|associated · Infantry member motion multiplier|
|D00F|W074 / R074|0x2|1=B|associated · Unit attachable configuration|
|D01F|W057 / R057|0xe|1=96 2=32 3=32|associated · Shell airburst effect|
|D020|W027 / R025|0x1e|1=32 2=32 3=32 4=32|associated · Linked turret two-component control update|
|D039|W001 / R001|stub|direct / helper / buffer handoff|associated · Deferred construction data for replicated objects|
|D03E|W089 / R089|0x1e|1=32 2=96 3=96 4=96|unknown · One 32-bit and three 96-bit fields|
|D03F|W028 / R027|0x2|1=1|associated · Cutscene timer state|
|D041|W090 / R090|0xe|1=16 2=1 3=96|associated · Weapon slot aim reference and angle cache control|
|D043|W045 / R045|0xfe|1=128 2=96 3=32 4=96 5=96 6=1 7=E|associated · Replay camera parameters|
|D044|W011 / R020|0x2|1=32|associated · Camera control list slot synchronization|
|D045|W012 / R011|0x6|1=32 2=32|associated · Set local player number|
|D046|W114 / R114|0x6|1=16 2=16|associated · Unit weapon reload event|
|D047|W008 / R008|stream|—|associated · Per-slot aircraft engine state; RPM interpretation is a candidate, exact units undetermined|
|D048|W001 / R001|stub|direct|associated · Aircraft collision-point effect batch|
|D04A|W008 / R008|stream|—|associated · Cockpit instrument input snapshot|
|D079|W046 / R046|0x6|1=32 2=1|associated · Asynchronous unit change notification|
|D089|W036 / R036|0x6|1=B 2=32|associated · Decal list processing mode|
|D08E|W004 / R004|0x1e|1=32 2=96 3=32 4=96|associated · Oriented self-destruction effect|
|D0AD|W028 / R027|0x2|1=1|associated · Unit delayed-state synchronization|
|D0FE|W033 / R033|0x2|1=S|associated · Hit replay record|
|D11B|W028 / R027|0x2|1=1|associated · Kill streak rule flag|
|D136|W001 / R001|stub|helper|associated · Replay reflectable object updates|
|D137|W001 / R001|stub|helper|associated · Replay per-unit typed snapshot|
|D146|W008 / R008|stream|—|associated · Replay VR hand poses|
|D171|W047 / R047|0x2|1=16|associated · Current selected target reference|
|D178|W008 / R008|stream|—|associated · Flight-model fuel stream|
|F010|W001 / R001|stub|no write found|associated · Leave mission request|
|F015|W014 / R019|0x6|1=32 2=48|associated · Conditional explosion and damage effects|
|F016|W011 / R020|0x2|1=32|associated · Damage smoke effect|
|F017|W011 / R020|0x2|1=32|associated · Damage fire effect|
|F018|W001 / R001|stub|no write found|associated · Simplified ground vehicle kill notification|
|F01A|W012 / R011|0x6|1=32 2=32|associated · Single-shot trigger group and member selection|
|F01B|W023 / R021|0x6|1=8 2=8|associated · Ground weapon start fire|
|F01C|W025 / R023|0x2|1=8|associated · Cease-fire event. Events can repeat, so counting them cannot establish shot counts.|
|F026|W116 / R116|0xe|1=32 2=32 3=1|associated · Turret axis 0 override|
|F027|W116 / R116|0xe|1=32 2=32 3=1|associated · Turret axis 1 override|
|F028|W058 / R058|0xe|1=V 2=B 3=S|associated · Mission trigger action|
|F02D|W001 / R001|stub|helper|associated · Reflection data batch including player slot records|
|F02F|W053 / R053|0xe|1=8 2=32 3=96|associated · Unit respawn request|
|F030|W100 / R100|0xffe|1=32 2=96 3=128 4=96 5=8 6=1 7=1 8=32 9=32 10=32 11=32|associated · Unit respawn|
|F031|W092 / R092|0x1e|1=32 2=32 3=1 4=1|associated · Damage part state update|
|F032|W001 / R001|stub|unresolved|candidate · UnitRequestRepair|
|F033|W001 / R001|stub|no write found|associated · Repair-related notification|
|F037|W059 / R059|0x6|1=16 2=16|associated · Local target search timer for a detected unit|
|F038|W001 / R001|stub|direct|associated · Owner player view direction and auxiliary state|
|F03B|W060 / R060|0x2|1=V|associated · Scripted HUD hint|
|F04B|W001 / R001|stub|no write found|associated · Unit death event. Death alone does not establish entity destruction.|
|F04D|W101 / R101|0x3e|1=1 2=32 3=96 4=96 5=96|associated · Aircraft explosion event and fuel scaling|
|F04E|W055 / R055|0x2|1=96|associated · Unit death position|
|F04F|W007 / R007|0xe|1=8 2=8 3=32|associated · Damage fragment version check|
|F050|W001 / R001|stub|no write found|associated · Unit bailout handling|
|F052|W094 / R094|0x1e|1=8 2=16 3=16 4=16|associated · Weapon slot azimuth and elevation|
|F053|W001 / R001|stub|unresolved|associated · Unit resupply notification request|
|F054|W001 / R001|stub|no write found|associated · Unit resupply notification|
|F055|W029 / R028|0x6|1=1 2=1|associated · Mission outcomes by team|
|F056|W010 / R010|0x7e|1=16 2=32 3=V 4=16 5=8 6=8|associated · Critical hit report|
|F058|W054 / R054|0x1fffe|1=32 2=V 3=16 4=16 5=32 6=8 7=8 8=1 9=8 10=V 11=32 12=V 13=V 14=V 15=32 16=V|associated · Kill report|
|F05B|W037 / R038|0x2|1=16|associated · Context object reference used in camera changes|
|F05D|W001 / R001|stub|no write found|associated · End-of-match notification|
|F05E|W001 / R001|stub|no write found|associated · Server quit notice|
|F061|W086 / R087|0x7e|1=8 2=1 3=1 4=1 5=1 6=1|associated · Gear-related state and three selectors|
|F06A|W062 / R062|0x1e|1=V 2=V 3=32 4=1|associated · Mission dialogue and team filter|
|F06B|W001 / R001|stub|unresolved|candidate · ResetGroundModelPositionDeltas|
|F06F|W028 / R027|0x2|1=1|unknown · Receipt marker and latest flag|
|F070|W094 / R094|0x1e|1=8 2=16 3=16 4=16|associated · Weapon slot azimuth and elevation|
|F071|W001 / R001|stub|no write found|associated · In-air rearm request|
|F073|W008 / R008|stream|—|associated · Batch position synchronization for ground units|
|F074|W008 / R008|stream|—|associated · Ground unit movement synchronization variant|
|F075|W001 / R001|stub|no write found|associated · Aircraft service fade trigger|
|F076|W001 / R001|stub|no write found|associated · Logistics action summary trigger|
|F077|W025 / R023|0x2|1=8|associated · Logistics action mask|
|F078|W068 / R068|0x3e|1=32 2=V 3=32 4=32 5=32|associated · Streak unlock reward notification|
|F07A|W065 / R065|0xe|1=8 2=8 3=S|associated · Team mission indicators|
|F07C|W040 / R040|0x6|1=8 2=S|associated · Shared mission timers|
|F07E|W025 / R023|0x2|1=8|associated · Aircraft radio speech request|
|F07F|W085 / R085|0xe|1=16 2=96 3=32|associated · Target selection and view update|
|F082|W016 / R026|0x1e|1=32 2=64 3=96 4=64|associated · Unit damage effect parameters|
|F08F|W087 / R086|0x1e|1=96 2=128 3=32 4=32|associated · Indexed unit transform registration|
|F091|W012 / R011|0x6|1=32 2=32|candidate · GmCutPartResponse|
|F092|W001 / R001|stub|no write found|associated · Base destroyed|
|F093|W076 / R076|0x1fe|1=16 2=32 3=96 4=128 5=96 6=8 7=1 8=1|associated · Unit version resynchronization|
|F093|W001 / R001|stub|no write found|associated · Unit version resynchronization|
|F094|W001 / R001|stub|no write found|associated · Base restored|
|F095|W052 / R052|0x6|1=8 2=32|associated · Base reset|
|F096|W001 / R001|stub|no write found|associated · Mission waypoint marker removal|
|F097|W001 / R001|stub|no write found|associated · Capture-state reset|
|F099|W008 / R008|stream|—|associated · Unit-linked effect batch|
|F09A|W008 / R008|stream|—|associated · Damage model part state delta|
|F09B|W008 / R008|stream|—|associated · Part delta baseline acknowledgement|
|F09C|W002 / R002|0x1e|1=64 2=V 3=V 4=32|associated · Weapon inventory count adjustment|
|F09D|W098 / R098|0xe|1=64 2=32 3=32|associated · Local player modification update|
|F09E|W001 / R001|stub|no write found|associated · Airfield rearm request|
|F09F|W091 / R091|0xe|1=16 2=16 3=32|associated · Gun belt reload completed|
|F0A0|W011 / R020|0x2|1=32|associated · Single-shot request for a ground weapon group|
|F0A1|W052 / R052|0x6|1=8 2=32|associated · Weapon reload schedule update|
|F0A5|W055 / R055|0x2|1=96|associated · Artillery target coordinates|
|F0A6|W113 / R113|0x1e|1=96 2=32 3=32 4=64|associated · Artillery strike at a designated location|
|F0A7|W047 / R047|0x2|1=16|associated · Single-entry attack target reset|
|F0AA|W001 / R001|stub|unresolved|associated · Single-record reflection update|
|F0AB|W008 / R008|stream|—|associated · Damaged visual model node updates|
|F0AC|W005 / R005|0x7ffe|1=1 2=96 3=32 4=64 5=32 6=32 7=32 8=32 9=32 10=32 11=32 12=32 13=32 14=1|associated · Ground damage and destruction-model creation|
|F0B1|W066 / R066|0xe|1=8 2=8 3=8|associated · Unit single-shot event. Timing alone cannot identify the barrel during a salvo.|
|F0B2|W048 / R048|0xfe|1=96 2=96 3=8 4=8 5=8 6=8 7=32|associated · Debug line drawing|
|F0B3|W049 / R049|0x1fe|1=96 2=32 3=8 4=8 5=8 6=8 7=8 8=32|associated · Debug sphere drawing|
|F0B6|W001 / R001|stub|no write found|associated · Cutscene timer completion and flight camera update|
|F0B8|W008 / R008|stream|—|associated · Area effect reconstruction batch|
|F0BB|W001 / R001|stub|unresolved|associated · Damage model event request (unused in this dispatch)|
|F0BC|W111 / R111|0x6|1=16 2=S|associated · Damage model event data|
|F0BD|W007 / R007|0xe|1=8 2=8 3=32|associated · Absolute weapon ammunition count update|
|F0BF|W121 / R121|0xe|1=8 2=16 3=32|associated · Race record increment|
|F0C0|W029 / R028|0x6|1=1 2=1|associated · Personal mission result|
|F0C1|W099 / R099|0xe|1=64 2=V 3=V|associated · Local player ammunition initialization|
|F0C2|W050 / R050|0xe|1=16 2=32 3=S|associated · Hit record with spatial references for both parties|
|F0C3|W044 / R044|0xe|1=64 2=8 3=S|associated · Match initialization parameters|
|F0C4|W025 / R023|0x2|1=8|associated · Request a kill streak reward|
|F0C7|W047 / R047|0x2|1=16|associated · Clear a pending rope connection reference|
|F0C8|W041 / R041|0x2|1=T|associated · Order item request and rejection reply|
|F0C9|W025 / R023|0x2|1=8|associated · Order request response|
|F0CA|W104 / R104|0x6|1=16 2=1|associated · Prepare to assist repair|
|F0CB|W008 / R008|stream|—|associated · Damage model snapshot|
|F0CC|W112 / R112|0xfe|1=128 2=96 3=96 4=16 5=32 6=1 7=E|associated · Unit view directions and reference state|
|F0CF|W124 / R124|0x1e|1=8 2=96 3=1 4=1|associated · Recovery state and per-slot geometry update|
|F0D2|W068 / R068|0x3e|1=32 2=V 3=32 4=32 5=32|associated · Order winner result|
|F0D5|W046 / R046|0x6|1=32 2=1|associated · Gunner and ship CIWS modes|
|F0D6|W024 / R022|0xe|1=8 2=8 3=16|associated · Ground weapon start fire with a travel limit|
|F0D7|W072 / R072|0x77e|1=96 2=32 3=8 4=8 5=32 6=8 8=8 9=32 10=32|associated · Hit position indicator and two-object branch|
|F0D8|W073 / R073|0xe|1=96 2=32 3=8|associated · Map cell scalar enqueue|
|F0DB|W008 / R008|stream|—|associated · Batch of weapon positions|
|F0DD|W011 / R020|0x2|1=32|associated · Ground vehicle trigger selection request|
|F0DF|W009 / R009|0x1e|1=B 2=B 3=32 4=1|associated · Weather and skylight parameter synchronization|
|F0E0|W001 / R001|stub|no write found|associated · Select crew healing part and update healing time|
|F0E1|W028 / R027|0x2|1=1|associated · Driver and gunner replacement timer request|
|F0E2|W029 / R028|0x6|1=1 2=1|associated · Ground vehicle repair request|
|F0E3|W115 / R115|custom|8 → 32 → 32 → S|associated · Unit version gated state update|
|F0E6|W020 / R016|0x6|1=96 2=96|associated · Tank local impulse and application point|
|F0E7|W021 / R017|0xe|1=96 2=96 3=96|associated · Ground model kill effect and spatial clipping|
|F0E8|W022 / R018|0x1e|1=96 2=96 3=96 4=384|associated · Ground-model transform update|
|F0E9|W033 / R033|0x2|1=S|associated · Unit hit effect notification|
|F0EC|W074 / R074|0x2|1=B|associated · Show or hide a mission prompt|
|F0ED|W006 / R006|custom|32 → 8 → 8|associated · Local item pickup notification|
|F0EF|W040 / R040|0x6|1=8 2=S|associated · Race range record sequence|
|F0F0|W011 / R020|0x2|1=32|associated · Time fuse distance setting|
|F0F6|W029 / R028|0x6|1=1 2=1|associated · Scouting preset and outcome|
|F0F7|W019 / R014|custom|8 → 32 → S|associated · Object physics state (long layout)|
|F0F8|W019 / R014|custom|8 → 32 → S|associated · Object physics state (short layout)|
|F0F9|W001 / R001|stub|no write found|associated · Refueling-related notification|
|F0FA|W001 / R001|stub|no write found|associated · Conditional rewrite of the refueling summary flag|
|F0FB|W028 / R027|0x2|1=1|associated · Ship single-shot request with turret grouping|
|F0FD|W028 / R027|0x2|1=1|associated · Alternate rate of fire|
|F0FF|W011 / R020|0x2|1=32|associated · Ship steam effect state|
|F100|W028 / R027|0x2|1=1|associated · Separate engine controls|
|F101|W104 / R104|0x6|1=16 2=1|associated · Prepare to request repair help|
|F102|W069 / R069|0x1fe|1=96 2=V 3=8 4=8 5=8 6=8 7=32 8=32|associated · Shot statistics text and associated position|
|F103|W041 / R041|0x2|1=T|associated · Console command text|
|F104|W067 / R067|0x1e|1=16 2=16 3=8 4=8|associated · Hit damage text report|
|F108|W028 / R027|0x2|1=1|associated · IR projector switch|
|F10A|W012 / R011|0x6|1=32 2=32|associated · Night vision mode change|
|F10C|W008 / R008|stream|—|associated · Visual torpedo reconstruction|
|F10F|W055 / R055|0x2|1=96|associated · Mission-scoped target designation request|
|F111|W001 / R001|stub|unresolved|associated · Mission result notification|
|F112|W001 / R001|stub|no write found|associated · Activate speed booster|
|F113|W001 / R001|stub|no write found|associated · Request turret aim direction by player slot|
|F114|W055 / R055|0x2|1=96|associated · Turret aim direction update|
|F115|W001 / R001|stub|no write found|associated · Race countdown reset|
|F116|W011 / R020|0x2|1=32|associated · Mission success or failure|
|F117|W102 / R102|0xe|1=48 2=8 3=32|associated · Hit feedback and event sequence|
|F118|W080 / R080|0x6|1=16 2=16|associated · Part depletion notification|
|F119|W028 / R027|0x2|1=1|associated · Raise or lower optics|
|F11A|W008 / R008|stream|—|associated · Grouped replay projectile state|
|F11E|W105 / R105|0xfe|1=1 2=32 3=32 4=8 5=1 6=1 7=384|associated · Support unit activation and initial transform|
|F11F|W028 / R027|0x2|1=1|associated · Stealth state request|
|F120|W001 / R001|stub|no write found|associated · Friendly fire warning hint|
|F121|W070 / R070|0x6|1=32 2=96|associated · Active protection entry and world position|
|F122|W008 / R008|stream|—|associated · Terrain deformation cell update|
|F123|W008 / R008|stream|—|associated · Terrain modification patch runs|
|F124|W028 / R027|0x2|1=1|associated · Requested dozer blade state|
|F125|W030 / R029|0x6|1=1 2=32|associated · Ground weapon lock request|
|F126|W030 / R029|0x6|1=1 2=32|associated · Ground weapon lock request|
|F127|W104 / R104|0x6|1=16 2=1|associated · Prepare to assist extinguishing|
|F128|W104 / R104|0x6|1=16 2=1|associated · Request extinguishing help|
|F129|W109 / R109|0x3e|1=1 2=32 3=32 4=1 5=32|associated · Support unit activation state and catapult|
|F12A|W011 / R020|0x2|1=32|associated · Sight distance setting|
|F12F|W008 / R008|stream|—|associated · Terrain comparison position and two elevation grids|
|F130|W001 / R001|stub|no write found|associated · Countermeasure trigger and smoke feedback|
|F131|W011 / R020|0x2|1=32|associated · Current action bar selection|
|F132|W001 / R001|stub|no write found|associated · Shot failed while active protection was working|
|F133|W003 / R003|0x1e|1=48 2=1 3=1 4=32|associated · Unit-related explosion notification|
|F134|W011 / R020|0x2|1=32|associated · Support aircraft change request slot|
|F139|W028 / R027|0x2|1=1|associated · Ship primary and secondary trigger coupling|
|F13A|W013 / R030|0xc|2=16 3=8|associated · Ground-model damage notification index and ratio|
|F13B|W008 / R008|stream|—|associated · Replay damage model part snapshot|
|F13C|W103 / R103|0x1e|1=48 2=8 3=8 4=32|associated · Hit feedback and event sequence|
|F13D|W011 / R020|0x2|1=32|associated · Ground vehicle wreck separation seed|
|F13E|W093 / R093|0x1e|1=1 2=32 3=32 4=96|associated · Aircraft hit trail effect|
|F140|W030 / R029|0x6|1=1 2=32|associated · Unit control association release and target selection|
|F141|W079 / R079|0x6|1=16 2=96|associated · UAV target designation point request|
|F142|W078 / R078|0xe|1=96 2=32 3=1|associated · Timed HUD and tactical map marker|
|F143|W028 / R027|0x2|1=1|associated · Benchmark mode setting|
|F144|W110 / R110|0x1e|1=8 2=8 3=8 4=8|associated · Unit hit direction and effect mask|
|F148|W060 / R060|0x2|1=V|associated · Mission music event selection|
|F14B|W118 / R118|0x7e|1=1 2=1 3=1 4=32 5=32 6=48|associated · Damage model entry state and effect selection|
|F14C|W031 / R031|0x3a|1=8 3=1 4=1 5=1|associated · Ship part damage effect control|
|F14D|W028 / R027|0x2|1=1|associated · Periscope enable request|
|F14F|W106 / R106|0xfe|1=32 2=1 3=32 4=32 5=96 6=32 7=32|associated · Strategy order node insertion with slot|
|F150|W107 / R107|0xe|1=32 2=1 3=32|associated · Strategy order node cleanup with slot|
|F151|W001 / R001|stub|no write found|associated · Firework use event|
|F152|W001 / R001|stub|no write found|associated · Firework sequence follow-up|
|F153|W082 / R082|0x7e|1=8 2=16 3=16 4=16 5=32 6=1|unknown · Client message with unresolved purpose|
|F154|W001 / R001|stub|no write found|associated · Shared submarine acoustic decoy and ship IRCM trigger|
|F155|W108 / R108|0x6|1=32 2=S|associated · Strategy order queue snapshot for a slot|
|F156|W033 / R033|0x2|1=S|associated · Unit damage visual state and offender reference|
|F157|W035 / R035|0x3e|1=16 2=32 3=V 4=16 5=8|associated · Severe damage report|
|F158|W030 / R029|0x6|1=1 2=32|associated · Mission support unit respawn|
|F159|W051 / R051|0xe|1=16 2=32 3=32|associated · Ship hit and armor-block event|
|F15B|W001 / R001|stub|unresolved|associated · Ship electronic warfare state update|
|F15D|W025 / R023|0x2|1=8|associated · Fuse mode index|
|F15E|W012 / R011|0x6|1=32 2=32|associated · Ship critical event and crew loss delta|
|F15F|W119 / R119|0xe|1=16 2=S 3=16|associated · Projectile hit and explosion replay snapshot|
|F160|W011 / R020|0x2|1=32|associated · Ship electronic warfare · mark a projectile for suppression|
|F161|W001 / R001|stub|no write found|associated · Set rearm group flags|
|F162|W028 / R027|0x2|1=1|associated · Ship hit feedback · ricochet or non-penetration|
|F163|W028 / R027|0x2|1=1|associated · Press-to-rearm hint visibility|
|F164|W117 / R117|0x3e|1=1 2=32 3=96 4=32 5=32|associated · Strategy order node insertion without slot prefix|
|F165|W030 / R029|0x6|1=1 2=32|associated · Strategy order node cleanup without slot prefix|
|F166|W033 / R033|0x2|1=S|associated · Ship navigation target list|
|F167|W028 / R027|0x2|1=1|associated · Strategy mode ship action state|
|F168|W001 / R001|stub|no write found|associated · Deactivate smoke screen|
|F169|W028 / R027|0x2|1=1|associated · Ground model crew-hit and update gate|
|F16A|W088 / R088|0xe|1=32 2=1 3=96|associated · Camera sightline world point and HUD projection|
|F16C|W028 / R027|0x2|1=1|associated · Alternative tank control mode|
|F16D|W011 / R020|0x2|1=32|associated · Ship counter-thrust control and reset|
|F16E|W034 / R034|0x6|1=1 2=64|associated · Torpedo sight flag and two-component state|
|F16F|W001 / R001|stub|no write found|associated · Rearm control flag|
|F170|W025 / R023|0x2|1=8|associated · Reload group schedule reset|
|F172|W047 / R047|0x2|1=16|associated · Target reference relay|
|F173|W011 / R020|0x2|1=32|associated · Depth charge explosion depth setting|
|F174|W011 / R020|0x2|1=32|associated · Seeker deactivation by trigger category|
|F175|W120 / R120|0xe|1=32 2=16 3=32|associated · Seeker tracking transitions|
|F176|W011 / R020|0x2|1=32|associated · Ship torpedo hit notification|
|F177|W028 / R027|0x2|1=1|associated · FPV shell camera control|
|F179|W001 / R001|stub|no write found|associated · Radio detection HUD notification|
|F17A|W066 / R066|0xe|1=8 2=8 3=8|associated · Weapon object cache update|
|F17B|W052 / R052|0x6|1=8 2=32|associated · Weapon misfire and reload notification path|
|F17C|W008 / R008|stream|—|associated · Projectile creation batches and bullet property keys|
|F17D|W026 / R024|0x1e|1=8 2=1 3=8 4=16|associated · Apply or remove a weapon slot selection record|
