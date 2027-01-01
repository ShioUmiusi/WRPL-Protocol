---
title: D04A cockpit parameter index
---

2.63.0.54. Count from the message ID. Read a little-endian u16 count at +2 and little-endian (u16 index, f32 value) pairs from +4. Normal length is `4 + 6 × N` bytes excluding outer framing. On receipt, clear all 522 slots and process at most 522 pairs in order. Out-of-range keys consume a pair. The last duplicate wins. An empty table clears all slots. A missing message does not trigger this reset.

The writer keeps configured entries in cockpit order when `abs(value) > f32(0.00001)`. For example, inner bytes `01 00 51 00 00 00 80 BF` set only slot 81 to −1. Names identify instrument inputs and do not imply physical units or needle angles. Shared sources below apply to ordinary sampling. Replay looks up each index independently.

RPM remainder uses `n = trunc(x)` and `r = n − 1000 × trunc(n / 1000)` with truncation toward zero. For example, −1234.5 gives −234.

## 0–59

|Index|Native key|Ordinary sampling|
|---:|---|---|
|0|`speed`|—|
|1|`speed_01`|—|
|2|`speed_02`|—|
|3|`speed1`|—|
|4|`speed2`|—|
|5|`speed3`|—|
|6|`speed4`|—|
|7|`speed5`|—|
|8|`speed6`|—|
|9|`speed7`|—|
|10|`speed8`|—|
|11|`speed9`|—|
|12|`speed_slider`|Initial zero|
|13|`pedals`|—|
|14|`pedals0`|—|
|15|`pedals1`|—|
|16|`pedals2`|—|
|17|`pedals3`|—|
|18|`pedals4`|—|
|19|`pedals5`|—|
|20|`pedals6`|—|
|21|`pedals7`|—|
|22|`pedals8`|—|
|23|`stick_elevator`|—|
|24|`stick_elevator1`|—|
|25|`stick_elevator2`|—|
|26|`stick_elevator3`|—|
|27|`stick_elevator4`|—|
|28|`stick_elevator5`|—|
|29|`stick_elevator6`|—|
|30|`stick_elevator7`|—|
|31|`stick_ailerons`|—|
|32|`stick_ailerons1`|—|
|33|`stick_ailerons2`|—|
|34|`stick_ailerons3`|—|
|35|`stick_ailerons4`|—|
|36|`stick_ailerons5`|—|
|37|`stick_ailerons6`|—|
|38|`stick_ailerons7`|—|
|39|`vario`|—|
|40|`altitude_hour`|—|
|41|`altitude_min`|—|
|42|`altitude_10k`|—|
|43|`altitude1_hour`|—|
|44|`altitude1_min`|—|
|45|`altitude1_10k`|—|
|46|`radio_altitude`|—|
|47|`radio_altitude_hour`|Initial zero|
|48|`radio_altitude_min`|Initial zero|
|49|`radio_altitude1`|Initial zero|
|50|`radio_altitude1_hour`|Initial zero|
|51|`radio_altitude1_min`|Initial zero|
|52|`aviahorizon_roll`|—|
|53|`aviahorizon_pitch`|—|
|54|`aviahorizon_roll1`|—|
|55|`aviahorizon_pitch1`|—|
|56|`aviahorizon_roll2`|—|
|57|`aviahorizon_pitch2`|—|
|58|`bank`|—|
|59|`bank1`|—|

## 60–119

