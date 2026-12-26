---
title: 部件毁伤、维修与起火
---

## 部件状态与恢复

按局确认类头组合 `A0/AA` 或 `A6/AC`，仅用于收件模板首段为 `tank` 的实体。解压后从原始类头算起，长度含头，多字节字段小端。`msg_sink` 的 `AA/A6` 另有布局。外层可直接分派，缺少 `82` 内层哈希不能排除事件。

|头|字节|偏移与字段|
|---|---|---|
|`A0/A6`|7|`+1 u32 packedPartId`, `+5 u16 hpFixed`|
|`AA/AC`|9|`+1 u32 packedPartId`, `+5 f32 hp`|
|`88`|14|`+1 i32 toolkitCount`, `+5 f32 delayToRepair`, `+9 f32 remainingRepiarTime`, `+13 bit 1 repairWithoutModsOnly`|
|`8E`|33|起火字段见下文|

按局、完整收件 EID、生命周期及原始部件键分组，同毫秒保留全部包序。低、高半各为 `u16`，暂对应 `partId/globalId`。低半可为 266，截为字节会丢信息。七字节值支持剩余耐久解释，可显示 `raw / 65535`，保留原值，缺测记未知。该布局容不下完整 `EventUnitDamage` 的前后 HP 和来源。

对跨毫秒相邻状态，只取严格位于两时刻之间的最后一条同键九字节恢复记录。其布局符合 `EventDamagePartRestored`，部分恢复和完成维修都可触发。用 `ceil(65535 × hp)` 作比较上界，精确取整未定。后值可能更低，恢复后也可能没有净上升。无记录的上升不能补造维修事件。

`88` 末字节只读首位，其余为填充。保留声明拼写及负计时。正值可按经过秒数核对整车倒计时，负值无法定位完成时刻，整车计时无法给出单件恢复量。

## 起火、灭火与过热

`8E` 从 `+1 u32` 读打包键，保留 `+5` 两个未知字节。`+7 i32` 为火灾参数号，`+11 i32` 为效果候选。保留 `+15 u16` 原始来源短号，`+17 u32` 弹体候选键拆为 `key >>> 10` 和 `key & 1023`（索引与代次）。`+21` 三个 `f32` 的坐标系未定。

在同收件实体 ±60 ms 内按打包键和参数号匹配火灾列表。核对已构造武器键和来源低 11 位，再查窗口内武器销毁及同键、同原始短号的 `F133`。保留歧义，单凭时间无法归因。

以下 `82` 事件从小端类型值 `u32` 起算。

- `0x589C510A` · `EventFireSystemNetSync` 先读 `isBurning:bool`，紧接未对齐变长计数，单位为 `i32` 元素。每三项为打包键、参数号、附着效果号（允许 −1）。空表也可燃烧，以开关为准。
- `0xCC8B46CA` · `EventExtinguishSystemNetSync` 在 +4、+8、+12 依次读乘员忙碌、灭火剩余、下次可用等待时间（`f32`），+16 读剩余数量 `i32`。保留负值。
- `0xC3125684` · `EventEngineOverheatDamage` 只读 `start:bool`。散热器归零可触发开始，同车 ±60 ms 内多个归零键无法唯一定位。重生、整车维修或散热器恢复都可触发停止。

## 近爆视觉点

`82` 内 `0xB99F9703`（`EventProximityVisualDamageNetSync`）在 +4 读局部爆点 `3 × f32`，+16 读属性号 `projectilePropsId:u32`，不能当弹体 EID。+20 读无符号变长有效位数并对齐，子流为 `directionsCount:i32` 后接 N 组 `partId:i16` 和 `pos:3 × f32`，校验 `32 + 112N` 位。

用事件时收件单位姿态将两点都按位置变换（含平移），方向取 `normalize(P − E)`。重合时方向未定义，缺姿态则保留局部点。按单位部件表查 id，保留重复和顺序。视觉点可打乱截断，按 globalId 的限制不能套在线上 id，无法据此重建完整穿透路径或伤害量。

## 出处

WTACRP Wiki · Part-Damage-and-Repair · ECS-Events · Damage-and-Ammo · `dm_events.das` 5–9 · `repair_system_events.das` 24–30 · `fire_system.das` 181–218, 282–296 · `tank_engine.das` 99–173
