---
title: MPI 对象属性与默认值
---

未标版本的词条基于客户端 2.63.0.50。标注 2.63.0.54 的词条补充该版本的业务证据。脚本对照 Datamine 2.63.0.47。按[消息目录](../catalog/)读取字段。构造初始值只描述新对象，缺少消息时不能据此重置已有状态。属性名来自原生注册，消息标题为解释性标签。

2.63.0.54 · stub 只说明通用写入器为空。发送端可能提前写入或移交临时缓冲。共用嵌套流 S 先以无符号 LEB128 写逻辑位长 L，随后对齐到字节边界，读取 `(L + 7) // 8` 字节。内层仅有 L 位有效。

## 2.63.0.54 · 内层读取规则

- **D04A** 读取 u16 计数，最多处理 522 对 (u16 index, f32 value)。仅写入索引 0 至 521，同一索引后写覆盖前写。
- **D146** 读取 u8 flags，依次检查 bit0 和 bit1。每个置位组读取两个 384 位块和三个 u8。每个字节 x 的结果为 `f32(x * (1.0 / 255.0))`。内层有效位数为 `8 + 792 * popcount(flags & 3)`。不能仅凭布局确认 VR 用途。
- **D178** 燃油流以 u8 n 开始，读取 `min(n, 16)` 个 32 位字。字内单位待核。
- **D136 / D137** D136 先读 u8 模式，零直接解析原始流，非零进入压缩分支。D137 直接进入压缩分支。依次读取两个无符号 LEB128 字节数，分别为压缩长度和原长，均须小于 1048576。压缩长度不得超过剩余字节数。Zstandard 输出长度必须与原长相等。D137 解压后以 u16 记录数开始。


## 2.63.0.54 · 字段掩码与 V 字符串

先读小端 u16 表偏移，再按低七位组优先读取无符号掩码。缺位时保留原字段编号。例如 FE 0E 得到 0x77E，F0D7 选择 1 至 6 及 8 至 10，跳过 7。内联单比特标志先取当前字节尚未消费的最高位。

V 编码取 n = max(存储字节数 − 1, 0)，扣除末尾终止符。前缀只编码 n 的低 16 位，共一至三组，前两字节以最高位表示续接。正文按 n 字节写入，不含末尾终止符。一致编码要求 n 不超过 65535。当前位游标未对齐时原位继续读取，与嵌套流 S 的字节对齐规则分开。

## 2.63.0.54 · 复合引用

F015 字段 2、F117 字段 1、F133 字段 1、F13C 字段 1、F14B 字段 6 均依次读取 `ref16` 和 `aux32`。两个名称均为描述性标签，合计 48 位。首项没有解析到对象时仍须保留第二项。

* `0xFFFF` 解析为空引用。其余值按 `group = ref16 >> 11` 和 `index = ref16 & 0x7FF` 拆分。
* 组 0–2 共用一张表，组 9 和 10 各用一张表。此解析器对其他组和越界索引返回空。例如 `0x4803` 对应组 9、索引 3。离线缺少表时应保留原值。
* 重建步骤分别接收解析出的对象和第二个字，后者的业务意义待定。首项读取失败时，原生读取器仍尝试读取 32 位，跳过重建。解码时应标记该字段不完整。

仅凭这套布局还不能判定 F14B 表示什么事件。

## 业务关联

### B001 · 步兵同步环读游标

2.63.0.54 · 消息信封选择同步槽。字段 1 是该槽 256 项环形缓冲区的 u8 读游标。消费路径以 0xff 表示空，初始检查也可跳过 0。不得按布尔值解释。

### B040 · 航空命中统计提交

2.63.0.54 · 发送端操作标签 air_hit_stat。通用写入器为空桩，但提交前已逐节点向缓冲区写入两个 32 位字。下式只描述单条记录。记录数、边界及各分量名称须另行确认。

### B042 · 航空位置统计提交

2.63.0.54 · air_pos_stat 准备成功后提交。源记录步长 20 字节。取偏移 0、4、6 的 u32 a、u16 b、u8 c，写两个 u16 后复制偏移 8 起的 12 字节。每条 128 位。低位丢失且位域可能重叠，不能唯一逆推。

### B060 · 按玩家清除模型同步重试计时

2.63.0.54 · u8 H、u8 T 后读取 H 低六位指定的 u16 项数。H 高两位选择表，已见发送模式 0 和 1。索引有效且记录时间字节匹配才清理。t 为发送端 f32 时间，提升为 f64 运算。 模式 0 与远程飞机数据发送路径共用记录表，模式 1 与地面模型数据发送路径共用另一张表。索引和时间标签匹配时，仅将下次重试门限置为 −1、计数清零，保留记录及时间戳。

### B069 · 单位差分同步的包号确认与重置

2.63.0.54 · 提交前移交临时流。发送索引为 u16，低七位组在前，前两字节各以最高位续接，第三字节最多为 3。随后一位为 1 走清除支，为 0 按配置位宽读取 value，保留旧值最高位并置有效标记。 按记录索引与发送者选择确认状态。此构建初始化 historyBits = 5、indexBits = 13。控制位 1 清除确认状态，0 读取 13 位 confirmedPacketNo。每项紧接下一项，直到流结束。记录索引和确认包号属于不同空间。

### B072 · 中继的预设语音指令

字段共 209 位。#1 来自入站消息信封中的发送者索引，扩展为 32 位。#2 至 #8 依次对应 B088 的 #1 至 #7，标识在转发前经过处理。接收端检查静音状态并使用语音提示资源。

### B085 · 弃机计时器到期通知

2.63.0.54 · 此路径无额外字段。接收端仅在本地标志字节与 4 按位与非零时回发 F050。该关系不足以确定具体玩家操作。 一条发送路径检测由 timeToBailOut 和 timeToBailOutDeviation 重装的计时器从正值减至非正值。F050 另有独立发送路径。

### B088 · 预设语音指令请求

字段共 177 位。#1 为一位标志，#2 为类别 1 至 4，#3 为带标志的指令标识，#4 选择值为 0 至 3，#5 为 16 位对象句柄，空引用写 0xFFFF。#6、#7 各 32 位。接收路径分离 #3 的第 16 位并检查标识范围。详见 B072。

### B08D · 含武器状态的序列批次

2.63.0.54 · 内层前导依次为 320、192、32、8 位及一位标志和条件七位。游标复位重读同一前导。两个 u8 计数分别限制到 64、3，尾块 192 位。标签可提前终止，旧序列或相同序列不会提交。 第一个计数对应 WeaponState 数组。下列规则仅适用于其中一条记录，第二组使用另一套编解码。

### B090 · 按名称更新整数属性

2.63.0.54 · 字段 1 是运行期名称，字段 2 为 u32。接收端按名称查槽，槽有效且通过对象检查后，将字段 2 的算术相反数按 32 位回绕写入属性。名称决定目标，消息号不能指定具体属性。

### B0A2 · 请求重生基地重新同步

无额外载荷。发送路径明确记录请求服务器重新同步重生基地，并设置本地请求标志。未恢复接收端，不能由此认定重同步成功。

### B0A3 · 单位部分物理状态快照

2.63.0.54 · 外层依次为单位版本检查字节 u8、atTick 的 32 位副本、以变长整数标明位长的嵌套流（占用字节数向上取整）。CommonPhysPartialState 公共前缀按小端写入位置 3×f64、姿态四元数 4×f32、速度 3×f64、atTick i32、unitVersion u8，随后是控制时差标志和可选的 7 位差值。已核对的两个接收实现用内层 atTick 做有符号比较，仅在解码成功且 tick 严格递增时更新缓存。按实际位游标继续解析派生数据。

### B0B4 · 客户端模块清单上报

2.63.0.54 · 发送端把消息及其内嵌流交给共用辅助函数，调用模式为 1。模式是函数参数，不能据此添加线上字段。本路径使用新采集的进程模块清单。 此构建的共用发送路径依次写入 32 位摘要、低七位组在前的无符号长度、文本字节和长度为 5 的 win64 字符串。文本长度前缀取低 16 位，正文按原长度写入。动态键和接收端用途待核。

### B0BA · 客户端模块清单基线

2.63.0.54 · 发送端把消息及其内嵌流交给共用辅助函数，调用模式为 0。模式是函数参数，不能据此添加线上字段。本路径使用已准备的模块清单。不能假定与 B0B4 成对出现。 此构建的共用发送路径依次写入 32 位摘要、低七位组在前的无符号长度、文本字节和长度为 5 的 win64 字符串。文本长度前缀取低 16 位，正文按原长度写入。动态键和接收端用途待核。

### B0C6 · 绳索连接对象创建

2.63.0.54 · u16 对象句柄，空值为 0xffff，另有三个 f32。接收端在条件通过后调用与 tank.debug_ropes 共用的创建函数。向量保存在连接对象上。距离由两端变换后的点计算，不能把向量长度直接当作绳长。具体连接用途未定。

### B0F5 · 侦察请求与视向校验

2.63.0.54 · #1 侦察单位引用，#2 候选目标引用，各为 16 位，空引用写 0xFFFF。#3 是三个 f32 组成的视向，发送端的一条路径将单位观察方向归一化。接收端检查侦察能力、计时器、距离和目标状态。收到请求不代表目标已被点亮。

### B13F · 履带式爆破车引爆请求

2.63.0.54 · 空载荷。原生动作 ID_MINE_DETONATION 对应 HUD 的 mine_detonation。发送端和接收端均检查 canMineDetonation 与 unitState ≤ 1。接收端按上下文单位 UID 查表，在条件满足时排入本地事件。报文没有倒计时、坐标或伤害字段，不能单凭请求判定爆炸结果。

### B16B · 方向计算的空间参考点

2.63.0.54 · 字段 1 是三个 f32。接收端先存参考点 P，方向计算使用 Δ = P − 对象位置。字段 2 是独立的 32 位值，接收对象状态位 0x100 置位时保留旧值。未确定该值的引用类型。