|Index|Native key|Ordinary sampling|
|---:|---|---|
|60|`bank2`|—|
|61|`turn`|—|
|62|`turn1`|—|
|63|`turn2`|—|
|64|`compass`|—|
|65|`compass1`|—|
|66|`compass2`|—|
|67|`compass3`|—|
|68|`compass4`|—|
|69|`clock_hour`|—|
|70|`clock1_hour`|—|
|71|`clock_min`|—|
|72|`clock1_min`|—|
|73|`clock_sec`|—|
|74|`clock1_sec`|—|
|75|`manifold_pressure`|—|
|76|`manifold_pressure1`|—|
|77|`manifold_pressure2`|—|
|78|`manifold_pressure3`|—|
|79|`manifold_pressure4`|—|
|80|`manifold_pressure5`|—|
|81|`rpm`|—|
|82|`rpm1`|—|
|83|`rpm2`|—|
|84|`rpm3`|—|
|85|`rpm4`|—|
|86|`rpm5`|—|
|87|`rpm_min`|RPM remainder from 81|
|88|`rpm1_min`|RPM remainder from 82|
|89|`rpm2_min`|RPM remainder from 83|
|90|`rpm3_min`|RPM remainder from 84|
|91|`rpm4_min`|RPM remainder from 85|
|92|`rpm5_min`|RPM remainder from 86|
|93|`rpm_hour`|Same source as 81|
|94|`rpm1_hour`|Same source as 82|
|95|`rpm2_hour`|Same source as 83|
|96|`rpm3_hour`|Same source as 84|
|97|`rpm4_hour`|Same source as 85|
|98|`rpm5_hour`|Same source as 86|
|99|`prop_rpm`|—|
|100|`prop_rpm1`|—|
|101|`prop_rpm2`|—|
|102|`prop_rpm3`|—|
|103|`prop_rpm4`|—|
|104|`prop_rpm5`|—|
|105|`prop_rpm_min`|RPM remainder from 99|
|106|`prop_rpm1_min`|RPM remainder from 100|
|107|`prop_rpm2_min`|RPM remainder from 101|
|108|`prop_rpm3_min`|RPM remainder from 102|
|109|`prop_rpm4_min`|RPM remainder from 103|
|110|`prop_rpm5_min`|RPM remainder from 104|
|111|`prop_rpm_hour`|Same source as 99|
|112|`prop_rpm1_hour`|Same source as 100|
|113|`prop_rpm2_hour`|Same source as 101|
|114|`prop_rpm3_hour`|Same source as 102|
|115|`prop_rpm4_hour`|Same source as 103|
|116|`prop_rpm5_hour`|Same source as 104|
|117|`engine_mode_military_lamp`|—|
|118|`engine_mode_military_lamp1`|—|
|119|`engine_mode_military_lamp2`|—|

## 120–179

|Index|Native key|Ordinary sampling|
|---:|---|---|
|120|`engine_mode_military_lamp3`|—|
|121|`engine_mode_military_lamp4`|—|
|122|`engine_mode_military_lamp5`|—|
|123|`engine_mode_wep_lamp`|—|
|124|`engine_mode_wep_lamp1`|—|
|125|`engine_mode_wep_lamp2`|—|
|126|`engine_mode_wep_lamp3`|—|
|127|`engine_mode_wep_lamp4`|—|
|128|`engine_mode_wep_lamp5`|—|
|129|`oil_pressure`|—|
|130|`oil_pressure1`|—|
|131|`oil_pressure2`|—|
|132|`oil_pressure3`|—|
|133|`oil_pressure4`|—|
|134|`oil_pressure5`|—|
|135|`oil_temperature`|—|
|136|`oil_temperature1`|—|
|137|`oil_temperature2`|—|
|138|`oil_temperature3`|—|
|139|`oil_temperature4`|—|
|140|`oil_temperature5`|—|
|141|`water_temperature`|—|
|142|`water_temperature1`|—|
|143|`water_temperature2`|—|
|144|`water_temperature3`|—|
|145|`water_temperature4`|—|
|146|`water_temperature5`|—|
|147|`water_temperature_hour`|—|
|148|`water_temperature1_hour`|—|
|149|`water_temperature2_hour`|—|
|150|`water_temperature3_hour`|—|
|151|`water_temperature4_hour`|—|
|152|`water_temperature5_hour`|—|
|153|`water_temperature_min`|—|
|154|`water_temperature1_min`|—|
|155|`water_temperature2_min`|—|
|156|`water_temperature3_min`|—|
|157|`water_temperature4_min`|—|
|158|`water_temperature5_min`|—|
|159|`head_temperature`|—|
|160|`head_temperature1`|—|
|161|`head_temperature2`|—|
|162|`head_temperature3`|—|
|163|`head_temperature4`|—|
|164|`head_temperature5`|—|
|165|`mixture`|—|
|166|`mixture1`|—|
|167|`mixture2`|—|
|168|`mixture3`|—|
|169|`mixture4`|—|
|170|`mixture5`|—|
|171|`mixture_0`|—|
|172|`mixture_1`|—|
|173|`mixture_2`|—|
|174|`mixture1_0`|—|
|175|`mixture1_1`|—|
|176|`mixture1_2`|—|
|177|`mixture2_0`|—|
|178|`mixture2_1`|—|
|179|`mixture2_2`|—|

