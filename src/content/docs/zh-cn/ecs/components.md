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
| `0x175F954E` | `aps__timeToReady` | `tank` | `ecs::FloatList` |
| `0x302A80C9` | 未知 | `tank` | `bool` |
| `0xA697C5DC` | 未知 | `tank` | `ecs::EidList` |
| `0x34BD8C00` | 未知 | `tank` | `ecs::Int16List` |

**反例。** `0x22` 中出现过首索引合法、`RendInstDesc` 值却未读完的块，应保留未解码状态。`EidList` 仅说明元素是实体引用。单凭这些字段，传感器归属和业务触发条件仍为 **unknown**。

## 出处

WTACRP Wiki · ECS-Messages · ECS-Control。DagorEngine · `Connection::readReplicationPacket`、`Object::deserializeComps`、`read_component_index`。War Thunder Datamine · `factory_equip.blkx`（储备字段）、`factory_tank.blkx`（生成点）。
