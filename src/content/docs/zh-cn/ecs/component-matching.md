---
title: ECS 组件匹配
---
ECS 组件定义携带两个原始 32 位值，分别对应字段名与运行时类型名。只有名称哈希、类型哈希和模板成员关系在待核版本中同时成立，声明才得到支持。三层证据应分别核对，相反证据保留为冲突。

## 匹配规则

- 按字段名的原始 UTF-8 拼写计算 FNV-1a 32 位哈希，与第一个原始值比对。另按运行时类型名独立计算 FNV-1a 32 位哈希，与第二个原始值比对。候选字段名命中第一个值只确认名称层。
- 十六进制值按数值比较。运行时类型表可能省略前导零，查表前应把两侧归一到相同宽度。`ecs::Array` 的哈希为 `0f66bd43`，与表中键 `0xf66bd43` 是同一个值。用 `0x0f66bd43` 查不到缩写的 `0xf66bd43` 键，并不能说明类型未知。归一后仍无法解析的哈希才保留为未知，且不得根据字段名猜测类型。
- 模板成员关系要求由名称哈希与类型哈希组成的组件对出现在待核版本已解码的模板签名中。协议表里的模板标签可能是完整收件模板的简写。`nuclear_escalation_awacs` 的完整名称为 `tank+unit_death_substract_team_tickets+nuclear_escalation_awacs`，`unit_aps` 的完整名称为 `tank+unit_aps+player_unit`。
- 模板键是模板名的哈希。名称命中或类型命中都不证明模板成员关系，模板成员关系也不能替代两个哈希的核对。

## 版本

已观察版本为 101404、101421、101431。模板成员关系随版本而定。同一模板名在不同版本中可以声明不同组件集合，同一组件对在不同版本中也可以属于不同模板集合。不得把某个版本的命中或不命中直接沿用到另一版本。某一版本未观察到命中，不取消另一版本的命中。

## 匹配条件同时成立的条目

下列声明在所列版本中同时满足名称哈希、类型哈希和所声明模板的成员关系。

| 字段 | 名称哈希 | 模板 | 运行时类型 | 命中版本 |
| --- | --- | --- | --- | --- |
| `ri_extra__riSyncDesc` | `0x96B0BD40` | `ammo_box_primary` | `rendinst::RendInstDesc` | 101404、101421 |
| `nuclear_escalation_awacs__isActive` | `0x302A80C9` | `nuclear_escalation_awacs` | `bool` | 101421 |
| `nuclear_escalation_awacs__detectedUnits` | `0xA697C5DC` | `nuclear_escalation_awacs` | `ecs::EidList` | 101421 |
| `aps__rearmState` | `0x43F23139` | `unit_aps` | `int` | 101421 |
| `aps__timeToRearm` | `0x07477738` | `unit_aps` | `float` | 101421 |
| `aps__shotCountRemain` | `0x893DE59E` | `unit_aps` | `ecs::IntList` | 101421 |
| `aps__timeToReady` | `0x175F954E` | `unit_aps` | `ecs::FloatList` | 101421 |
| `aps__demandAngles` | `0x34BD8C00` | `unit_aps` | `ecs::Int16List` | 101421 |
| `aps__engaged` | `0x67AA31B4` | `unit_aps` | `ecs::BoolList` | 101421 |

`nuclear_escalation_awacs` 与 `unit_aps` 各行命中上列完整收件模板。`ri_extra__riSyncDesc` 在 101404 与 101421 命中 `ammo_box_primary`。其余条目在 101421 命中。某版本命中不代表在其他版本也具有成员关系。

## 证据冲突

### 模板归属冲突

下列声明把模板写作 `fortification`：

| 字段 | 名称哈希 | 声明模板 | 运行时类型 |
| --- | --- | --- | --- |
| `equip_storage__repairTimer` | `0x9EAD41DB` | `fortification` | `float` |
| `equip_storage__current` | `0x477495E4` | `fortification` | `float` |
| `equip_storage__relHp` | `0x1AD73F9A` | `fortification` | `float` |
| `tank_factory__spawnPoints` | `0xCC4034FA` | `fortification` | `float` |

其声明名称哈希与运行时类型哈希都与 101421 观察到的原始定义一致。但这些组件对未出现在任何已观察版本中名为 `fortification` 的模板已解码签名里。在 101421，它们出现在其他已解码模板签名中；在 101404 与 101431 未观察到。因此，声明归属到 `fortification` 得不到模板签名支持。这应保留为声明与回放签名之间的冲突。不要改写原始定义，不要改标模板，也不要把名称与类型哈希的成功当作模板成员关系的成功。

### 旧新候选集合差异

部分组件对的旧新候选名集合不同，且候选只在一侧出现。仅单侧存在的候选名只确认该侧的名称哈希，不构成跨版本共同声明。应保留两侧候选，并把差异标为证据冲突。两侧候选名都能回算到所在行的名称哈希，因此这里不是名称哈希不一致。

## 反例与限制

- 字段名命中只解释第一个原始值。运行时类型仍须由其自身拼写独立复算第二个值。
- 哈希相等是数值相等。查表键的前导零写法可以制造“类型未解析”的假象；`0f66bd43` 归一后解析为 `ecs::Array`。
- 模板标签不证明模板成员关系。名为 `fortification` 的模板实际存在，但该标签下的组件对并不在其签名中。
- 模板成员关系随版本而定。同一组件对在不同版本可以属于不同模板集合，某版本未观察到命中不能否定另一版本的命中。
- 哈希一致只证明字符串在 FNV-1a 下相同，不证明运行时语义、字段宽度、线上布局或玩法作用。