## 180–239

|Index|Native key|Ordinary sampling|
|---:|---|---|
|180|`mixture3_0`|—|
|181|`mixture3_1`|—|
|182|`mixture3_2`|—|
|183|`mixture4_0`|—|
|184|`mixture4_1`|—|
|185|`mixture4_2`|—|
|186|`mixture5_0`|—|
|187|`mixture5_1`|—|
|188|`mixture5_2`|—|
|189|`carb_temperature`|—|
|190|`carb_temperature1`|—|
|191|`carb_temperature2`|—|
|192|`carb_temperature3`|—|
|193|`carb_temperature4`|—|
|194|`carb_temperature5`|—|
|195|`fuel`|—|
|196|`fuel1`|—|
|197|`fuel2`|Initial zero|
|198|`fuel_pressure`|—|
|199|`fuel_pressure1`|—|
|200|`fuel_pressure2`|—|
|201|`fuel_pressure3`|—|
|202|`fuel_pressure4`|—|
|203|`fuel_pressure5`|—|
|204|`fuel_consume`|—|
|205|`fuel_consume1`|—|
|206|`fuel_consume2`|—|
|207|`fuel_consume3`|—|
|208|`fuel_consume4`|—|
|209|`fuel_consume5`|—|
|210|`fuel_consume_hour`|—|
|211|`fuel_consume1_hour`|—|
|212|`fuel_consume2_hour`|—|
|213|`fuel_consume3_hour`|—|
|214|`fuel_consume4_hour`|—|
|215|`fuel_consume5_hour`|—|
|216|`fuel_consume_min`|—|
|217|`fuel_consume1_min`|—|
|218|`fuel_consume2_min`|—|
|219|`fuel_consume3_min`|—|
|220|`fuel_consume4_min`|—|
|221|`fuel_consume5_min`|—|
|222|`oxygen`|Initial zero|
|223|`airbrake_lever`|—|
|224|`airbrake_indicator`|—|
|225|`gears`|—|
|226|`gears1`|—|
|227|`gears2`|—|
|228|`gear_lamp_down`|—|
|229|`gear_lamp_up`|—|
|230|`gear_lamp_off`|—|
|231|`flaps`|—|
|232|`flaps1`|—|
|233|`flaps2`|—|
|234|`flaps_position_retracted`|—|
|235|`flaps_position_takeoff`|—|
|236|`flaps_position_landing`|—|
|237|`wing_sweep_lever`|—|
|238|`wing_sweep_lever1`|Initial zero|
|239|`trimmer`|—|

## 240–299

