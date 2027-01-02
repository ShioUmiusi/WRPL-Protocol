---
title: MPI 消息与关键字段
---

[查询 MPI 静态类型目录与读写函数对](./catalog/)

顶层 **类型 4** 消息按小端读取。从包体起点读对象引用首字 `u16`。若低 11 位为 `0x7FF` 且首字不等于 `0xFFFF`，继续读 ULEB128 扩展。随后读消息编号 `u16`，下文以十六进制表示。**+0** 从编号之后起算。类型 6 单独分派。

带掩码位宽表的布局在 `+0` 存表的相对偏移（`u16`），在 `+2` 存 ULEB128 掩码。按从低到高的顺序读取置位字段，`#n` 表示位号 n。字段末端向上取整到字节后应恰好到达表首。反射载荷采用下文单独定义的内层布局，其中 `+2` 是 `u16` 计数，并非 ULEB128 掩码。

## 证据与范围

**†** 表示功能审计已采纳，索引仍列为推测。**‡** 表示索引已有功能关联，审计仍待核。消息名称和个别字段的含义仍可能是推测。

## 战斗与战报

| 编号 | 功能与字段 |
| --- | --- |
| `F058` | 击毁战报。#2 为带 `u8` 字节长度的载具串，可为空。#3（受击方）和 #4（击毁方）分别与 `0x7FF` 按位与得到 UID，结果为 `0x7FF` 表示无对象。#10、#12 可能分别为使用和被毁的武器。 |
| `F056` / `F157` | 暴击 / 严重毁伤。依次为受击方 UID（`+3 u16`）、角色待核的 `u32`（+5）、载具串字节数 N（+9）、N 字节串、攻击方 UID（`u16`）。F056 末尾为 `is_fire` 和 `unitType`，各一字节。F157 末尾仅有 `unitType`。 |
| `D0FE` / `F0C2` | 前者为命中回放，可交叉核对双方型号、弹种和实例键。后者为带双方空间参考的命中记录。 |
| `F0E9` / `F133` | 命中效果 / 爆炸通知。用完整实体编号（EID）关联武器状态。 |
| `F078` † | 奖励或连续战果。对象为 `0x5802` 时，按 `+7 u8` 的长度读取后续标识串（如 `hidden_kill`），另存尾部字节。 |