### D002 · 步兵成员位置

#1 选择成员，#2 为三轴 f32 位置。对进入清理分支的成员，若有限位置与对象参考点的距离平方大于 10000，则用参考点加成员偏移重建位置。接收赋值本身不执行此修正。

### D006 · 步兵成员相位转换

2.63.0.54 · #1 为成员索引。两状态均按有符号数不大于 11 时，该路径根据旧状态和内部序列更新两个状态槽。具体相位名未定。 2.63.0.54 · u32 索引与 D007 选择同一成员表。旧主状态为 7 或 8 时回调参数为 f32(0.05)，其余可更新状态使用 f32(0.01)。具体动作名未定。

### D007 · 步兵成员槽清理通知

2.63.0.54 · #1 为 u32 成员索引，#2 为一位分支选择。发送路径先清理成员记录的一段状态。接收端按索引选取成员，再按 #2 分支。未将两个值分别命名为死亡或撤离。

### D008 · 步兵成员状态迁移

#1 选择成员，#2 按有符号 32 位输入解释。结果写入两个状态槽。后续清理路径选择状态至少为 12 的成员。例：输入 1 在旧状态 7 得到 7，在旧状态 2 得到 1。枚举名待核。

### D009 · 步兵对象阶段与清理条件

#1 覆盖对象级阶段码。后续清理路径在有符号阶段码至少为 12 时清零包含该码的 20 字节状态区。此条件与 D008 的逐成员筛选分开判断。

### D00A · 步兵成员参考位置

#1 选择成员。#2 为独立于 D002 的三轴 f32 向量。一条生成路径对状态小于 12 的成员逐轴计算输入向量加成员偏移。接收时直接复制，不再叠加偏移。具体用途待核。

### D00B · 步兵成员运动乘数

#1 选择成员。#2 以 f32 原样写入成员状态，单位待核。与 D008 的宽度相同但类型不同。 2.63.0.54 · 第二字段是位置积分使用的运动乘数。第一条发送路径按成员状态选择系数。不能直接标注为米每秒。

### D03F · 过场动画计时状态

2.63.0.54 · 一位。missionStartCutscene 的一条路径将 duration（缺省 10）写入计时状态。showSmartCutscene 和 missionStopCutscene 也修改同一状态。发送端比较计时值与零，状态变化时可发送。接收端用该位覆盖本地标志，另有视角条件。线上不携带时长。

### D041 · 武器槽瞄准参考点与角度缓存控制

2.63.0.54 · #1 为有符号 16 位槽号，#2 为一位标志，#3 为三个 f32 组成的世界坐标参考点 P。有效槽同时保存标志和点，不归一化。已核实的一条发送路径将标志置 1。标志为真时可进入参考点解算，并在同槽缓存更新分支跳过 F052/F070 水平角、俯仰角的重载。P 不提供实体身份，也不保证位于目标中心。

### D044 · 相机控制列表槽同步

2.63.0.54 · FlightCameraControl 路径缓存 32 位列表槽 #1，并设置有效标志。列表就绪且允许同步、当前槽不同时才尝试应用。缓存复位为 −1。具体槽类型仍未确认。

### D045 · 设置本地玩家编号

#1 为本地玩家编号，按有符号 32 位读取。#2 为另一个 32 位伴随值，其业务意义待核。不要把玩家编号直接当作单位标识。

### D048 · 飞机碰撞点特效批次

2.63.0.54 · 低七位组在前的 varuint32 计数，最多五字节。计数须为正且不超过剩余位数整除 192。每条 u32、4 字节间隙、f64、u8、7 字节间隙。接收时 f64 转 f32。间隙不能省略或假定全零。 首字为飞机碰撞点表索引。普通路径按索引匹配已有特效，或由碰撞点局部位置求世界坐标。双精度标量转为单精度后保存在效果槽。末字节参与效果选择。另有暂存路径。不能把记录数当作命中次数。

### D079 · 单位异步切换关联通知

2.63.0.54 · Unit::changeUnitAsyncImpl 的发送路径把单位的 16 位标识零扩展为 32 位 #1，#2 置一。通用构造可将两者初始化为零。未确认接收效果，不将 #2 固定为常量。

### D089 · 贴花列表处理模式

2.63.0.54 · 按掩码读取嵌套流和 u32 模式。处理器接受 0 至 3，其他值返回 4。先移除匹配 decal 的列表项，再根据模式合并或转换数据并重建列表。四种模式的具体名称未定。

### D11B · 连杀奖励规则开关

2.63.0.54 · 字段 1 为一位。接收端直接覆盖任务设置 useKillStreaks。任务加载时该设置还要求 gt_versus 成立。收到消息时不重新计算该条件。空袭警报路径会读取同一标志，另有独立状态和计时检查。

### D171 · 当前选定的锁定目标引用

2.63.0.54 · 一项 u16 对象引用，0xffff 为空。playerLockTarget 的目标选择路径向本机单位复制目标引用，回放记录器检测引用变化。接收时还原对象并按其标识更新选择状态。空引用或零标识清空选择。任务条件 isTargetLocked 将此引用与指定对象比较。该消息不能单独证明雷达跟踪或导引头锁定。

### F010 · 退出任务请求

2.63.0.54 · guiMission 的 leave_mp_session 构造 LeaveMissionClientRequest。无额外业务字段。接收路径另取信封索引。发送不代表离会已完成。

### F015 · 爆炸与损伤效果的条件更新

#1 按 i32 判断，#2 由 16 位选择字与 32 位数据组成。仅 #1 为 0 时才可能申请置位 fullExploded。非负分支在对象标志满足 (flags & 0x18008) == 0x18008 时还可能申请置位 deathEffectDamaged。两者初始为假，均有额外状态检查。 2.63.0.54 的 unitDamage 路径要求 doExplosion 为真，再经单位状态检查才可能发送。该条件不是线上字段。

### F01A · 单发请求的触发组与成员选择

2.63.0.54 · 两项各 32 位。#1 选择武器触发组。#2 按有符号数解释，−1 表示遍历该组，其他值只处理序号匹配的成员。成员仍有各自的状态检查。组内序号不等于全局实体编号，遍历整组也不保证全部开火。

### F02F · 单位重生请求

2.63.0.54 · 掩码字段 1 为 base（重生基地选择值，i8），2 为 onPlayer（依附玩家选择值，i32），3 为 pos（请求位置，三个连续 f32）。发送端有一条路径使用 −1、−1 和零向量。接收端可改用本机已有选择，加载、界面状态及区域校验均可能阻止重生。请求位置不保证等于最终出生位置。

### F031 · 损伤部件状态更新

2.63.0.54 · u32 部件键为零时可回退 body_dm。第二个 u32 参与下游哈希。旧状态在 2 至 15 时跳过。随后两个标志各占一位。第一位选择新状态，第二位独立交给回调。

### F04E · 单位死亡位置

2.63.0.54 · 三个 f32 为死亡回调位置。以第二分量 y 减查询到的地表或水面高度 h。仅当 y − h 大于 10 时才可能触发 F04D 爆炸路径，等于 10 或无序比较均跳过。

### F052 · 武器槽水平角与俯仰角

2.63.0.54 · #1 单位版本，#2 无符号槽号，要求表存在且槽号小于记录数。#3 水平角、#4 俯仰角，均为 i16，单位 1/64 度。调用方另传 0（诊断标签 Amaranth），不占载荷位。接收时缓存两值并将计时器设为 0.5。D041 同槽标志为真时，已核实的更新分支跳过缓存重载。不能据此断定炮管已转到该角度。

### F05B · 相机切换等路径的上下文对象引用

2.63.0.54 · 字段 1 为 u16 句柄 h。playerCameraFollow 可经相机列表切换到达发送点，另有其他入口。接收端在上下文检查后只允许 h < 0x1800，即组 0、1、2。用 h & 0x7FF 索引共用表。0xFFFF 在查表前退出，不能据此清空引用。对象和权限检查决定引用更新，只有其中一条路径还复制时间状态。

### F061 · 起落架相关状态与三个选择位

#1 为单位版本。#2 至 #4 各自选择一对状态槽中的一个置位。满足对象状态门限时，#5 选择 0.0 或 1.0，#6 为真时调用更新函数，否则直接赋值。五位各自独立，不能合成一个枚举。 字段 5 关联起落架状态。飞行控制器在一条路径上清零该控制量并设置事件字节，调用方据此触发 onGearStateChange。字段 2 至 4 选择三对独立槽，尚未证明对应哪三个部件。

### F070 · 武器槽水平角与俯仰角

2.63.0.54 · #1 单位版本，#2 无符号槽号，要求表存在且槽号小于记录数。#3 水平角、#4 俯仰角，均为 i16，单位 1/64 度。调用方另传 1（诊断标签 Daisy），不占载荷位。接收时缓存两值并将计时器设为 0.5。D041 同槽标志为真时，已核实的更新分支跳过缓存重载。不能据此断定炮管已转到该角度。

### F071 · 空中重新装填请求

2.63.0.54 · 无附加字段。发送端明确记录空中装填，机场路径另用 F09E。接收端读取 isLimitedAmmo 并与其他本地条件合并。不能从请求推断完成或弹量。

### F076 · 后勤动作汇总触发

2.63.0.54 · 无附加载荷。单位状态允许且本地模式为 2 时，按本地条件分别发出 F033 维修、F054 补给和 F0F9 加油通知。模式复位后发出 F077 汇总。未通过入口条件时可无响应。

### F077 · 后勤动作组合

2.63.0.54 · 字段 1 为 u8。F076 的处理路径把三项本地动作标记打包。接收端在状态检查后独立检查最低三位，允许组合。高位用途未定。不能据此推断补给数量、动作耗时或每个发送点的触发条件。

### F07E · 航空无线电话音请求

