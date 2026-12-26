---
title: ECS 消息类
---
类型 6 · `ecs.control.0x20`（原文）或 `ecs.control.0x21`（LZ4）。从 `+1` 读收件服务器 EID，再保留完整原始头字节。`0x21` 仅解压头后的数据。按版本、方向、[收件模板](../templates/)和原始头查找 `ecs.class`。

## 已核验边界与观测含义

解压后以原始头为 `+0`，长度含头，标量按小端读。表内适用范围的结构为 **verified**，原生类名为 **hypothesis**。

| 收件模板 | 原始头 | 布局 |
| --- | --- | --- |
| 多种 | `0x12`、`0x18`、`0x22`、`0x5A`、`0x6A`、`0x82` | `+1` 起为嵌套位流。单位 `0x82` 子流首字段为 `eventType`，符合 `DasEventMsg`。 |
| `bomb` | `0x14`、`0x30` | 保留五字节前缀，位流从 `+6` 开始。 |
| `tank` | `0xA0`、`0xA6` | 7 B · `+1 u32` 部件键，`+5 u16` 状态值（候选别名 `hpFixed`）。 |
| `tank` | `0xAA`、`0xAC` | 9 B · `+1 u32` 部件键，`+5 f32` 相对恢复量。 |
| `tank` | `0x88` | 14 B · 工具数、延时、剩余时间及维修限制位。 |
| `tank` | `0x8E` | 33 B · 部件、起火参数、候选来源和位置。 |
| `msg_sink` | `0xAA`、`0xA6` | `02` 或 `03` 是载荷首字节。套用坦克部件布局会误读该分支。 |

读 ULEB128 有效位数 `n`，按字节对齐后取 `ceil(n/8)` 字节。子流限读 `n` 位，高位先读。复核末尾及内部字段，因为起点错移一字节也可能恰好到尾。控制码位置的 `0x22` 表示[复制](../components/)。

## 类表边界

Dagor 按方向将名称的 FNV-1 哈希按无符号值排序，以表索引编号。内层脚本事件使用 FNV-1a。六位编号加奇偶位和补位、七位编号加奇偶位均符合观测，确切位宽为 **unknown**。奇偶位取编号置位数模二。

引擎可在表一致时发送 `u16 0xFFFF`，或发送 `u16 count`、`count × u32` 哈希及 `u16 incomingCnt`。孤立的 `FF FF` 或单个命中哈希不足以识别回放中的同步过程。

## 出处

WTACRP Wiki · ECS-Messages · ECS-Events · Part-Damage-and-Repair · Weapon-States. DagorEngine `dagor_2026_08_01` · `network.cpp` 446–468, 614–651 · `message.cpp` 64–202, 253–349 · `dasEventES.cpp.inl` 27–31, 247–302.