`F09A` 传递[损伤模型部件增量](./members/#f09a)。按[内层有符号位长](../framing/)区分原文与 LZ4。仅凭时序无法判定耐久变化、锁定或发射。

## 单位与武器

- `F073` 与 `F074` 共用地面单位运动读取器，仅凭编号无法判断回放来源。`F0DB` 批量同步武器位置，按完整 EID 关联弹体。
- `F01B` † 的两个 u8 分别为 trigger 和打包值 q。触发组为 `q >> 4`，请求的弹药组为 `q & 15`。请求不能证明切换已经完成。按实体和武器组关联 `F01C` 停火事件，重复通知不能用于计发数。
- `F0B1` 单发事件。三个 u8 依次是单位武器槽、弹带索引 `beltIdx` 和计数器相位 q。先检查槽范围、武器存在性和类型，再要求 `beltIdx < beltCount`。对所选弹带，设旧计数为无符号 16 位 C，周期参数为有符号整数 L。计算 `d = q - C % max(1,L)`。d 非零时写入 `(C + d) & 65535`。例如 C=5、L=3、q=1 时得到 4。接收路径不再对 q 取余。
- `F04B` ‡ 正文为空，与单位死亡关联，实体销毁需另行跟踪。

## 后勤

`D046` 表示装填。+3、+5 的两个 `u16` 暂称组和索引。一条 `F054` 补给通知前可有多条装填事件，弹药数量待核。

按完整对象引用和包序配对 `F075` †（空正文，起点）与 `F077` †（终点）。终点动作码（`+3 u8`）的位 0、1、2 依次选择空正文通知 `F033` 维修、`F054` 补给、`F0F9` 加油。结束前还会追加一条 `F033`，动作码为零时也如此，单凭该条无法确认维修完成。

## 任务

- `F0C3` 为开局参数。读取候选秒值（`+3 f64`）、N（`+11 u8`），随后为压缩位长 `32 × N` 和 `4 × N` 字节数据。局内可重复。`F05D` 为空正文结算阶段通知，可缺失，淡出和胜负待核。
- `F028` 执行触发动作。依次读带 `u8` 长度的 ASCII 动作名、以压缩字节数开头的参数块、以压缩位数开头的 `u16` 数组。按动作名选择参数布局。
- `F0DF` 同步天气与天光，含 `sunDir`、`wind`、`serverTime` 等键，单位待核。`F0EC` 通过 `name` 和 `action` 指定提示及显示或隐藏操作（`show` / `hide`）。

## 回放与复制

- `D039` 携带延迟复制对象构造数据，跑道标记分支可读模型和方向。`D043` 依次记录旋转四元数、位置偏移、投影尺度、镜头局部偏移和瞄准方向，随后是状态位和实体引用。
- `D04A` † 对象 `0x5803` 的[座舱参数快照](./cockpit/)。 `+2 u16 N, +4 N × (u16 index, f32 value)`.
- 对象 `0x5802` 的 `F02D` 首字节为压缩标志。零值后直接读反射批次；已核对值 1 跳过两个 ULEB128 后用 Zstandard 解压。其他值未定。`F0AA` 直接进入批次；已见批次含一条记录，但不把条数固定为一。批首先读条数 `u16`，每条先读不含自身的字节长度 `u16`，再从对象引用开始读记录。槽位记录是其中一种。

### D043 镜头参数与实体引用

客户端 2.63.0.50 的写入器在 +2 写入 `FE 01`，即 ULEB128 掩码 0xFE。下表从消息编号之后计位，字段之间不补齐。下方按 2.63.0.54 的镜头更新路径解释各项。

| 字段 | 起始位 | 位宽 | 内容 |
|---|---:|---:|---|
| #1 | 32 | 128 | 相机旋转四元数 q，顺序 x、y、z、w |
| #2 | 160 | 96 | 沿世界轴表示的相机位置偏移 P |
| #3 | 256 | 32 | 无量纲投影尺度 s |
| #4 | 288 | 96 | 镜头局部偏移 L，取值受镜头模式影响 |
| #5 | 384 | 96 | 瞄准方向 D，或分支回退值 |
| #6 | 480 | 1 | 独立镜头状态位，确切模式未定 |
| #7 | 481 | 16、24 或 32 | 压缩 ECS 实体引用 |

D043 #1 与 #5 分别对应[头盔指定](../fm/designation/)的两种可能输入。比较镜头前向和瞄准方向时需核对同一操作者与同一次更新。两者都不能无条件替代 v7。

**无论 #6 取何值，都要从第 481 位读取 #7。** 先按位流顺序取两个八位组，以小端组合为 W。下表按顺序匹配，追加的八位组和小端字也从当前位游标读取。

| 条件 | EID 解码 |
|---|---|
| `W & 1` 非零 | `((W >> 2) << 10) \| ((W >> 1) & 1)` |
| 否则 `W & 2` 非零 | `((W >> 2) << 10) \| (2 + read_u8())` |
| 其余 | 令 `V = W + 65536 * read_u16le()`，取 `(((V >> 2) & 0xfffff) << 10) \| (V >> 22)`，按无符号计算 |

零 EID 表示无效引用，此时 #6 仍可为 1。非零引用可关联火箭或炸弹等实体，不能据此认定它是瞄准目标。字段末端向上取整后，位宽表偏移应分别为 63、64、65 字节。32 位分支有当前读写代码依据，尚未在已核对的 D043 中观察到。

**版本限制**　101163、101196、101201、101233 的 #7 存在与上述 EID 标签不符的字段。请先核对版本和实际宽度。遇到不符时保留原始位，不解析实体。

#### 从 D043 恢复镜头

[Python 计算示例](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d043.py) 使用已解码的五项。各分量均为小端 f32。字段名为字典描述。以下为直接重建或平滑终点，逐帧画面还取决于镜头模式和历史状态。

```text
X = (2(x²+w²)−1, 2(xy+zw), 2(xz−yw))
Y = (2(xy−zw), 2(y²+w²)−1, 2(yz+xw))
Z = (2(xz+yw), 2(yz−xw), 2(z²+w²)−1)
E = R + P
V = (dot(X,W−E), dot(Y,W−E), dot(Z,W−E))
FOV_deg = 2 atan(1/s) × 180/π
D = (cos(a)cos(b), sin(b), −sin(a)cos(b))
```

**旋转与视图**　X、Y、Z 按相机到世界矩阵的列排列，Z 为前向。令 W 为世界点，V 是对单位四元数的刚体逆变换结果。矩阵路径遇到全零四元数时用单位阵。q 与 −q 表示相同旋转。

**参考点**　发送端从镜头世界位置减去所选参考点 R。默认分支使用载具位置 U。另一分支在两条带时间的位置之间计算 R。接收端有独立参考点时先计算 P+R−U，输出时再加 U。没有独立参考点时直接用 P+U。未解析的引用须保留，不能靠空间距离选择实体。特定路径会平滑偏移和尺度，例如 s′=s₀+t(s−s₀)。

**投影**　s 为正时，s=1 对应 90°，s=2 对应约 53.13°。针孔模型中该轴的归一化投影为 s·分量/深度，要求深度为正。这是由视场角推导的单轴关系。视口宽高、主轴选择、裁剪和最终像素坐标仍需额外参数。

**局部偏移**　第 4 项有独立存储。镜头可直接提供此向量。回退路径取载具基矩阵 B、镜头内部位置 C 和修正向量 F。模式 18、19 使用 B⁻¹(C+F−U)，其他已检查分支使用 B⁻¹(C+F)。发送前还可选择备用局部向量。C、F 来自镜头内部，不能只用第 2 项换算第 4 项。重建 E 时不要重复叠加 L。

**瞄准角**　a、b 是内部偏航和俯仰输入，单位为弧度，采用显示符号转换前的值。启用角度路径或所检类型码为 3、5 时按上式计算，否则取 (1,0,0)。该值也可能是实际方向。D 可以偏离 Z，单独不能确定锁定对象。

**缺省与门限**　此发送路径在镜头状态字节为 0 时跳过提交。状态不等于 1 时准备 q=(0,0,0,1)、P=(1,1,1)、L=(0,0,0) 及清零的标志和引用。后续门限仍须通过。s 单独读取，没有由本路径保证的固定值。读取器跳过未置位字段时保留目标成员原值。回放端还检查缓存就绪状态和对象版本。

### `F02D`、`F0AA`、`D136` 的反射内层载荷

2.63.0.54 的 [D136 和 D137 记录边界](./members/#d136)单列。下述历史样本只覆盖 D136 的压缩分支。

三类的反射记录共用同一种字段序列布局。`F0AA` 直接进入批次。`F02D` 的标志为 0 时直接进入批次，已核对值 1 走压缩封装；其他标志值未定，不能擅自归入压缩或未压缩分支。压缩封装依次读压缩字节数和解压字节数的两个 ULEB128，随后是 Zstandard 帧，解压结果才是批次。101431 序列中的 `D136` 已核对首字节为 1，随后同样读取两个长度并解压；其他首字节值未定。批次以 `u16` 条数开头，每条以 `u16` 字节长度开头（长度不含自身），随后是对象引用和本节所述内层载荷。

记录边界与对象身份是两组独立约束。批次恰含声明条数的记录，每条恰消耗其声明的字节长度，游标最终必须到达批次载荷末尾；记录截断、越界或末尾仍有未消耗字节都不构成合法批次。单条记录的批次可以合法存在，条数不固定为一。

扩展对象引用由索引和代际共同确定，短引用使用独立命名空间。只匹配索引不够，代际不同的记录即使载荷逐字节相同，也不能合并为同一实体。完整引用可在销毁后再次分配，因此必须结合包序才对应具体生命周期。应按构造与销毁事件划分时段，把每条观测绑定到当时存活的那一段；同一引用对应的不同时段属于不同实体身份。无法解析的引用保持未归属，内容相同也不能把它倒推到某个实体。字段位宽或数值大量重复，不能越过这些身份规则，也不能据此认定某个字段索引具有固定含义。

内层载荷从字节零起布局如下。位流在每个字节内按高位到低位读取。位宽属于每条记录，并不永久属于某个索引，甚至不属于某个实体的整个生命周期：同一存活时段内，同一索引也可在不同记录中使用不同位宽。

- 字节 0–1 为宽度表偏移 `off`（`u16` 小端），字节 2–3 为 `cnt`（`u16` 小端）。字段数 `n = cnt & 0xFFF`，每个索引项的位宽 `b = cnt >>> 12`。合法记录须有 `0 < n < 255`、`b > 0`、`off >= 4` 且 `off` 不超过载荷长度，索引区起点不得早于第 32 位。
- 宽度表从字节边界 `off` 开始，直到载荷末位。各项按位连续排列，先读 3 位码：`1→1`、`2→8`、`3→16`、`4→32`、`5→64`、`6→96`、`7→128`（单位为位）；码 `0` 后再读一个 ULEB128，值即自定义位宽。读完 `n` 项后向上取整到字节，必须恰好等于载荷字节长度。
- 索引区长 `M = ceil(b × n / 8)` 字节，位于字节区间 `[off - M, off)`，紧邻宽度表之前，因此索引区起点也是字节边界。第 `i` 项占 `b` 位，依次对应宽度表第 `i` 项。每个索引按至多 8 位一组读取：组内先读到的位是该组高位，各组结果依次按 `2^(8j)` 累加，因此先读的组是低位。
- 字段数据从字节 4、即第 32 位开始，按宽度表依次占用所列位数，不逐字段对齐到字节边界；字段数据之后到索引区起点之间为填充位，须满足 `32 + Σwidth ≤ 8 × (off - M)`。64 位字段只要求完整保留 64 个原始比特，读取或比较时不得经仅 53 位精确整数范围的浮点值而丢失低位；其数值类型与语义待核。索引区末尾不足一字节的未用位，以及上述填充位，在已核对记录中观测为零；现有证据不足以把它定为强制零值约束，不能仅因非零就判非法，应保留并另行核对。

三类均按上述 `off`、`cnt`、宽度表、索引区和数据区共同校验。索引给出字段编号及其值的位置，但仅凭编号集合或值出现变化的频率不能确定该集合表示存在、刷新还是增量。

### F02D 与 F0AA 的属性选择

在 2.63.0.54 的共用单记录路径中，写入器沿对象的属性链表依次检查描述符。令 f 为属性标志，I 和 E 为包含及排除掩码。两个掩码各有自己的全匹配开关。

```python
def matches(f, mask, require_all):
    return mask != 0 and ((f & mask) == mask if require_all else bool(f & mask))

def selected(f, I, E, all_i, all_e):
    return (not (f & 2) and not matches(f, E, all_e)
            and (I == 0 or matches(f, I, all_i)))
```

已追踪的共用入口取 I = 1、E = 0 并开启写后清除。因此只有待同步位 0 置位且跳过位 1 清除的属性参与。标志 1 入选，标志 3 跳过。没有入选项时该对象不写记录。清除模式下，每次字段回调结束就清除该描述符的位 0。扫描所有描述符后，若没有残留的位 0，再清除对象标志 0x10。跳过项也能保留待同步状态。关闭清除模式时不执行这些清除操作。写后清除不表示对端已确认。

索引来自描述符的编号字节，保留链表顺序。不要排序。索引位宽为 `max(1, max(indices).bit_length())`。每个值的位宽等于对应回调后、前的位游标之差。按索引与位宽表的相同序位配对。筛选标志不作为独立掩码写入正文。缺项表示这条记录没有给出新值，不能据此把旧值清零。字段名称仍依赖对象类型和属性注册。

**版本边界**　[Python 批次读取器](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py) 的 `read_reflection_batch(batch, version)` 接收已经解除封装的批次，返回原始引用字、扩展字节和字段记录。在已核对的 101279、101286 样本中，当引用字不等于 0xFFFF 且位 0x0400 置位时，继续读取至首个最高位为零的字节。示例支持的其他版本在引用字不等于 0xFFFF 且低 11 位全为 1 时读取扩展。旧版本规则仅验证了长度边界，扩展值的身份含义未定。不要跨版本自动尝试多种偏移。

### 按对象查反射属性

[双语页面共用的属性索引](/WRPL-Protocol/mpi-reflection.json) 来自 2.63.0.54。先确定对象引用、生命周期和版本，再查编号。短引用均用十六进制表示。表中的分组标题是用途说明，只有 MPlayer 在此标为原生类名。已核对的短引用构造为 `(0x7000 | player_id) & 0xffff`。70xx 表示按单字节玩家槽号查找的范围，引用前缀本身不能证明对象身份。脚本中 `ownedByPlr` 指向玩家实体，可从其 `base_player_id` 取玩家号。不能直接拿实体编号或账号代替玩家号。

表中 raw 数字表示按小端读取的原始位数，业务符号另判。f32 是小端单精度，bool1 是一位布尔值。block720 是 90 字节整体，不能把整个 uid 块解释成一个 64 位账号。custom 仅确认了注册名称，继续保留原始位串。dummy 前缀也可能对应多字段序列化回调。旧版编号可能移动，101345 及更早版本不套用此表。101356 的玩家 #27 保留原始 32 位。其他历史版本也需要逐字段检查。

**接收与更新**　按对象描述符逐个查找编号。未知编号消耗声明位宽，后续字段仍可继续处理。命中项临时置 0x80，调用读回调后核对实际消耗。回调返回零时记录诊断，从当时的游标再前进声明位宽并继续。回调成功但消耗位宽不符才进入对象读取失败分支，不能假定已写字段自动回滚。成功且 0x80 仍置位时标记 0x04，收尾清除这两位。赋值通知路径中，对象或描述符设置 0x02 时不新增待同步项。重复置位不重复入队。通知回调另受标志控制。

**玩家字段**　#9 team 读 8 位后交给队伍设置函数。该函数比较旧值，发生变化才通知并写回。#17 brokenSlots 和 #20 ownedSlots 也可由 B0B7 更新，分别表示损坏与拥有的槽位掩码。第 i 位的状态为 `(mask >> i) & 1`，i 从 0 开始。两种更新来源必须按包序处理。

**#32 stateRefl**　写端取 `u16((aux << 8) | state)`，低字节是状态，高字节是附加值。读端另有本地状态检查。进入普通更新分支后，低字节未变就不应用高字节。若低字节改变，首次更新（初始化位 0x2000 未置位）将附加值置零，以后才应用高字节。更新设置初始化位并调用状态变更处理。高字节的具体业务含义未定。描述符参数 8 不代表这里的线上长度。

**unitRef**　#27、#34–37、#46 的当前回调编码单位引用。先按线上顺序组成小端整数 x。若最低位为 1，读 16 位，索引为 x >> 2，代际为 (x >> 1) & 1。若低两位为 2，读 24 位，索引为 (x >> 2) & 0x3fff，代际为 (x >> 16) + 2。否则读 32 位，索引为 (x >> 2) & 0xfffff，代际为 x >> 22。使用 `decode_reflected_unit_ref(field.bits)`。该编码只适用于内部字段，外层反射对象引用有自己的格式。

| 短引用与用途 | 编号 | 原生属性 | 编码 |
|---|---:|---|---|
| 70xx · MPlayer 玩家 | 2 | `uid` | block720 |
| 70xx · MPlayer 玩家 | 3 | `invitedNickName` | custom |
| 70xx · MPlayer 玩家 | 4 | `nickLocKey` | custom |
| 70xx · MPlayer 玩家 | 5 | `clanTag` | custom |
| 70xx · MPlayer 玩家 | 6 | `title` | custom |
| 70xx · MPlayer 玩家 | 7 | `publicFlags` | raw32 |
| 70xx · MPlayer 玩家 | 8 | `decals` | custom |
| 70xx · MPlayer 玩家 | 9 | `team` | team8 |
| 70xx · MPlayer 玩家 | 10 | `countryId` | raw8 |
| 70xx · MPlayer 玩家 | 11 | `memberId` | raw16 |
| 70xx · MPlayer 玩家 | 12 | `customState` | custom |
| 70xx · MPlayer 玩家 | 13 | `score` | raw16 |
| 70xx · MPlayer 玩家 | 14 | `dummyForSupportPlanes` | custom |
| 70xx · MPlayer 玩家 | 15 | `dummyForCrewUnitsList` | custom |
| 70xx · MPlayer 玩家 | 16 | `disabledByMatchingSlots` | raw32 |
| 70xx · MPlayer 玩家 | 17 | `brokenSlots` | raw32 |
| 70xx · MPlayer 玩家 | 18 | `wasReadySlots` | raw32 |
| 70xx · MPlayer 玩家 | 19 | `spareAircraftInSlots` | raw32 |
| 70xx · MPlayer 玩家 | 20 | `ownedSlots` | raw32 |
| 70xx · MPlayer 玩家 | 21 | `classinessMark` | raw8 |
| 70xx · MPlayer 玩家 | 22 | `timeToRespawn` | f32 |
| 70xx · MPlayer 玩家 | 23 | `timeToRespawnInCoop` | f32 |
| 70xx · MPlayer 玩家 | 24 | `forcedRespawn` | bool1 |
| 70xx · MPlayer 玩家 | 25 | `timeToKick` | f32 |
| 70xx · MPlayer 玩家 | 26 | `guiState` | raw8 |
| 70xx · MPlayer 玩家 | 27 | `spectatedModel` | unitRef |
| 70xx · MPlayer 玩家 | 28 | `dummyForCountUsedSlots` | custom |
| 70xx · MPlayer 玩家 | 29 | `dummyForSpawnCosts` | custom |
| 70xx · MPlayer 玩家 | 30 | `dummyForSpawnDelayTimes` | custom |
| 70xx · MPlayer 玩家 | 31 | `dummyForKillStreaksProgress` | custom |
| 70xx · MPlayer 玩家 | 32 | `stateRefl` | state16 |
| 70xx · MPlayer 玩家 | 33 | `squadScore` | raw32 |
| 70xx · MPlayer 玩家 | 34 | `ownedUnitRef` | unitRef |
| 70xx · MPlayer 玩家 | 35 | `controlledUnitRef` | unitRef |
| 70xx · MPlayer 玩家 | 36 | `supportUnitRef` | unitRef |
| 70xx · MPlayer 玩家 | 37 | `wreckedPartShipUnitRef` | unitRef |
| 70xx · MPlayer 玩家 | 38 | `dummyForRoundScore` | custom |
| 70xx · MPlayer 玩家 | 39 | `dummyForPlayerStat` | custom |
| 70xx · MPlayer 玩家 | 40 | `dummyForFootballStat` | custom |
| 70xx · MPlayer 玩家 | 41 | `realNick` | custom |
| 70xx · MPlayer 玩家 | 42 | `squadronId` | raw32 |
| 70xx · MPlayer 玩家 | 43 | `forceLockTarget` | custom |
| 70xx · MPlayer 玩家 | 44 | `cachedIsAutoSquad` | bool1 |
| 70xx · MPlayer 玩家 | 45 | `nickFrame` | custom |
| 70xx · MPlayer 玩家 | 46 | `missionSupportUnitRef` | unitRef |
| 70xx · MPlayer 玩家 | 47 | `missionSupportUnitEnabled` | bool1 |
| 70xx · MPlayer 玩家 | 48 | `rageTokens` | raw16 |
| 70xx · MPlayer 玩家 | 50 | `numFreeSpareUsed` | raw32 |
| 70xx · MPlayer 玩家 | 51 | `spawnScoreOverflow` | raw32 |
| 5801 · 重生与倒计时 | 2 | `timeToStayInRespawn` | f32 |
| 5801 · 重生与倒计时 | 3 | `countDownTimer` | f32 |
| 5801 · 重生与倒计时 | 4 | `state` | raw8 |
| 5801 · 重生与倒计时 | 5 | `defaultTeam` | raw8 |
| 5804 · 战局与环境 | 2 | `lastSuperArtilleryTime` | f32 |
| 5804 · 战局与环境 | 3 | `battleAreaChangeTime` | f32 |
| 5804 · 战局与环境 | 4 | `battleAreaChangeToId` | raw32 |
| 5804 · 战局与环境 | 5 | `useCustomSuperArtillery` | bool1 |
| 5804 · 战局与环境 | 6 | `timeLeft` | raw16 |
| 5804 · 战局与环境 | 7 | `dummyForBombingEvent` | custom |
| 5804 · 战局与环境 | 8 | `customState` | custom |
| 5804 · 战局与环境 | 9 | `forcedMapCellsAir` | raw8 |
| 5804 · 战局与环境 | 10 | `forcedMapCellsGround` | raw8 |
| 5804 · 战局与环境 | 11 | `dummyForUnlimitedControlEvent` | custom |
| 5804 · 战局与环境 | 12 | `waterWindStrengthClamp` | custom |
| 5804 · 战局与环境 | 13 | `weatherEffectsDummyVar` | custom |
| 5804 · 战局与环境 | 14 | `dummyForExitZonesSettings` | custom |
| 5804 · 战局与环境 | 15 | `dummyForMapTimers` | custom |
| 5804 · 战局与环境 | 16 | `totalDomTeam` | raw8 |
| 5804 · 战局与环境 | 17 | `totalDomTime` | raw16 |
| 5804 · 战局与环境 | 18 | `totalDomMult` | raw8 |
| 7800–7802 · 队伍计分 | 2 | `score` | raw16 |
| 7800–7802 · 队伍计分 | 3 | `tickets` | raw16 |
| 7800–7802 · 队伍计分 | 4 | `orderCooldownTotal` | raw32 |
| 7800–7802 · 队伍计分 | 5 | `orderCooldownLeft` | raw32 |
| 7800–7802 · 队伍计分 | 6 | `spawnScore` | f32 |
| 7800–7802 · 队伍计分 | 7 | `roundScore` | f32 |
| 5805 · 竞速 | 2 | `dummyVarForEnabledRanges` | custom |
| 5805 · 竞速 | 3 | `dummyVarForPenaltyTime` | custom |
| 5805 · 竞速 | 4 | `raceRefTime` | f32 |
| 5808 · 队伍评级 | 2 | `teamAvgEloRatings` | custom |

## 读取单条反射记录

`examples/python/reflection.py` 提供仅依赖标准库的 Python 参考读取器，合成测试位于 `examples/python/test_reflection.py`。在 `examples/python` 目录运行：

```sh
python -m unittest test_reflection
```

- `read_reflection_fields(record) -> str` 接收 `bytes`、`bytearray` 或 `memoryview`，内容为已剥离对象引用的单条内层记录。返回按宽度表顺序拼接的字段数据位串。
- `read_reflection_record(record)` 返回同一位串，并给出索引、位宽、精确无符号整数、索引尾位、数据填充位和位偏移。`iter_fields(record)` 逐项产生字段。
- 结构不合法时抛出带稳定错误码 `code` 的 `ReflectionFormatError`。

下面的合成记录已剥离对象引用，仅含一个位于索引 4 的 8 位字段，原始值为 `0xA5`：

```python
from reflection import iter_fields, read_reflection_fields, read_reflection_record

# 合成剥离记录：一个位于索引 4 的 8 位字段，原始值 0xA5。
record = bytes.fromhex("06 00 01 30 A5 80 40")
parsed = read_reflection_record(record)
print(read_reflection_fields(record))  # 10100101
print(parsed.widths, parsed.indices)  # (8,) (4,)
print([(field.index, field.width, field.value) for field in iter_fields(record)])  # [(4, 8, 165)]
```

使用时注意以下边界：

- 调用读取器前，先解析批次、记录长度、对象引用和压缩封装。读取器不解析身份、生命周期、压缩或字段语义。
- 每个字节内按高位到低位读取。字段与宽度表项均不按字节对齐。每个索引项按至多八位一组拼接，先读到的组是低位组。
- 直接保留字段位。64 位字段不得经过仅有 53 位精确整数范围的浮点值。
- 非零数据填充位和未用的索引尾位会保留下来供另行核对，仅凭其非零不能判记录非法。
- 索引和数值属于结构数据。位宽或数值重复不能证明存在、刷新、增量，也不能确定某个字段编号的固定含义。