|Index|Native key|Ordinary sampling|
|---:|---|---|
|240|`throttle`|—|
|241|`throttle1`|—|
|242|`throttle2`|—|
|243|`throttle3`|—|
|244|`throttle4`|—|
|245|`throttle5`|—|
|246|`throttle_0`|—|
|247|`throttle_1`|—|
|248|`throttle_2`|—|
|249|`throttle1_0`|—|
|250|`throttle1_1`|—|
|251|`throttle1_2`|—|
|252|`throttle2_0`|—|
|253|`throttle2_1`|—|
|254|`throttle2_2`|—|
|255|`throttle3_0`|—|
|256|`throttle3_1`|—|
|257|`throttle3_2`|—|
|258|`throttle4_0`|—|
|259|`throttle4_1`|—|
|260|`throttle4_2`|—|
|261|`throttle5_0`|—|
|262|`throttle5_1`|—|
|263|`throttle5_2`|—|
|264|`nozzle_pressure`|—|
|265|`nozzle_pressure1`|—|
|266|`nozzle_pressure2`|—|
|267|`nozzle_pressure3`|—|
|268|`nozzle_pressure4`|—|
|269|`nozzle_pressure5`|—|
|270|`vtol_lever`|—|
|271|`nozzle_angle`|—|
|272|`weapon1`|—|
|273|`weapon2`|—|
|274|`weapon3`|—|
|275|`weapon4`|—|
|276|`prop_pitch`|—|
|277|`prop_pitch1`|—|
|278|`prop_pitch2`|—|
|279|`prop_pitch3`|—|
|280|`prop_pitch4`|—|
|281|`prop_pitch5`|—|
|282|`prop_pitch_0`|—|
|283|`prop_pitch_1`|—|
|284|`prop_pitch_2`|—|
|285|`prop_pitch1_0`|—|
|286|`prop_pitch1_1`|—|
|287|`prop_pitch1_2`|—|
|288|`prop_pitch2_0`|—|
|289|`prop_pitch2_1`|—|
|290|`prop_pitch2_2`|—|
|291|`prop_pitch3_0`|—|
|292|`prop_pitch3_1`|—|
|293|`prop_pitch3_2`|—|
|294|`prop_pitch4_0`|—|
|295|`prop_pitch4_1`|—|
|296|`prop_pitch4_2`|—|
|297|`prop_pitch5_0`|—|
|298|`prop_pitch5_1`|—|
|299|`prop_pitch5_2`|—|

## 300–359

|Index|Native key|Ordinary sampling|
|---:|---|---|
|300|`supercharger`|—|
|301|`supercharger1`|—|
|302|`supercharger2`|—|
|303|`supercharger1_0`|—|
|304|`supercharger1_1`|—|
|305|`supercharger1_2`|—|
|306|`supercharger2_0`|—|
|307|`supercharger2_1`|—|
|308|`supercharger2_2`|—|
|309|`supercharger3_0`|—|
|310|`supercharger3_1`|—|
|311|`supercharger3_2`|—|
|312|`supercharger4_0`|—|
|313|`supercharger4_1`|—|
|314|`supercharger4_2`|—|
|315|`supercharger5_0`|—|
|316|`supercharger5_1`|—|
|317|`supercharger5_2`|—|
|318|`prop_pitch_hour`|—|
|319|`prop_pitch_hour1`|—|
|320|`prop_pitch_hour2`|—|
|321|`prop_pitch_hour3`|—|
|322|`prop_pitch_hour4`|—|
|323|`prop_pitch_hour5`|—|
|324|`prop_pitch_min`|—|
|325|`prop_pitch_min1`|—|
|326|`prop_pitch_min2`|—|
|327|`prop_pitch_min3`|—|
|328|`prop_pitch_min4`|—|
|329|`prop_pitch_min5`|—|
|330|`ammo_counter1`|i32 → f32|
|331|`ammo_counter2`|i32 → f32|
|332|`ammo_counter3`|i32 → f32|
|333|`ammo_counter4`|i32 → f32|
|334|`ammo_counter5`|i32 → f32|
|335|`ammo_counter6`|i32 → f32|
|336|`ammo_counter7`|i32 → f32|
|337|`ammo_counter8`|i32 → f32|
|338|`ammo_counter9`|i32 → f32|
|339|`ammo_counter10`|i32 → f32|
|340|`ammo_counter11`|i32 → f32|
|341|`ammo_counter12`|i32 → f32|
|342|`ammo_counter13`|i32 → f32|
|343|`ammo_counter14`|i32 → f32|
|344|`ammo_counter15`|i32 → f32|
|345|`ammo_counter16`|i32 → f32|
|346|`ammo_counter1_lamp`|i32 → f32, same source as 330|
|347|`ammo_counter2_lamp`|i32 → f32, same source as 331|
|348|`ammo_counter3_lamp`|i32 → f32, same source as 332|
|349|`ammo_counter4_lamp`|i32 → f32, same source as 333|
|350|`ammo_counter5_lamp`|i32 → f32, same source as 334|
|351|`ammo_counter6_lamp`|i32 → f32, same source as 335|
|352|`ammo_counter7_lamp`|i32 → f32, same source as 336|
|353|`ammo_counter8_lamp`|i32 → f32, same source as 337|
|354|`ammo_counter9_lamp`|i32 → f32, same source as 338|
|355|`ammo_counter10_lamp`|i32 → f32, same source as 339|
|356|`ammo_counter11_lamp`|i32 → f32, same source as 340|
|357|`ammo_counter12_lamp`|i32 → f32, same source as 341|
|358|`ammo_counter13_lamp`|i32 → f32, same source as 342|
|359|`ammo_counter14_lamp`|i32 → f32, same source as 343|

