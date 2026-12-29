---
title: 配置与回放对照
---

以下配置来自 Datamine `2.63.0.47`，提交 `3acfb7c4`。回放头版本号独立记录。本文中的飞机与潜艇数据属于游戏配置，等待对应版本的回放验证。

## 从回放找到配置

激光导引头增益的用法见[字段计算与算例](../reconstruction/calculations/)。

| 回放键 | 匹配方法 | 复核条件 |
| --- | --- | --- |
| 构造组件 `unit__className` | 按基础模板选目录，再匹配完整型号 | 文件唯一，保留国家与改型后缀 |
| ECS 组件定义的两个 u32 | 对组件原名和运行时类型名分别计算 FNV-1a 32 位 | 两个哈希和所属模板同时匹配 |
| 脚本事件的 `eventType` | 对事件声明名计算 FNV-1a 32 位 | 校验方向、嵌套位长、字段顺序和终点 |

在已有回放中，`aircraft` 的型号可在 `gamedata/flightmodels/` 查找，`tankModels/` 和 `ships/` 前缀分别对应 `gamedata/units/tankmodels/` 和 `gamedata/units/ships/`。追加 `.blkx`，大小写归一后遇到重名保留歧义。

例如 `nuclear_escalation_awacs__detectedUnits` 与 `ecs::EidList` 分别得到 `0xA697C5DC` 和 `0x5A0BA408`。回放模板、复制值与新版脚本中的清空操作相符。详见[雷达列表](../systems/radar/)和[组件表](../ecs/components/)。

## 隐身飞机 · 配置待验

机体配置中的 `radarCrossSectionAspectMultFront`、`Side`、`Rear` 按方向提供倍率。表中把完整键名的相同前缀省略。挂载项中的 `rcs` 另按挂载位置保存。

| 型号键 | Front | Side | Rear |
|---|---:|---:|---:|
| `f_35a` | 0.006923 | 0.01384 | 0.069 |
| `j_35` | 0.006 | 0.012 | 0.06 |

复盘时按实际构造型号与挂载匹配。倍率是静态配置。要判断某时刻是否被探测，需要独立的传感器或探测列表证据。倍率合成、舱门影响和实际探测距离待核。

## 潜艇 · 配置待验

配置中同时出现 `isSubmarine = true` 与 `type = typeSubmarine`。三列对应 `submergedDepth`、`periscopeDepth` 和 `maxSubmarineControlDepth` 的原值。

| 型号键 | 潜航深度参数 | 潜望深度 | 操控深度上限 |
|---|---:|---:|---:|
| `germ_sub_type_7` | 1.2 | 7.0 | 150.0 |
| `germ_sub_type_7b` | 1.5 | 8.0 | 200.0 |
| `germ_sub_type_7c_41` | 1.6 | 9.0 | 250.0 |
| `germ_sub_type_9c_40` | 1.2 | 9.0 | 200.0 |
| `us_sub_cachalot` | 2.8 | 12.0 | 100.0 |
| `us_sub_dolphin` | 3.5 | 10.0 | 100.0 |
| `us_sub_plunger` | 3.0 | 9.0 | 100.0 |
| `us_sub_porpoise` | 3.5 | 11.0 | 100.0 |

这些型号的 `haveActiveSonar` 为 false，`haveEchoVision` 为 true。德系与美系配置分别关联 GHG 和 JT 水听器。水听器、声呐告警、主动发射与接触列表应分别核验。

## 新回放核验顺序

先按构造记录确认基础模板和型号，再跟踪完整 EID 的活动区间。保留每次位置的时间与参考系。对照水面基准、艇体原点和姿态后，再将深度时间线与潜望镜、压载或声学状态变化比对。事件类头随版本变化，见[类头对照](../versions/)。

## 火炮参数的版本迁移

从 Datamine `2.62.0.35` 起，`custom_gun_properties` 模板使用 `custom_gun_properties__groups:array`。旧版的 `custom_gun_properties__tiggerGroupNo`（保留原拼写）按整数列表选组，新版每项用 `triggerGroup` 名称选择一组。

旧组件名去掉 `custom_gun_properties__` 前缀后，以下五个参数仍在组内读取。任务脚本对缺省值使用 `-1`。

- `aimMinDist`、`aimMaxDist`
- `attackMaxDist`、`attackMinHeight`、`attackMaxHeight`

同一任务可按组设置不同参数。迁移旧数据时把共享参数应用到所选各组，保留原始组编号。新数组名的候选哈希为 `0xF34BDCFB`，回放中的复制方式待核。