2.63.0.54 · FlightModelWrap__sendSpeakRadio 发出一个 8 位参数。接收端另根据对象状态计算可用条件。未恢复话音编号表。

### F082 · 单位受损效果参数

2.63.0.54 · unitDamage 的一条路径按顺序发送 countEffects（有符号 32 位，脚本缺省 1）、delay（两个 f32）、offset（三个 f32）、radiusOffset（两个 f32）。doExplosion 另作本地参数。接收端复制这四项，只有正计数才继续生成。不能把发送端估算时间当作额外字段。

### F092 · 基地被摧毁

无额外载荷。将基地状态中的 0x10 位置一。

### F094 · 基地恢复

无额外载荷。清除基地状态中的 0x10 位。

### F095 · 基地重置

#1 为 8 位队伍号 team，#2 为 有符号 32 位 disableAfter，时间单位待核。若基地已标记为摧毁，重置路径还会构造 F094。重置时有 flags = flags & 0xFFD7。

### F096 · 任务航点标记移除

2.63.0.54 · missionMarkAsWaypoint 的 visible=false 分支可清理匹配的航点标记并触发此通知。接收端依据上下文对象查表，命中则删除并压缩，未命中仍可排入回调。标记名称、坐标和对象 ID 均不在附加载荷中。其他清理路径也可触发。

### F097 · 占领状态重置

处理器将 conqTeam 和 mpTimeX100 置零，两者也都初始化为零。另有状态快照复制。这里只确认接收效果，不应读取两个额外整数。

### F09E · 机场装填请求

2.63.0.54 · 发送日志明确指定机场装填。请求本身不携带弹量，不能据此判定装填完成。

### F0A1 · 武器装填计划更新

#1 为 i8 扳机组，#2 为 32 位装填时刻值。安排和取消共用此消息。索引有效时先覆盖时刻并递增计数，再与另一组内时刻作有符号比较，仅严格大于时继续。F09F 可将该时刻重置为 −1。

### F0A5 · 炮兵目标坐标请求

#1 为三个 f32 坐标分量。关联对象缺失或 superArtilleryCount 为零时提前退出。后续 F0A6 可带有坐标扰动。一个条件分支将 nextUseArtilleryTime 设为 f32(当前时钟 + 调用间隔)，加法按双精度计算。关联对象的 superArtilleryCount 非零时才扣减。计数和时钟都不是 #1。

### F0A7 · 攻击目标列表单项重置

2.63.0.54 · 与 F0C7 共用 u16 引用编解码。活动对象条件通过且引用非空时清空列表后插入该引用，结果只有一个元素。该表与 attack_target 动作共用。空引用跳过更新，不能用来清空目标。此路径只替换列表，不能据此认定已开火。

### F0B2 · 调试绘制线段

2.63.0.54 · 字段 1、2 为三维端点 p0、p1，3–6 为颜色字节，7 为 32 位显示参数。侦察路径受 drawDebugSphere 控制，其他路径也会绘线。不能由此判定侦察成功。

### F0B3 · 调试绘制球体

2.63.0.54 · 字段 1 为球心，2 为 f32 半径，3–7 为五个独立字节，8 为 32 位显示参数。与 F0B2 共用侦察调试开关。

### F0BD · 武器弹量绝对值更新

2.63.0.54 · 掩码字段 1 为武器槽 u8，2 为槽内弹药项索引 u8，3 为 32 位弹量。分项路径先检查槽和项的范围，直接覆盖该项。另一条武器实现把数量交给武器自身处理，未读取项索引。onBulletsAmountChanged 通知另受本地条件控制，不能据通知反推补充成功。发送对象内的额外标志未出现在这三个线字段中。

### F0BF · 竞速记录增量

#1 为 u8 记录索引，#2 为 u16 范围号，#3 为 f32 增量。通过检查后计算 f32(记录值 + #3)。关联对象缺失或 #3 为有限负数时跳过调用。单位未定。 与 F0EF 共用竞速记录域，更新的是其他成员。

### F0C0 · 个人任务结果

两个字段各一位。通过模式和任务状态检查后，#2 加 1 得到结果参数。#1 为真时走 MissionResult 通知路径，为假时走个人结果处理与 MISSION_FAIL_OR_SUCCESS_PERSONAL 事件路径。

### F0C4 · 请求使用连杀奖励

#1 是 8 位奖励索引。处理器另查玩家和可用列表，未开放或索引无效时拒绝。请求不保证奖励已触发。

### F0C7 · 绳索连接待处理引用清除

2.63.0.54 · u16 引用经对象表解析。接收器属于 B0C6 创建的连接对象类型。按引用比较两个待处理槽，匹配时标记状态、清槽并清除对应记录标志。不能由此推断整条绳索必然销毁。

### F0C9 · 指令请求答复

#1 为 8 位答复码。OrderManager 的日志将零解释为接受，非零解释为拒绝。非零细分原因未定。

### F0CC · 单位观察方向与参考对象状态

2.63.0.54 · #1 四分量旋转输入用于求观察方向。#6 为真时以 #7 解析参考对象，首选解析失败时尝试备用解析。#6 为假时跳过这两次查找。#7 与 #4 分开。另一消费者读取观察方向和相对偏移进行对象筛选。一条接收分支将 #2 加到参考向量后减去单位位置，将 #3 作为方向归一化，将 #4 从 i16 符号扩展，并将有限的 #5 限制到 [0.01,100]。#5 与 F07F 的标量共用落点，但两条消息的限幅不同。在独立的视向更新路径中，共享标量 s 按 `q = trunc(f32(clamp(s,0.01,100) * f32(655.35)))` 写成 u16。此公式仅描述该路径，不能据此认定 #5 的线宽或视场角单位。

### F0CF · 恢复状态与槽位几何同步

2.63.0.54 · 依次读取 u8 槽号、三 f32 空间点、变换位和历史更新位。越界槽号退出。历史更新位置 1 时先保存上一组几何结果并重置累积量。变换位为 0 时进入几何求解路径，为 1 时走方向变换。常规刷新和恢复状态变化都可发送。timeToRestore 是本地触发条件，线上没有倒计时字段。

### F0D5 · 炮手与舰船近防系统模式

2.63.0.54 · #1 为 32 位模式值，#2 为分支位。普通炮手路径写 0，接收端用 #1 的低字节更新炮手模式。ID_SHIP_TOGGLE_CIWS 路径写 (4,1)，接收端对近防系统另作检查并更新独立模式。仅凭 #1 等于 4 无法区分两者。

### F0D7 · 命中位置标记与双对象分支

2.63.0.54 · 一条构造路径将单位三分量值与 unit__invulnerabilityOffset 的查询结果逐分量相加，以三个 f32 写入 #1。该键来自原生查询。没有证据把整个消息解释为开启或关闭保护。 字段 4 选择命中标记随机范围，字段 5 以 f32 传入。字段 8 为 7 时改用字段 9、10 查找两个对象，第一对象须通过有效性检查，第二对象可为空。其他类型将点交给标记处理函数。

### F0E0 · 选择治疗部位并更新乘员治疗时间

无额外载荷。通过对象检查并找到匹配记录后，healingCrewPart 取所选记录的 16 位部位编号，初值 0xFFFF。timeToHealingCrew 初值 −1。基值 b 取索引表项或备用值，u、v 是部位表同一行的两个系数，m 来自治疗对象。仅在 b 大于 f32(4e−19) 时执行下式。时间单位待核。

### F0E7 · 地面模型毁伤效果触发与空间裁切

2.63.0.54 · 依次读取三组 96 位。字段 1 是空间点 P，字段 2 复制到事件中，字段 3 在此处理路径未使用。状态条件满足且效果未激活时，可触发 doKillEffect 并设置效果门限。设 d 为 P 减对象位置后在对象局部轴上的投影，s = sign(d)。此路径存储 (s, 0, 0, −d·s)。对有限坐标，效果测试为 s·x − d·s > 0，x 是被测点的局部分量。d 为零时测试不通过。效果已激活时跳过重复设置。

### F0EF · 竞速区段记录序列

#1 为 u8 记录索引。#2 为嵌套位流，读取操作每次消费 16 位，成功时将 i16 符号扩展为 i32。接收对象提供循环上限。 2.63.0.54 · 成功读到 −1 后余下位置也填 −1，不再读取。读取失败则跳过当前位置。记录索引与 F0BF 共用选择域。 raceRangeEnable 经 setRangeEnabled 路径可生成该序列。不能把数组项直接当作启用布尔值。

### F0FA · 加油汇总标志的条件重写

2.63.0.54 · 无附加载荷。该路径要求本地标志原本为 1，另有状态条件。通过后重新写 1。同一标志参与 F0F9 条件及 F077 的 bit2。不能靠此消息把 0 变为 1，不能推断燃油增量。

### F0FB · 舰船单发请求的按炮塔选项

2.63.0.54 · 一位载荷来自舰船设置 USEROPT_SINGLE_SHOT_BY_TURRET（singleShotByTurret）。接收端通过对象状态检查并选出候选武器后，可继续生成 F01A。置位时请求所选触发组，清零时指定组内成员。报文不携带目标、弹种或实际发射数。

### F0FF · 舰船蒸汽特效状态

2.63.0.54 · 字段 1 为 32 位状态索引。接收端直接写入舰船蒸汽状态，特效路径按索引读取 shipSteamTypes 的 intense、amount、color。已定位的发送路径写 2，构造与重置使用 4。下表来自配置顺序，未证实每一项均会独立发送。

### F100 · 独立发动机控制开关

#1 为一位，写入控制缓存，并在状态变化时更新 isSeparatedEnginesControl。该位不标识具体发动机。

### F102 · 射击统计文本与关联位置

2.63.0.54 · 发送侧证据。第一项为三分量位置，第二项为 V 文本。实产路径构造包括射击数、剩余数及连射剩余时间的统计文本，也可构造较短的组标签。随后四个字节和两个 32 位量用途未定。不能把文本中的数值当作独立二进制字段。接收效果未核实。