## 360–419

|Index|Native key|Ordinary sampling|
|---:|---|---|
|360|`ammo_counter15_lamp`|i32 → f32, same source as 344|
|361|`ammo_counter16_lamp`|i32 → f32, same source as 345|
|362|`weapon_lock_lamp1`|—|
|363|`weapon_lock_lamp2`|—|
|364|`weapon_lock_lamp3`|—|
|365|`wing_sweep_indicator`|—|
|366|`wing_sweep_indicator1`|—|
|367|`wing_sweep_indicator2`|—|
|368|`wing_sweep_indicator3`|—|
|369|`flaps_indicator`|—|
|370|`flaps_indicator1`|—|
|371|`flaps_indicator2`|—|
|372|`gears_indicator`|—|
|373|`gears_indicator1`|—|
|374|`gears_indicator2`|—|
|375|`gear_l_indicator`|—|
|376|`gear_r_indicator`|—|
|377|`gear_c_indicator`|—|
|378|`trimmer_indicator`|—|
|379|`radiator`|—|
|380|`radiator_lever`|—|
|381|`radiator_lever1`|—|
|382|`radiator_lever2`|—|
|383|`radiator_lever3`|—|
|384|`radiator_lever4`|—|
|385|`radiator_lever5`|—|
|386|`radiator_lever1_1`|—|
|387|`radiator_lever1_2`|—|
|388|`radiator_lever1_3`|—|
|389|`radiator_lever1_4`|—|
|390|`radiator_lever2_1`|—|
|391|`radiator_lever2_2`|—|
|392|`radiator_lever2_3`|—|
|393|`radiator_lever2_4`|—|
|394|`radiator_lever3_1`|—|
|395|`radiator_lever3_2`|—|
|396|`radiator_lever3_3`|—|
|397|`radiator_lever3_4`|—|
|398|`radiator_lever4_1`|—|
|399|`radiator_lever4_2`|—|
|400|`radiator_lever4_3`|—|
|401|`radiator_lever4_4`|—|
|402|`radiator_lever5_1`|—|
|403|`radiator_lever5_2`|—|
|404|`radiator_lever5_3`|—|
|405|`radiator_lever5_4`|—|
|406|`radiator_lever6_1`|—|
|407|`radiator_lever6_2`|—|
|408|`radiator_lever6_3`|—|
|409|`radiator_lever6_4`|—|
|410|`radiator_indicator`|—|
|411|`radiator_indicator1`|—|
|412|`radiator_indicator2`|—|
|413|`radiator_indicator3`|—|
|414|`radiator_indicator4`|—|
|415|`radiator_indicator5`|—|
|416|`oil_radiator`|—|
|417|`oil_radiator_lever`|—|
|418|`oil_radiator_lever1`|—|
|419|`oil_radiator_lever2`|—|

## 420–479

