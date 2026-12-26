---
title: ECS 实体模板
---
类型 6 · `ecs.control.0x24`、`ecs.control.0x25`、`ecs.control.0x26`。已记录布局的记录边界为 **verified**。每局开始清空模板编号表、服务器组件索引表和活动 EID 表。

## 构造顺序

| 字段 | 读取规则 |
| --- | --- |
| 正文 | 从控制码的 `+1` 开始，`0x24` 读原文，`0x25` 解 LZ4 块。 |
| 条数 | 每个正文开头读一次 `u8 + 1`。 |
| 记录 | 读[服务器 EID](../../entities/) 和 ULEB128 字节长度，先验证块尾。 |
| 模板 | 块首先读 ULEB128 编号。首次出现再读名称、小端 `u16` 组件数和对应数量的组件条目。 |
| 条目 | 读 ULEB128 服务器索引。仅新索引再读两个原始 `u32`，按原顺序保存。 |

新模板可以引用已登记的组件索引，此时多读两个字会使下一项错位。已知模板直接复用整张列表。即使组件值解析失败，也要核对下一条记录从声明的块尾开始。保留创建事件，将残缺定义标为待解。

遇到 `0x26`，从 `+1` 读 `u8 + 1`，从 `+2` 依次读服务器 EID。按包序关闭匹配的 `(index, generation)`，保留历史条目以回查前序。三字节 EID 的代际为 `第三字节 + 2`。

## 模板使用场景（observed）

- **带 `player_unit` 的 `aircraft`、`tank`** — 在前序链中保留 `dummy_plane` 占位对象。`unit__changedFromEid` 指向的前序可能已销毁，也可能仍活动，需核对构造顺序和归属。
- **`sync_player`** — 通过 `ownedByPlr` 回查该模板。[复制更新](../components/)清空引用时只结束归属区间。另行追踪 `possessedByPlr`。
- **`bomb`、`rocket`** — 已观察到的武器数据依次为变长武器编号、两个服务器 EID、标志字节和 99 字节固定区。首引用可能指向来源。仅凭 `rocket`，制导类型仍为 **unknown**。
- **`msg_sink`** — 按收件模板和原始头选择[消息布局](../classes/)。来源可能是其他实体。

## nuclear_escalation_awacs · 核战地面远程雷达

构造时读取完整模板名，按原始拼写保留 `substract`。

```text
tank+unit_death_substract_team_tickets+nuclear_escalation_awacs
```

同一模板对应两种地面雷达。用构造组件 `unit__className` 区分型号，任务实体名用于核对场景中的具体实例。下表中的星号表示任务名后缀。

| 实际实体 | `unit__className` | 任务实体名模式 |
| --- | --- | --- |
| 55J6 | `tankModels/ussr_ai_aew_radar_55j6` | `t1_longrange_radar_*` |
| TPS-59 | `tankModels/us_ai_aew_radar_tps_59` | `t2_longrange_radar_*` |

[查看雷达活动状态与飞机列表](../components/)