### F108 · 红外投射器开关

#1 是一位请求，写入 irProjectorEnabled，初始为假。接收端先检查单位状态和可用性，值未改变时跳过通知。一条发送路径将旧值取反，接收端按收到的值赋值。

### F10F · 受任务范围限制的目标指示请求

2.63.0.54 · 发送三个 f32。接收端按任务设置 hasTeamDesignation 选择范围，启用时比较双方队伍，关闭时要求非零分组标识相同。范围由本地任务规则决定，三分量中没有显式队伍编号。

### F111 · 任务结果通知

无额外载荷。在模式值 7 且任务状态非零等条件下，以常量 4 调用 MissionResult 通知路径。HUD 的 onMissionResult 读取 resultNum。4 来自处理器，不能从流中再读。

### F112 · 启动速度增压

无额外载荷。仅当 speedBoosterActivated 为假且 speedBoosterCount 非零时启动。记录 speedBoosterStartTime，扣减一次，并从对象的时长值装入 speedBoosterTime。

### F113 · 按玩家槽请求炮塔瞄准方向

2.63.0.54 · 无额外字段。槽号取自消息信封。槽位和单位状态允许时，处理路径可将两点之差归一化并生成 F114。请求不保证有响应。

### F114 · 炮塔瞄准方向更新

2.63.0.54 · 三个 f32 分量 x、y、z 转为偏航和俯仰，写入 turret_aim::getAimAngles() 所检查的角度对。分量是方向，不能据此还原距离。这些是瞄准输入，不能直接当作机械炮塔已经达到的角度。

### F115 · 竞速倒计时重置

2.63.0.54 · 无附加字段。竞速上下文存在时把本地 f32 倒计时设为 5。更新时减去时间步长，下限为 0。不能由此确定倒计时对应哪一项比赛规则。

### F116 · 任务成功或失败

#1 是 32 位输入。在该处理分支中，仅 2 映射到 MISSION_STATUS_SUCCESS，其他值映射到 MISSION_STATUS_FAIL。不能按枚举直接强制转换。状态相同则跳过更新。

### F11E · 支援单位启动与初始变换

2.63.0.54 · 支援飞机与无人地面载具等启动入口可共用此消息。已核实的构造路径写 #1=0、#2 为 32 位槽选择值、#3=−1、#4=0、#5 和 #6 各一位、#7 为 12 个 f32。#4 非零走另一路径。#4 为零时，满足对象条件后，#5 可控制追加或移除类型 4 记录。#6 另行传入，具体用途未定。消息不含按键编号。

### F124 · 推土铲目标状态

2.63.0.54 · ID_GM_TERRAFORM_TOGGLE 发送当前布尔状态的反值。#1 是请求状态，1 对应 shovelOn，0 对应 shovelOff。接收端检查功能是否可用、当前状态是否不同及冷却是否结束。相同值不会再次翻转状态。

### F12A · 瞄具距离设置

#1 为 f32 sightDistance，初始值 0。接收端先检查单位状态，再拒绝 NaN 和未变化的值。一条发送路径的变化门限见下方公式，物理单位待核。

### F130 · 对抗措施触发与烟幕反馈

2.63.0.54 · 原生动作 ID_SUBMARINE_ACOUSTIC_COUNTERMEASURES 可提交此空载荷消息。提交后的一条条件分支触发 startSmoke 本地反馈。接收端独立检查对象并处理关联集合。消息没有措施类型字段，不能据此认定产生了可见烟幕。ID_SUBMARINE_ACOUSTIC_DECOY 走 F154。

### F134 · 支援飞机切换请求的槽号

2.63.0.54 · ID_SUPPORT_PLANE_CHANGE 路径将当前标识与四个槽依次比较。#1 是首个匹配槽的零基索引，按 32 位传输。无匹配时该路径不提交。接收端另查对象身份、槽数及候选列表。槽号本身不指定新机型。

### F139 · 舰船主副武器扳机联动

#1 直接指定 arePriSecTriggersCombined，初始为假。状态改变才通知并写回。这一位描述联动状态，不表示开火。

### F13E · 飞机受击拖迹效果

2.63.0.54 · 字段 1 选择效果，字段 2 为部件相关索引（从有符号 16 位扩展到 32 位），字段 3 为持续秒数，字段 4 为局部三维点。普通队列按帧扣减时间，以对象仿射变换将点转到世界坐标。两个选择值的具体视觉差异未定。暂存路径未独立保留选择位。

### F140 · 单位控制关联清除与目标选择

2.63.0.54 · #1 是分支位，#2 占 32 位。已核实的启动按键路径按对象条件在 F11E 与 F140 之间分流。走 F140 时发送 (0,−1)，接收端清除控制管理器关联。另一发送路径写 (1,目标索引)，接收端查对象表。该索引与 F134 的支援槽号不同。请求不能证明已取得控制。

### F141 · 无人机目标指示点请求

2.63.0.54 · 句柄与三维点。接收端在对应条目存在时用 uavTargetDesignationCooldownTime 检查冷却，再按 uavTargetIndRandomRange 处理水平偏移。经检查的点可产生类型 0 的 F142。句柄不一定指向被标记目标。

### F142 · 限时 HUD 与战术地图标记

2.63.0.54 · 三维点、32 位标识和类型位写入限时记录。战术地图读取 x/z，HUD 投影使用三维点。类型位参与显示资源选择。F141 路径将来源字节扩展为标识，类型为 0。另有类型 1 的独立来源，不能把所有标记归为无人机。

### F143 · 基准测试模式设置

2.63.0.54 · 任务动作 missionSetBenchmarkMode 读取 value，发送一位。处理器直接覆盖任务设置 forceBenchmark。该值不表示跑分结果。

### F14B · 损伤模型条目状态与效果选择

2.63.0.54 · 字段 1–3 为选择位。字段 4、5 是接收方损伤模型的外层对象和内层条目索引，各 32 位。字段 6 依次为 ref16 和 aux32，传入条件爆炸描述。有效条目可触发特效及关联标志清除。消息本身不能证明爆炸或击毁。

### F14C · 舰船部件损伤效果控制

2.63.0.54 · unitDamage 的 setOnFire 分支可通过舰船部件损伤效果处理器发送。另有清理路径。字段 1 为 u8 条目标识，按标识匹配活动条目。字段 3、4、5 各一位。字段 4 或 5 为真时执行清理并取消活动状态。字段 3 独立置位。不得把每条消息都解释成起火。

### F14D · 潜望镜启用请求