|Index|Native key|Ordinary sampling|
|---:|---|---|
|420|`oil_radiator_lever3`|—|
|421|`oil_radiator_lever4`|—|
|422|`oil_radiator_lever5`|—|
|423|`oil_radiator_lever1_1`|—|
|424|`oil_radiator_lever1_2`|—|
|425|`oil_radiator_lever1_3`|—|
|426|`oil_radiator_lever1_4`|—|
|427|`oil_radiator_lever2_1`|—|
|428|`oil_radiator_lever2_2`|—|
|429|`oil_radiator_lever2_3`|—|
|430|`oil_radiator_lever2_4`|—|
|431|`oil_radiator_lever3_1`|—|
|432|`oil_radiator_lever3_2`|—|
|433|`oil_radiator_lever3_3`|—|
|434|`oil_radiator_lever3_4`|—|
|435|`oil_radiator_lever4_1`|—|
|436|`oil_radiator_lever4_2`|—|
|437|`oil_radiator_lever4_3`|—|
|438|`oil_radiator_lever4_4`|—|
|439|`oil_radiator_lever5_1`|—|
|440|`oil_radiator_lever5_2`|—|
|441|`oil_radiator_lever5_3`|—|
|442|`oil_radiator_lever5_4`|—|
|443|`oil_radiator_lever6_1`|—|
|444|`oil_radiator_lever6_2`|—|
|445|`oil_radiator_lever6_3`|—|
|446|`oil_radiator_lever6_4`|—|
|447|`oil_radiator_indicator`|—|
|448|`oil_radiator_indicator1`|—|
|449|`oil_radiator_indicator2`|—|
|450|`oil_radiator_indicator3`|—|
|451|`oil_radiator_indicator4`|—|
|452|`oil_radiator_indicator5`|—|
|453|`mach`|—|
|454|`mach_hour`|—|
|455|`mach_min`|—|
|456|`mach_sec`|—|
|457|`mach1`|—|
|458|`mach1_hour`|—|
|459|`mach1_min`|—|
|460|`mach1_sec`|—|
|461|`mach_slider`|Initial zero|
|462|`tas`|—|
|463|`vne`|—|
|464|`rpm_turbocharger`|—|
|465|`rpm_turbocharger1`|—|
|466|`rpm_turbocharger2`|—|
|467|`rpm_turbocharger3`|—|
|468|`rpm_turbocharger4`|—|
|469|`rpm_turbocharger5`|—|
|470|`rpm_turbocharger_hour`|—|
|471|`rpm_turbocharger1_hour`|—|
|472|`rpm_turbocharger2_hour`|—|
|473|`rpm_turbocharger3_hour`|—|
|474|`rpm_turbocharger4_hour`|—|
|475|`rpm_turbocharger5_hour`|—|
|476|`rpm_turbocharger_min`|—|
|477|`rpm_turbocharger1_min`|—|
|478|`rpm_turbocharger2_min`|—|
|479|`rpm_turbocharger3_min`|—|

## 480–521

|Index|Native key|Ordinary sampling|
|---:|---|---|
|480|`rpm_turbocharger4_min`|—|
|481|`rpm_turbocharger5_min`|—|
|482|`g_meter`|—|
|483|`g_meter_min`|—|
|484|`g_meter_max`|—|
|485|`aoa`|—|
|486|`aoa_indexer1`|Same source as 485|
|487|`aoa_indexer2`|Same source as 485|
|488|`aoa_indexer3`|Same source as 485|
|489|`aoa_indexer4`|Same source as 485|
|490|`blister1`|—|
|491|`blister2`|Same source as 490|
|492|`blister3`|Same source as 490|
|493|`blister4`|Same source as 490|
|494|`blister5`|Same source as 490|
|495|`blister6`|Same source as 490|
|496|`blister7`|Same source as 490|
|497|`blister8`|Same source as 490|
|498|`blister9`|Same source as 490|
|499|`blister10`|Same source as 490|
|500|`blister11`|Same source as 490|
|501|`blister12`|Same source as 490|
|502|`blister13`|Same source as 490|
|503|`blister14`|Same source as 490|
|504|`blister15`|Same source as 490|
|505|`blister16`|Same source as 490|
|506|`cockpit_blister1`|Same source as 490|
|507|`cockpit_blister2`|Same source as 490|
|508|`cockpit_blister3`|Same source as 490|
|509|`cockpit_blister4`|Same source as 490|
|510|`cockpit_blister5`|Same source as 490|
|511|`cockpit_blister6`|Same source as 490|
|512|`cockpit_blister7`|Same source as 490|
|513|`cockpit_blister8`|Same source as 490|
|514|`cockpit_blister9`|Same source as 490|
|515|`cockpit_blister10`|Same source as 490|
|516|`cockpit_blister11`|Same source as 490|
|517|`cockpit_blister12`|Same source as 490|
|518|`cockpit_blister13`|Same source as 490|
|519|`cockpit_blister14`|Same source as 490|
|520|`cockpit_blister15`|Same source as 490|
|521|`cockpit_blister16`|Same source as 490|
