---
title: ECS 复制组件
---
类型 6 · `ecs.control.0x22` 与 `ecs.control.0x23`。已记录版本的块结构为 **verified**，名称匹配为 **observed**。版本变更后重新核对模板及类型。

## 读取更新

1. 从控制字节起算。`0x22` 从 `+5` 读原文，`0x23` 从同处解 LZ4 块。正文先读 16 位序号。
2. 实体存在位为零时结束。为一时读服务器 EID 和 ULEB128 字节数 `n`。检查 `end = currentBit + 8*n` 是否在父流内。
3. 块内每个值前的存在位为一，随后是 ULEB128 服务器组件索引。按活动 EID 的[模板](../templates/)核对索引，按类型读值。循环至零位结束，允许不足八位的填充。
4. 从 `end` 直接读下一实体标志，保持当前位偏移。同一块可更新多个组件。读值失败时记录异常并跳至已验证的块尾。外层长度越界时停止解析该流。

## 名称查表

下表标识属于 `ecs.component`。按原拼写的 UTF-8 字节计算 FNV-1a，初值 `2166136261`，逐字节先异或再乘 `16777619`，取低 32 位，与记录的定义比对。服务器索引用于在本局查找该定义。

| 哈希 | 候选名 | 模板 | 类型 |
| --- | --- | --- | --- |
| `0x9EAD41DB` | `equip_storage__repairTimer` | `fortification` | `float` |
| `0x477495E4` | `equip_storage__current` | `fortification` | `float` |
| `0x1AD73F9A` | `equip_storage__relHp` | `fortification` | `float` |
| `0xCC4034FA` | `tank_factory__spawnPoints` | `fortification` | `float` |
| `0x96B0BD40` | `ri_extra__riSyncDesc` | `ammo_box_primary` | `rendinst::RendInstDesc` |
| `0x302A80C9` | `nuclear_escalation_awacs__isActive` | `nuclear_escalation_awacs` | `bool` |
| `0xA697C5DC` | `nuclear_escalation_awacs__detectedUnits` | `nuclear_escalation_awacs` | `ecs::EidList` |
| `0x43F23139` | `aps__rearmState` | `unit_aps` | `int` |
| `0x07477738` | `aps__timeToRearm` | `unit_aps` | `float` |
| `0x893DE59E` | `aps__shotCountRemain` | `unit_aps` | `ecs::IntList` |
| `0x175F954E` | `aps__timeToReady` | `unit_aps` | `ecs::FloatList` |
| `0x34BD8C00` | `aps__demandAngles` | `unit_aps` | `ecs::Int16List` |
| `0x67AA31B4` | `aps__engaged` | `unit_aps` | `ecs::BoolList` |

以上雷达与主动防护字段在 101421 的构造模板中同时匹配名称哈希与类型哈希。复核方法见[配置与回放对照](../../datamine/)。

## 核战地面远程雷达的飞机列表

完整收件模板为 `tank+unit_death_substract_team_tickets+nuclear_escalation_awacs`。其中 `awacs` 是任务模板后缀。构造组件 `unit__className` 标明地面雷达型号，分别为 `tankModels/ussr_ai_aew_radar_55j6` (55J6) / `tankModels/us_ai_aew_radar_tps_59` (TPS-59)。按包序为每个收件实体的生命周期维护独立状态。

- `0x302A80C9` 读一位。常见相邻更新间隔为 1 到 0 约 30 秒，0 到 1 约 60 秒。存在同值重复写入，不能用固定周期推算缺失状态。
- `0xA697C5DC` 先读压缩元素数，再逐一读取服务器 EID，保留代际。长度为零表示本次列表为空。已解析的成员均指向存续的 aircraft。移出列表的飞机仍可存续，应单独处理销毁消息。
- 空列表和非空列表写入时，最近一次布尔更新均为 1。将查询时刻平移约 30 秒后，可核对的窗口落在 0 状态。这支持按活动阶段解释列表更新。单目标锁定、阵营筛选和具体触发机制仍待核。

## 主动防护模板

在 `tank+unit_aps+player_unit` 中，`aps__demandAngles` 读取压缩计数和有符号 16 位元素。角度单位、缩放和通道顺序待核。`aps__engaged` 在模板中声明为布尔列表，逐项对应关系待核。剩余弹数对应另一字段 `aps__shotCountRemain`。

**同步描述符。** 对 `ammo_box_primary` 的 `0x96B0BD40` 调用组件专用读取器。连续读取两个压缩整数，第二个非零时再读一个。已核验实例消费 64 位，随后验证组件终止位和块尾。该位数仅适用于已观察的编码。

## 声明标记与复制列表

在模板声明中，`_tags` 与 `_replicated` 描述的是两件事。`_tags` 是加载期过滤。没有 `_tags` 的声明始终加载。带 `_tags` 的声明只有在所列标签全部出现在读取该配置的构建当前标签集中时才加载。服务器构建的标签集包含 `server`，普通客户端不包含，因此 `_tags: server` 标记的是由服务端加载的声明。分组或组件自身声明的 `_tags` 会替换从上层继承的值。

`_replicated` 是复制列表，不是标签。它列出参与复制的组件，读取路径与 `_tags` 相互独立。布尔标记 `_replicate: true` 是第三种标记，作用范围不同，不能与 `_replicated` 列表混写。一个模板可以同时带服务端标签与复制列表，两种标记也可以各自单独出现。构建复制列表时，被标签过滤跳过的组件不会进入该列表。

以上只说明声明层：某个构建会加载哪些声明，以及列表列出了哪些名称。某个组件未出现在某份回放中，不能据此断定它从不发送。运行时行为、继承合并后的最终声明以及具体记录仍需分别核对。