通过对象门限后，isPeriscopeEnabled = bool(#1) AND periscopeCanBeEnabled。两者初始均为假。shipPeriscopeCanBeEnabledUpdate 向 HUD 传递的是许可条件，不能单凭它推断已启用。

### F14F · 策略命令节点插入（指定槽）

2.63.0.54 · nodeInsert 的非负槽分支。#1 为槽，#2 为标志，#3 为命令码，#4 为附加参数，#5 为三轴位置，#6 为节点参数，#7 为序号。槽有效时位置的第二分量取自槽记录。此插入路径将标志清零，使用自增前的序号。命令码见下表。

### F150 · 策略命令节点清理（指定槽）

2.63.0.54 · 非负槽分支。#1 槽，#2 标志，#3 节点参数。nodeEdit 在调用插入函数后调用清理函数，并将标志传为零。不能由清理消息单独断定用户执行了编辑。

### F151 · 烟花使用事件

2.63.0.54 · 无附加载荷。接收端按状态选择上下文对象，检查其集合计数。正数路径可触发 F152，带有 used_firework 诊断。没有传输烟花数量或位置，收到事件不保证实际生成效果。

### F152 · 烟花使用流程的后续通知

2.63.0.54 · F151 的正计数分支调用该通知的发送器。无附加载荷。接收路径使用本地数据计算几何量，不能从包内读取三维坐标或认定实际效果已出现。

### F154 · 潜艇声学诱饵与舰船红外对抗共用触发

2.63.0.54 · 两个原生控制动作 ID_SUBMARINE_ACOUSTIC_DECOY 和 ID_IRCM_SWITCH_SHIP 都能提交此空载荷消息。两条路径均检查关联集合的可用计数大于零。接收端按对象状态选择集合并再次检查计数。消息不含动作编号，单条记录无法区分来源，也不能据此确认诱饵已生成或对抗已生效。

### F155 · 指定槽的策略命令队列快照

2.63.0.54 · 字段 1 为 32 位槽号，字段 2 为命令队列。F14F 插入和 F150 清理均可触发快照。已定位的发送路径在四个关联槽中查找匹配对象。接收端核对回指、槽上界和对象归属。槽号不是全局对象编号。

### F156 · 单位损伤显示状态与责任对象引用

2.63.0.54 · 掩码 0x02。唯一字段为嵌套流。非空完整记录先读 u8 组号和一位分支，再读 16 位条数。选择位决定是否在公共表之前插入扩展表。缺分支位应标记截断，不能由原生回退行为推定有效的零分支。损伤显示更新可生成此流。分支 1 还可向所属单位提供伤害责任对象。不能从引用直接判定击毁归属。

### F15B · 舰船电子战状态更新

在通过条件的分支，接收端设置 isElectronicWarfareActive = true、isCapturedByAsm = false。两者构造初始值均为假。这是处理效果，无需追加两个载荷位，也不能据此判定干扰成功。

### F15D · 引信模式索引

#1 按 i8 符号扩展，接受 0 至 3。fuseModeIndex 初始为 0，若与当前值相同或缺少所需对象则跳过。舰船 HUD 通过 shipFuseModeUpdate 更新 shipState.fuseMode。各模式的名称待核。

### F15F · 弹丸命中与爆炸回放快照

2.63.0.54 · 完整掩码下为 u16 引用、嵌套流、u16 引用。处理路径可生成 D0FE。该发送路径的快照版本为 10。两个引用均可解析为空。接收端可补全身份信息并重新编码，门控未通过时不会生成 D0FE。弹丸命中单位与爆炸处理均可填充待提交记录。此路径要求记录标识非零且与回调标识相同，调用处理函数后清除标识。快照不能直接计作击毁或伤害量。

### F160 · 舰船电子战 · 按索引标记受抑制投射物

2.63.0.54 · u32 投射物对象索引。接收舰船须有电子战接口且 isElectronicWarfareActive 为真。解析对象并通过引用、双方属性、类型及空间检查后，将投射物侧标志置为 1。该标志也可由其他状态同步路径写入。F15B 更新舰船状态，F160 指明作用对象。不能仅凭这条消息判定导弹已脱锁或被摧毁。

### F161 · 批量置位装填组

2.63.0.54 · 通过单位状态门后将全部 29 组标志置 1。组数来自接收端，线上没有 29 个标志。

### F162 · 舰船命中反馈 · 跳弹或未击穿

2.63.0.54 · 1 位 HUD 反馈选择值。0 对应未击穿（dmg_msg/ship_nonpenetration），1 对应跳弹（dmg_msg/ship_ricochet）。单位和显示位置取自接收上下文。已有单位分组仅在距最后记录的时间严格超过配置间隔时才追加。状态检查和显示条件仍适用。两者均可触发 hint:enemy_armored，不能据此区分结果。

### F163 · 按键装填提示的可见性

2.63.0.54 · 一位标志。单位状态检查通过后更新本地字节。HUD 观察到变化时将其作为 isVisible 交给 hint:press_to_rearm。它没有装填组号，也不表示是否已经补满。

### F164 · 策略命令节点插入（无槽前缀）

2.63.0.54 · nodeInsert 的负槽分支。#1 为标志，#2 为命令码，#3 为三轴位置，#4 为节点参数，#5 为序号。此插入路径将标志清零，使用自增前的序号。命令码见下表。

### F165 · 策略命令节点清理（无槽前缀）

2.63.0.54 · 负槽分支。#1 标志，#2 节点参数。nodeEdit 在调用插入函数后调用清理函数，并将标志传为零。不能由清理消息单独断定用户执行了编辑。

### F166 · 舰船寻路目标记录列表

2.63.0.54 · 字段 1 的嵌套流先读 1 位更新标志和 u8 条数。每条读 u8 类型和有符号 16 位编号，只有类型 0 再读三个 f32。列表复制到上下文选中的对象。标志为真且列表非空时，首项的向量槽进入目标解算。非零类型不从流中补读坐标，也不能套用 F155 的对象引用布局。

### F167 · 策略模式舰船操作状态

2.63.0.54 · guiStrategyMode 的 closeStrategyMode 路径发 #1=0，launchShip 路径发 #1=1。接收端经对象检查后传入这一位。不能将其推广成所有策略界面的开关。

### F168 · 烟幕停用

无额外载荷。smokeScreenActived 初始为假。F130 的一个条件分支将它置真，F168 将它清零，已为假时不重复通知。F030 重生路径也可清零。

### F169 · 地面模型乘员命中与更新条件

2.63.0.54 · 字段 1 为一位，写入器以输入字节等于 1 编码真。对象构造初值 1，读取成功后覆盖该标志。更新路径要求该标志非零、全局模式字节为 1 且前置状态检查为假。乘员命中路径也使用该位计算计数修正。未确认原生开关名称。

### F16A · 相机视线世界参考点与 HUD 投影

2.63.0.54 · #1 为独立相机标量 f32，初值 10。#2 为一位，已核实的发送路径写 1。HUD 要求此位为真，投影前给 #3 的 Y 分量加本地偏移。#3 是世界坐标点。渲染路径另有选择条件，使用此点时先减去世界系挂点位置再归一化。不能由此认定武器锁定。

### F16C · 坦克替代操控模式

#1 直接指定 isEnableAlternativeTankControl，构造初始值为真。收到相同值时不重复写入。不能从初始值推断用户偏好。

### F16D · 舰船反向推进控制与复位

2.63.0.54 · 字段 1 为 f32。已定位的舰船发送路径按纵向速度投影的反号产生控制值，另有复位路径。接收时拒绝 NaN，无穷值通过该检查。满足本地控制条件时，更新后的值写入 ship_main_engine、ship_port_engine、ship_star_engine 和 submarine_main_engine。不能把它当作实测发动机转速。

### F16E · 鱼雷瞄具开关与双分量状态

2.63.0.54 · 字段 1 为一位开关，字段 2 为两个连续 f32。三条更新路径在开启时从 crosshair / torpedoSight 对象取值，关闭时可保留旧分量。接收端在任一分量为 NaN 时跳过整次更新，允许无穷值。两个分量取自方向计算的 x、z 输出，直接复制。具体坐标系仍待确认。

### F16F · 装填控制标志

2.63.0.54 · 发送端检查装填组时间条件。接收端通过单位状态门后置一个独立标志为 1。未确认该标志表示取消或完成。

### F170 · 装填组计划值复位

2.63.0.54 · 首字段为有符号 8 位组号。发送时从栈上恢复 0 至 28 的循环索引。接收端校验索引，将 F0A1 写入的计划值 A 覆盖为同组比较值 B，并清除 F161 置位的标志 C。不能由此判断弹药数量或实际装填完成。

### F172 · 目标引用中继

2.63.0.54 · #1 为 16 位对象引用，空引用写 0xFFFF。接收端更新引用，通过额外检查时把同一对象传入 setNewTarget。该函数的一条路径可生成 F07F。不能据此认定为雷达锁定。

### F173 · 深水炸弹起爆深度设置

#1 为 f32 dcExplosionDepth，构造初始值 −1，接收端拒绝 NaN，变化时按原值写入。发送端的一条调节路径采用步长 5 并在上下限之间循环。未确认深度单位。

### F174 · 按触发类别停用导引头

2.63.0.54 · #1 为 u32 触发类别。0、1、4、7、8、9 分别对应机枪、机炮、炸弹、空地导弹、空空导弹、制导炸弹类别。其余值在此路径跳过。仅处理该类别列表中能映射到有效导引头的组。类别被接受不保证存在导引头。中继保留原值。

### F175 · 导引头跟踪状态切换

2.63.0.54 · #1 为 32 位跟踪标识值，#2 是有符号 16 位武器触发组索引，#3 是 f32 时间值。接收端以 #2 查映射表再取导引头对象，负索引、越界、无映射或空对象均跳过。光学实现用全一位型清除跟踪，其他标识的命名空间尚未确定。不能直接当作单位 UID。 #2 指向组记录，F174 则按组记录的触发类别选择整个列表，二者不能互换。

### F177 · 弹体第一视角相机控制

fpvShellCameraControlEnabled 初始为假。能力检查通过时取 #1，否则强制为假。planeShellFPVModeEnabledUpdate 另由当前视角模式比较产生，不能将控制许可等同于正在显示该视角。

### F17A · 武器对象的双字节缓存更新

#1 是武器表索引，要求小于表长、对象非空且类型匹配。#2 为缓存键，#3 为结果。键不是 255、等于当前索引且结果非零时重用，否则重算。一次 16 位存储覆盖两字节，不能将其解释为一个数量。结果枚举含义待核。

### F17C · 弹丸生成批次与属性键序列

2.63.0.54 · u8 条数。每条 u16 键、三个 21 位坐标、24 位双角、三个 s16 各乘 0.05、四个 u16 依次乘 1、1e-4、1e-5、1e-5、两个独立位、两个 u8、一个 u16、u8 子计数（最多 8）及相应数量的 varuint32。后续失败不回滚已提交项。子项是循环选取的弹丸属性键。接收记录经周期处理后进入 bullet 实体创建路径。不能将属性键当作弹丸实体 ID，也不能按子计数直接统计发射次数。

### F17D · 武器槽选择记录的应用与删除

#1 是键，#2 选择应用或删除。应用时 #3 的高四位用于匹配，低四位选择槽。#4 按 u16 无缩放转浮点，特定分支再加当前时基。删除时只按 #1 清理，不使用 #3 或 #4，但仍按掩码读取。详见下方公式。

## 仅字段证据

### B0D0 · 响应触发字节

2.63.0.54 · 有一个 u8 字段。此接收路径忽略其值并生成 B0D1。

### B106 · 按模式转交嵌套字节流

2.63.0.54 · 字段 1 是嵌套流，字段 2 为 u8 模式。此处理分支仅在 mode == 2 且 (config & 2) != 0 时转交数据。字节数为 (bitLength + 7) >> 3。配置来自本机，内层业务类型未确认。

### D03E · 一组 32 位和三组 96 位

2.63.0.54 · 该分派入口直接返回。字段宽度不能证明坐标系、单位或其他入口的行为。

### F06F · 接收标记和最近一次标志

2.63.0.54 · 字段 1 为一位。每次处理将接收标记置 1，另一个槽覆盖为当前位。收到 0 不清除接收标记。后续业务消费者待核。接收宿主为 FlightModelWrap。尚无证据将两个本地槽对应到具体发动机或螺旋桨状态。

### F153 · 客户端消息，业务未定

2.63.0.54 · ClientOnlyMessage 家族。按掩码依次读 8、16、16、16、32、1 位。工厂初始化清零不能证明实际消息恒为零。

## 计算规则

### F0A1

一条安排路径，a 和 b 是两项时长输入，step 为换算步长。限有限值、非零步长和可表示商。取消路径复用已有时刻。

```text
ticks = trunc(f64(min(f32(a), f32(b))) / f64(f32(step)))
field2 = (base + ticks) & 0xffffffff
```

### D008

s 为旧状态，x 为输入，两者按 i32 比较。

```text
if s not in (7, 8): result = x
elif 4 <= x <= 6: result = 8
elif x >= 12: result = x
else: result = 7
```

### F0E0

按顺序执行单精度运算，先更新基准时间，再应用倍率。

```text
baseTime = f32(f32(b * u) / v)
timeToHealingCrew = f32(m * baseTime)
```

### F114

有限输入下的方向角计算，单位为弧度。第一轴在水平分量均接近零时直接置零。

```text
eps = f32(1e-7)
a = 0 if max(abs(x), abs(z)) < eps else -atan2(z, x)
b = atan2(y, sqrt(x*x + z*z))
```

### B088

仅展示通过检查时的字段变换。输入编号按有符号正值检查，其他门限仍适用。

```text
lane = (field3 >> 16) & 1
id = field3 & 0x7ffeffff
B072 = (sender, field1, field2, id, field4, field5, field6, field7)
```

### F112

通过启动条件后的状态变化。

```text
speedBoosterActivated = true
speedBoosterStartTime = f32(clock)
speedBoosterCount = speedBoosterCount - 1
speedBoosterTime = duration
```

### F116

该接收分支的任务状态映射。

```text
status = 2 if field1 == 2 else 3
```

### F14F / F164

只对 nodeInsert 的输入 1 至 6 使用此表。NODE_INVALID 和 NODE_SELF 不进入该转换。

```text
script   order                wire
1        NODE_ORDER_RETURN      5
2        NODE_ORDER_POINT       0
3        NODE_ORDER_ATTACK      1
4        NODE_ORDER_DEFEND      3
5        NODE_ORDER_HUNT        2
6        NODE_ORDER_ORBIT       4
```

### B040

每个统计节点的两个低 24 位值 a、b 分别拼接一个高字节 h0、h1。

```text
w0 = (a & 0xffffff) | ((h0 & 255) << 24)
w1 = (b & 0xffffff) | ((h1 & 255) << 24)
```

### D006

仅在两个状态均不大于 11 时执行。s 是原主状态，seed 是对象中的旧序列值。u32 表示保留低 32 位。

```text
seed = u32(seed + 0x9e3779b9)
t = u32((seed ^ (seed >> 16)) * 0x21f0aaad)
nextState = 14 - (t >> 31) if s in (7, 8) else 12
```

### B042

源记录打包。

```text
w0 = (((a + b) & 0xffffffff) >> 5) & 65535
w1 = ((c << 12) | b) & 65535
```

### B060

正常计数。trunc 向零截断。

```text
H = (mode << 6) | min(count,63)
T0 = (trunc(t * 47.99999856948857) + 1) & 255
T1 = (trunc(t / divisor) + 1) & 255  # divisor = f32(1/24) or f32(1/48)
index = entry & 4095
expected = (T - (entry >> 12)) & 255
```

重试调度路径仅在门限有效且已到期时递增计数。now 和 base 是同一时间尺度的本地输入。接收标签匹配只比较时间戳低字节。

```text
next = now + (2 * retries + 1) * (base - now)
if index < tableCount and expected == (timestamp & 255):
    next = -1
    retries = 0
```

### B069

有值分支。

```text
new = (old & 0x80000000) | (value & 0x7fffffff)
```

对有效索引和发送者，先检查历史，再比较回绕顺序。确认序号允许相等，差值恰为半周期时拒绝。历史距离用 32 位无符号减法。例如当前包号 0、收到 8191 时，即使环形顺序看似相邻，也不能跳过历史检查。

```text
if reset:
    lastConfirmedPacketNo, valid = 0, False
else:
    p = confirmedPacketNo
    slot = p & (historySize - 1)
    usable = enabled and u32(curPacketNo - p) < historySize and bitsUsed[slot] > 0
    forward = ((p - lastConfirmedPacketNo) & 8191) < 4096
    if usable and (not valid or forward):
        lastConfirmedPacketNo, valid = p, True
```

### F031

主更新分支。

```text
state = 2 + 2 * field3
```

### F17C

角度单位为弧度。子项 v 转内部字，另有条件置最高位。

```text
coord = (raw - 1048575) * 0.5
a = (p & 2047) * pi / 2047 * (-1 if p & 0x800000 else 1)
b = ((p >> 11) & 2047) * pi / 4094 * (-1 if p & 0x400000 else 1)
if v == 0: w = 0xffffffff
else:
    e = floor(log2(((v - 1) >> 7) + 1))
    w = (v + 127 - 128 * (2 ** e) + (e << 27)) & 0xffffffff
```

对已经完成上下文映射的有效属性键，按下式编码 varuint32。最高位由上下文处理。组内索引必须小于该组容量。例如第 0 组索引 127 编成 128，第 1 组索引 0 编成 129。

```text
if w == 0xffffffff: v = 0
else:
    group = (w >> 27) & 15
    index = w & 0x7ffffff
    v = (128 << group) + index - 127
```

两个 u8 后面的 u16 用于计算待处理增量。新键初值 1。已有键的差值按 16 位回绕，大于 256 时改用 1。间隔取四个 u16 中的第二项乘 0.0001。周期处理还受时间与可用性限制，每条记录一次最多处理 8 轮。

```text
step = float32(rawInterval * float32(0.0001))
cap = max(1, trunc(float32(float32(0.3) / max(step, float32(0.0001)))))
delta = (counter - previousCounter) & 65535
pending = min(cap, pending + (delta if delta <= 256 else 1))
# Only for nonempty lists
slot = cursor % subcount
cursor = (slot + 1) % subcount
```

### F077

F076 处理路径。三个输入为布尔量。

```text
flags = repair | (resupply << 1) | (refuel << 2)
repair = bool(flags & 1)
resupply = bool(flags & 2)
refuel = bool(flags & 4)
```

### D041

槽号判定。

```text
accept = 0 <= index < local_count
```

仅在进入该槽的缓存更新分支后适用。先检测倒计时，再扣除本次步长。两个缓存值均按有符号数解释。

```text
if not slot.flag:
    pair = (cachedQ1 / 64, cachedQ2 / 64)
active = timer > 0
timer = timer - dt
```

### D178

外层已用 L 位，内层有效 n 位。ULEB128 字节数为 k，向上对齐两次。适用于同一嵌套写入器。

```text
k = max(1, (bit_length(n) + 6) // 7)
after = ((L + 8*k + 7) // 8 + (n + 7) // 8) * 8
```

### F170

校验组号后的更新。

```text
group[i].A = group[i].B
group[i].C = 0
```

### F16D

有限值下，d 为前向轴与速度向量的点积。复位写零。接收端直接保存原值。以下衰减步只在本地更新条件成立时执行，速度门使用当次投影，字节映射也有独立的状态门。

```text
candidate = -1 if d > 0 else 1 if d < 0 else 0
active = abs(received) >= 2**-23
v = received
if decayStep:
    v = v + (0.2 if v < 0 else -0.2)
if abs(v) < 0.1 or abs(currentProjection * 3.6) < 1:
    v = 0
controlByte = trunc(clamp(128*v + 128, 0, 255))
# v = -1, 0, +1 -> 0, 128, 255
```

### B0C6

P、Q 是经变换后的连接端点。

```text
distance = sqrt(sum((P[i]-Q[i])**2 for i in range(3)))
```

### F0C7

F0A7 共用解析器。查表前检查边界。F05B 有额外限制。

```text
s = H >> 11
i = H & 2047
table = 0 if s < 3 else s if s in (9,10) else None
if H == 65535: table = None
```

### D00B

一条发送路径。m 是成员基础浮点值，a 和 b 是两个本地系数。其余状态在此路径只清本地值。

```text
if q == 4: x = f32(m * a)
elif q in (5,6): x = f32(m * b)
else: x = 0  # no message
```

### D11B

任务加载路径，配置未显式给出 gt_versus 时使用模式默认值。

```text
versus = config.get("gt_versus", 10 <= gameMode <= 13)
loaded = bool(versus and configuredUseKillStreaks)
on_message = bool(field1)
```

### F082

发送路径的时间估计，使用 f32，常规计数范围。

```text
estimate = max(0, (countEffects - 1) * 0.5 * (delay[0] + delay[1]))
```

### F115

接收重置及之后的有限正时间步。

```text
remaining = 5.0
# each update while positive
remaining = max(0.0, remaining - dt)
```

### D03F

有限输入，零仍属于置位分支。

```text
flag = (timer >= 0)
```

### F14C

仅适用于命中的活动条目。

```text
cleanup = field4 or field5
set_auxiliary = field3
```

### B08D

内层前导为 CommonPhysPartialState。location 包含三 f64 位置和四 f32 四元数分量，velocity 为三 f64 世界速度，atTick 为 s32，unitVersion 为 u8。末尾一位决定是否追加 7 位控制差值。前导共 553 或 560 位。差值超出 1–127 时不传，读取端回退到前一 tick。

```text
delta = atTick - lastAppliedControlsForTick - 1
present = 1 <= delta <= 127
# Decode after reading the presence bit
lastAppliedControlsForTick = atTick - 1 - (read_bits(7) if present else 0)
```

首位为 0 时弹组数 n 默认为 1，否则读 u8。每组为 bulletsLeft (s16)、bulletsBorn (u16)，随后读 jettisoned 一位和 flags (u8)。仅 extended 为真时继续。两个弹组计数均最多 6。scheduledBulletSets 每项只有一个字节。

```text
n = read_u8() if read_bit() else 1
assert n <= 6
bulletSets = [(read_s16(), read_u16()) for _ in range(n)]
jettisoned = read_bit()
flags = read_u8()
extended = (flags & 0x84) == 0x80
if extended:
    overheatCurrentTimer, nextShotAtTime, lastShotAtTime = read_f32x3()
    shootingCharge = float32(read_u8() * (1.0 / 255.0))
    scheduledShotCount = read_s8()
    jettisoning = read_bit()
    chosenBulletType = read_u8()
    m = read_u8() if read_bit() else 0
    assert m <= 6
    scheduledBulletSets = [read_u8() for _ in range(m)]
    scheduledReloadTick = read_s32()
    shotStep = read_f32()
    misfireCount = read_u8()
# Encode a finite charge
q = trunc(float32(clamp(float32(charge), 0, 1) * 255))
```

第二组数组每项固定 949 位，依次按下列位宽读取，不做字节对齐。五个单独标志不控制后续项是否存在。第 9 项按三个 f32 读取，整条读取成功后归一化。其余字段暂按原始位保留。

```text
widths = [8,32,1,96,1,96,96,64,96,96,64,32,32,1,32,1,32,32,1,32,32,8,32,32]
L = sqrt(dot(v, v))
v = v * (1 / L if L > float32(4e-19) else 0)
```

### F0CF

启用倒计时后，有限值严格小于零才触发恢复。状态变化且存在槽位时逐槽发送，历史更新位置 1。下式的距离判定是接收后的本地结果，使用前后两组几何末点，不能直接当作线上标志。

```text
timeToRestore = timeToRestore - dt
if timeToRestore < 0: recovered = 1
# Transition path
transformBit = recovered ^ 1
# After geometry update
delta = previousPoint - currentPoint
changed = dot(delta, delta) > 0.25
```

### B085

两个重装点使用同一计算。u 为 [1,2) 的浮点样本，两个配置项默认均为 0。到达计时检查后才应用跨零判定。计时值和随机样本均不占消息载荷。

```text
reload = timeToBailOut + (u - 1.5) * timeToBailOutDeviation
if old > 0:
    new = float32(old - dt)
    expired = new <= 0
```

### F061

已核实的发送路径中，字段 5 来自有限状态量与 0.5 的严格比较，字段 6 固定为 1。接收端仍支持字段 6 为 0 的直接写入。完整更新路径在本机条件不满足时可回退到 1.0。事件还受其他条件限制。

```text
field5 = gearRelatedValue > 0.5
# After receiver version and state checks
value = 1.0 if field5 else 0.0
if field6: update(value)
else: controlValue = value
```

### F156

选择位为 1 时先读扩展表，再读公共表。零条扩展记录也要读引用和公共表。每张表按自己的本地容量做有符号 16 位比较。下式按正常完整流遍历，假定声明条数不超过本地容量。版本高四位不符时不写对应数组。

```text
def localLimit(count, localCount):
    return max(0, min(s16(count), s16(localCount)))

group = read_u8()
extended = read_bit()
apply = (group ^ ownerVersion) < 16
if extended:
    n1 = read_u16()
    ref = read_u16()
    for i in range(n1):
        word = read_u16() if read_bit() else 65535
n0 = read_u16()
for i in range(n0):
    if read_bit():
        word, extra = read_bits(4) << 12, read_bits(2)
    else:
        word, extra = 65535, 0
```

以下是发送端公式。n0、n1 是公共表和扩展表条数，m0、m1 是各自存在位为真的条数。公共表的非零小值至少编码为 1。扩展表从基础字扣除归一化累计值，按 f32 计算。聚合方式由条目自身选择，最大值以零为起点。引用为所属单位记录中的 16 位值，接收时排除 65535 和自身，再尝试解析。

```text
if table == "common":
    present = (word != 65535 or extra != 0)
    if present:
        q4 = 0 if word == 0 else max(1, word >> 12)
        q2 = extra & 3
        decodedWord = q4 << 12
else:
    total = max([0] + samples) if useMax else sum(samples)
    ratio = (total + a + b + c + d) / scale if abs(scale) > float32(4e-19) else 0
    loss = floor(clamp(ratio, 0, 1) * 65535)
    result = max(0, baseWord - loss)
    present = result != 65535
    if present:
        write_u16(result)
# Inner bits for n entries with m present, excluding the outer stream wrapper
bits = 25 + n0 + 6*m0 + (32 + n1 + 16*m1 if extended else 0)
```

### B090

按 32 位有符号数解释写入结果。例如 0xFFFFFFFF 映射到 1。

```text
stored = s32((-field2) & 0xFFFFFFFF)
```

### F13E

速度须严格超过门限才能从该路径发送。普通队列仅在低于门限时因速度清空。两个标志可共享一次抽样。配置示例为 100 km/h、[0.5, 3] 秒和 0.9 秒，理想总时长为 [1.4, 3.9) 秒，实际按 f32 舍入。

```text
threshold = hitTrailAircraftSpeedMinKmh * float32(1 / 3.6)
lo, hi = hitTrailTimeoutRange
duration = (lo + hitTrailFadePeriod) + r * (hi - lo)   # 0 <= r < 1
if speed > threshold:
    if flags & 4: emit(0, index, duration, localPoint)
    if flags & 8: emit(1, index, duration, localPoint)
effectIndex = 0x20 | selector
```

### F141

以下为对象已解析、B 为正常正数且超过极小值保护门限时的分支。对象指针相等时直通。两次随机抽样分别作用于 x、z。

```text
A, B = uavTargetIndRandomRange
d = norm(objectPosition - point)
w = 0 if d <= 0 else A if d >= B else (d*A)/B
out = point if sameObject else point + (rx*w, 0, rz*w)
# -1 <= rx, rz < 1
```

### F16E

设 V 为瞄具保存的点，P 为变换平移，N 为线性部分。以下适用于有限输入和可逆变换。分支来自本地表比较，消息不携带该选择位。直接路径在 x-z 平面归一化。另一条路径先在局部平面归一化，再映回并取两分量。例如局部 x 轴向上倾斜 60° 时，沿该轴的单位方向可输出 (0.5,0)。不要再次归一化。

```text
def horizontal(v):
    n = sqrt(v.x*v.x + v.z*v.z)
    return (v.x/n, 0, v.z/n) if n > float32(4e-19) else (0, 0, 0)

d = V - P
r = horizontal(d) if direct else N @ horizontal(inverse(N) @ d)
field2 = (r.x, r.z)
```

以下是常规发送路径对有限值的 f32 比较。开关变化绕过时间和分量门限。开关保持开启时，时间差和至少一个分量差均须通过绝对及相对门限。发送后缓存开关、两分量和时间。门限属于发送逻辑，回放内的两个浮点数无需缩放。

```text
def changed(a, b, limit):
    delta = abs(a - b)
    return delta > float32(limit) and delta > max(abs(a), abs(b)) * 2**-23

send = (enabled != prevEnabled) or (
    enabled and changed(time, prevTime, 0.1) and
    (changed(x, prevX, 0.001) or changed(y, prevY, 0.001))
)
```

### F0A7

使用 F0C7 所列引用解析规则。以下 owner 是上下文解析出的列表持有者。

```text
target = resolve(field1)
if owner and (owner.flags & 0x18000) == 0x18000 and target:
    owner.attackTargets = [target]
```

### F14B

三个选择位全零或任一级索引无效时跳过。以下为进入特效选择分支后的槽号，按零起算。第三位影响负效果编号的回退。第二位还控制是否继续检查爆炸描述，仍需其他条件通过。

```text
a, b, c = field1, field2, field3
slot = 2 if b else int(a)
tryFallback = (effectId[slot] < 0 and not c)
mayExplode = b and scalar > 0 and descriptorWord != -1
```

### F15F

此发送路径中，嵌套流来自第一个实体。两个引用来自第二个实体及其可选关联对象。不要直接将引用当作快照主体。以下仅列流前缀。属性键按 F17C 的分组规则解码，保留上下文映射。其后的第一个 32 位字为回调匹配键。其余三个字及 96 位块保留原始位。

```text
handleB = encode(second)
handleA = encode(resolveLink(second) if hasLinkContainer(second) else second)
streamPrefix = concat(u16(10), f32(clock), varuint32(propertyCode),
                      u32(matchKey), raw32, raw32, raw32, raw96)
fullFields = (handleA, nestedStream, handleB)
```

### F0D7

下式适用于字段 8 不等于 7 且 B 为正常正数的标记路径。缺少参考对象时幅度为零。配置示例中普通范围为 (10,200)，Humans 为 (0,200)。距离为 100 时对应水平偏移幅度为 5 和 0。该偏移只用于显示，不能反推真实命中点。

```text
A, B = hitSpawnIndicatorRandomRangeHumans if field4 == 14 else hitSpawnIndicatorRandomRange
d = norm(referencePosition - field1) if haveReference else 0
w = 0 if d <= 0 else A if d >= B else (d*A)/B
displayPoint = field1 + (rx*w, 0, rz*w)  # -1 <= rx, rz < 1
```

### F0B2

线段与球体的末字段都出现以下 f32 位型。相关脚本事件的 frames 名称不能确定 MPI 单位。保留原始字。

```text
0x3DCCCCCD -> float32(0.1)
0x40A00000 -> float32(5.0)
```

### F0B3

候选拆分为字段 3 表示分段数，4–7 表示颜色。下例后四字节与同路径线段颜色一致。相关脚本事件 CmdDebugDrawSphere 采用颜色在先的顺序，仍需保留全部五字节。

```text
raw = 20 FF 00 00 FF  # hex
segmentsFirst = (32, FF 00 00 FF)
colorFirst = (20 FF 00 00, 255)
```

### F0FF

按适用版本的配置顺序查表。以下为 2.63.0.47 配置示例。越界值保留原始字。过热计时器属于本地逻辑，未作为独立字段写入。

```text
index  descr       intense  amount  color
0      idling      0.1      0.4     (200,200,200,10)
1      running     0.5      1.0     (250,250,250,50)
2      changing    2.1      1.0     (255,255,255,250)
3      repairing   1.2      1.0     (255,255,255,250)
4      off         0.01     0.01    (245,245,245,0)

if not overheated and timer > shipSteamEmitterOverheatTime:
    timer = timer * shipSteamEmitterOverheatMul - dt
    overheated = True
# Example: timer=2.5, threshold=2, multiplier=3, dt=0.1 -> 7.4
```

### F155

命令码沿用 F14F 的线上编号。序号由 F14F 字段 7 取低 16 位，接收时按有符号值扩展。发送端有对象时取编号低 11 位，否则写 65535。接收端直接按完整 16 位检查表长，不能再次掩码。下式仅计算嵌套流，不含外层长度和槽号。

```text
count = read_u8()
for i in range(count):
    order = read_u8()
    sequence = read_i16_le()
    if order in (0, 2):       # POINT, HUNT
        point = read_f32x3_le()
    elif order in (1, 3):     # ATTACK, DEFEND
        index = read_u16_le()
    # ORBIT (4), RETURN (5) have no suffix
bits = 8 + 24*count + 96*pointCount + 16*referenceCount
```

### D048

相对每条记录起点的字节偏移。仅在拥有匹配机型碰撞点表和同刻姿态时才能计算位置。普通路径中非零选择值可生成下列效果候选，仍受其他条件限制。选择值为零时可能使用对象配置，不能直接套用同一公式。

```text
index = u32le(record[0:4])
scalar = float32(f64le(record[8:16]))
selector = record[16]
if index < len(collisionPoints):
    p = collisionPoints[index].localPosition
    world = origin + axisX*p.x + axisY*p.y + axisZ*p.z
if selector != 0:
    candidate = (selector - 1) | 0x3D
```

### F166

仅示直接点分支。P 为首项类型 0 的三维点，A 和 B 为接收对象提供的两个修正向量。有限输入下，平方和为零则该分支失败。解算成功后保留三维目标，导航网格可用时按水平面寻路。仅凭消息不能还原完整路径。

```text
if update and count > 0 and first.type == 0 and directPoint:
    if dot(P, P) != 0:
        destination = (P + A) + B
        if navmeshAvailable:
            start = (current.x, 0, current.z)
            end = (destination.x, 0, destination.z)
```

### F052

可表示范围内按度截断，误差小于 1/64 度。一条本地瞄准路径由局部向量 (x,y,z) 生成这对角度。解码无需重建局部向量。

```text
azimuth   = atan2(z, x) * (-57.2957763671875)
elevation = atan2(y, sqrt(x*x + z*z)) * 57.2957763671875
q = trunc(float32(degrees * 64))
azimuthDeg = i16(field3) / 64
elevationDeg = i16(field4) / 64
```

### F070

可表示范围内按度截断，误差小于 1/64 度。一条本地瞄准路径由局部向量 (x,y,z) 生成这对角度。解码无需重建局部向量。

```text
azimuth   = atan2(z, x) * (-57.2957763671875)
elevation = atan2(y, sqrt(x*x + z*z)) * 57.2957763671875
q = trunc(float32(degrees * 64))
azimuthDeg = i16(field3) / 64
elevationDeg = i16(field4) / 64
```

### D041

已核实的点解算分支。O 为飞行模型世界位置，各分量从 f64 转为 f32。以相对向量 R 和其他本地状态求出三维结果 H，k 为本地系数。V 是后续角度计算前的中间向量，另有条件修正。仅凭消息不能得出最终炮管姿态。

```text
R = P - O
V = ((O - P) + H) * k + H
```

### F16A

一条发送路径上的变化门限，其他条件仍需满足。有限输入按 f32 运算，等于门限不触发。渲染输出的前两项共用缩放值，第三项独立设下限。

```text
d = point - previousPoint
changed = abs(s - previousScalar) > f32(0.1) or (d.z*d.z + d.y*d.y) + d.x*d.x > 1
hudPoint = (point.x, point.y + hudOffset, point.z)
outX = outY = s * localScale
outZ = max(previousZ, localFloor)
```

### F134

下式只覆盖槽号和候选数检查，身份条件另计。

```text
i = signed32(field1)
slotOK = 0 <= i < min(4, slotCount)
hasCandidates = slotOK and candidateCount[i] > 0
```

### B0F5

D 为 #3，V 为侦察单位保存的观察方向，可由 F0CC 更新。以下是非退化有限输入下的一条方向选择分支，按 f32 运算。比较严格大于约 10° 对应的余弦阈值。此处只选择方向。

```text
if dot(D,D) > f32(4e-19) and length(V) > f32(4e-19):
    c = dot(D,V) * ((1 / length(V)) * (1 / length(D)))
    if c > 0.9848077297210693:
        workingDirection = D
```

### F0D5

普通炮手发送分支的候选值。current 为当前模式字节。flags、unitType 和 reset 是本地状态，计算结果仍受发送条件限制。

```text
n = 2 if (flags & 0x8001) == 0x8001 else 5
r = (1 if reset else current + 1) % n
if unitType == 3:
    mode = 4 if r == 3 else r
else:
    mode = 0 if r == 4 else r
```

### F11E

已核实的启动按键分支传入单位变换。接收端逐分量检查 NaN，无穷值仅能确定通过此项检查。

```text
startTransform = [1,0,0, 0,1,0, 0,0,1, 0,0,0]
rejectNaN = any((bits32(x) & 0x7fffffff) > 0x7f800000 for x in field7)
if not rejectNaN and field4 == 0 and recordUpdateAllowed:
    action = "append type 4" if field5 else "remove type 4"

```

### F140

掩码只在已核实的目标选择发送路径上使用。接收时按完整的无符号索引检查上界，另有对象检查。

```text
targetIndex = objectRef16 & 0x7ff
lookupAllowed = field1 and u32(field2) < objectCount
```

### F0FB

已核实的发送门和独立更新步骤，按有限值计算。oneShotCooldown 配置缺省值为 0.5，使用与更新步长相同的时间单位。倒计时可跨过零。选项值随请求传输，冷却值留在本地。

```text
# send path, subject to other gates
if remaining <= 0:
    submit(singleShotByTurret)
    remaining = oneShotCooldown
# separate update
if remaining >= 0:
    remaining = f32(remaining - step)
```

### F01A

从 F0FB 分支生成字段及接收端筛选条件。

```text
group = selected.trigger
member = -1 if singleShotByTurret else selected.ordinal
matches = member == -1 or candidate.ordinal == member
```

### F175

发送端只在状态变化且一端恰为 TRACKING 时通过此门，另有本地条件。接收公式限于光学导引头。相同标识不更新时间，清除也不改写原时间。其他实现需分别核对。

```text
transition = (oldState == 0x40) != (newState == 0x40)
# optical receiver, after mapping field2 to a valid seeker
if field1 != storedValue:
    storedValue = field1
    if field1 == 0xffffffff:
        state = 0x00
    else:
        timestamp = field3
        state = 0x40
```

### F174

每个有效对象接收停用请求。下式仅描述光学实现。permanentlyActivated 缺省为假。显式 lockMode 优先，缺省由 lockAfterLaunch 决定。始终激活的对象恢复与模式对应的状态，保留 0x31 原值。

```text
categoryToSlot = {0:0, 1:1, 4:2, 7:3, 8:4, 9:5}
fallback = "LOAL" if lockAfterLaunch else "LOBL"
mode = config.get("lockMode", fallback)
if not permanentlyActivated:
    state = 0x00
else:
    state = {"LOAL":0x50, "LOAL+LOBL":0x31}.get(mode, 0x30)
```

### B13F

一条按键更新路径，使用有限值。mineDetonationTime 的加载缺省值为 1.0，与步长同单位。释放或前置检查失败时重置为 −1。只有从正数降到零的更新才触发后续检查，持续为零不会重复提交。

```text
if not active or not eligible:
    timer = -1
else:
    if timer < 0:
        timer = mineDetonationTime
    if timer > 0:
        timer = max(0, f32(timer - step))
        if timer == 0:
            checkUnitAndRequestDetonation()
```

### B0A3

时差以物理 tick 计。超出可编码范围时省略时差，读端恢复默认值。公共前缀不含派生数据。

```text
delta = atTick - lastAppliedControlsForTick - 1
present = 1 <= delta <= 127
prefixBits = 553 + 7 * int(present)
decodedControlTick = atTick - 1 - (delta if present else 0)
```

### F162

接收端派生的 HUD 类型。分组时间条件不适用于首条记录。

```text
hudType = 8 - bit
label = {7: "ship_ricochet", 8: "ship_nonpenetration"}[hudType]
timeGate = newGroup or now - lastTime > interval
```

### F160

有限坐标下的空间条件。K 是电子战接口提供的比较参数，量纲与距离平方相同。等于阈值时不通过。

```text
dx, dy, dz = projectilePosition - shipPosition
inRange = dx*dx + dy*dy + dz*dz < 4*K
```

### F0BD

分项路径示例。原有 5 发，收到 3 后剩 3 发。

```text
if slot < slotCount and entry < entryCount(slot):
    ammo[slot][entry] = count
```

### F02F

按有符号字节解释 base。负 onPlayer 跳过该玩家索引查询。

```text
base = rawBase if rawBase < 128 else rawBase - 256
lookupPlayer = onPlayer >= 0
```

### F12A

一条发送路径的必要条件。a 是新距离，b 是旧距离，计算使用 f32。通过这两个门限不保证发送。

```text
delta = abs(a - b)
changed = delta > 1e-5 AND delta > max(abs(a), abs(b)) * 2^-23
```

### F173

d 是现值，lo、hi 是运行时上下限。发送端按方向调节，接收端不再重复此步。例：范围 5 到 30，30 向上回到 5，5 向下回到 30。

```text
up   = lo if d >= hi else clamp(d + 5, lo, hi)
down = hi if d <= lo else clamp(d - 5, lo, hi)
```

### F17D

只在应用分支解释选择值。键最高位为 1 时跳过第一层编号匹配，其他条件仍适用。例：0xA3 拆成 10 和 3。

```text
match = field3 >> 4
slot = field3 & 15
```

### F16A

O 是将局部参考点变换到世界系后的坐标。usePoint 是独立的内部选择条件。方向分支复用 F07F 写入的方向。

```text
v = field3 - O if usePoint else storedDirection
L = sqrt(dot(v, v))
direction = v / L if L > float32(4e-19) else (0, 0, 0)
```
