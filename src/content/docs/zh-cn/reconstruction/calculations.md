---
title: 字段计算与算例
description: 应用 filterAlpha 与 filterBetta 增益，构造指定结果，检验参考点外推，并用压缩姿态角复算方向。
---

| 查找项 | 输入 | 证据 |
| --- | --- | --- |
| [滤波增益](#滤波增益) | `filterAlpha`、`filterBetta`、前态、观测、步长 | 已核对配置和引擎算法，武器调用关系待验证 |
| [指定结果构造](#指定结果构造) | 已选目标记录、调用方位置、速度与时间 | 2.63.0.50 静态路径已核验 |
| [参考点外推](#参考点外推) | `v2`、`v5`、`v6`、包时间、A 和 B | 101404 特定分支的样本候选 |
| [方向复算](#方向复算) | `packedEuler`、相对偏航角和俯仰角 | 101345 几何假设 |
| [当前构建量化](#当前构建量化) | 角度码、归一化通道值 | 2.63.0.50 读写端已核验 |

## 滤波增益

Datamine 2.63.0.47 中，AS-30L 和 AGM-114K 的激光导引头配置均给出 `filterAlpha = 0.85`、`filterBetta = 0.2`。保留原键名拼写，使用前核对武器及配置版本。Dagor 通用滤波器中的两个增益均无量纲。具体武器与该函数之间仍缺直接调用证据。本滤波器不参与下文的指定结果构造。

[AS-30L](https://github.com/gszabi99/War-Thunder-Datamine/blob/3acfb7c4b6c7b0ca2b7b62928819c5145e095081/aces.vromfs.bin_u/gamedata/weapons/rocketguns/fr_as30l.blkx#L113-L126) · [AGM-114K](https://github.com/gszabi99/War-Thunder-Datamine/blob/3acfb7c4b6c7b0ca2b7b62928819c5145e095081/aces.vromfs.bin_u/gamedata/weapons/rocketguns/us_hellfire_agm_114_k.blkx#L121-L134) · [Dagor — simulate_ab_filter](https://github.com/GaijinEntertainment/DagorEngine/blob/9639942de5a8e5b01d91977f60ed82cda22d5f41/prog/dagorInclude/math/dag_control.h#L199-L255) · [safeinv](https://github.com/GaijinEntertainment/DagorEngine/blob/9639942de5a8e5b01d91977f60ed82cda22d5f41/prog/dagorInclude/math/dag_mathBase.h#L278-L324)

每次更新需要上一时刻的位置 X、速度 V 和本次测得的位置 Z。三者使用同一坐标系。位置以米计、仿真步长 dt 以秒计时，V 的单位为米每秒。两次修正必须使用**同一个预测残差**，下一步使用更新后的位置与速度。

```text
predicted = X + V × dt
residual  = Z − predicted
X_next    = predicted + filterAlpha × residual
V_next    = V + filterBetta × residual × safeinv(dt)
```

取 X = 100、V = 10、Z = 105、dt = 0.25，预测位置为 102.5，残差为 2.5，位置修正量为 2.125，速度修正量为 2。仅有单帧时，前态和仿真步长可能未知。用回放包间隔代替步长需要单独验证。

限幅重载仅在速度改变量的模严格小于 `accel_lim × dt`，且修正后速度的模严格小于 `rate_lim` 时接受两项修正。Point3 用向量模长与非负限值比较。拒绝时，尝试更新的函数保留原状态，外层函数用原速度推进位置。下面用标量实现外层行为。Dagor 的安全倒数在输入绝对值小于或等于极小值阈值时返回零。示例用 Python 浮点计算合成数据。

```python
def update(x, v, z, dt, alpha, betta, limits=None):
    predicted = x + v * dt
    residual = z - predicted
    inv_dt = 1.0 / dt if abs(dt) > 4e-19 else 0.0
    delta_v = residual * inv_dt * betta
    if limits is not None:
        rate_lim, accel_lim = limits
        if abs(delta_v) >= accel_lim * dt or abs(v + delta_v) >= rate_lim:
            return predicted, v
    return predicted + alpha * residual, v + delta_v


args = (100, 10, 105, 0.25, 0.85, 0.2)
assert update(*args) == (104.625, 12.0)
assert update(*args, limits=(20, 8)) == (102.5, 10)
assert update(*args, limits=(12, 20)) == (102.5, 10)
assert update(*args, limits=(20, 20)) == (104.625, 12.0)
assert update(100, 10, 105, 0, 0.85, 0.2) == (104.25, 10)
```

## 指定结果构造

该构造来自 2.63.0.50 已选目标记录的静态路径。调用方给出位置 X、速度 U 和时间 T。ILS 脚本传入 `hero.pos`、`hero.vel` 与 `app.usefulTotalTime`。时间以秒计，T 与 `v5` 必须共用同一时间基准。代入回放包时间需另行确认。输入缺失时保留原始记录。

```text
G = seeker.designationLagCompensationMax
dt = clamp(T − v5, −G, +G)
O = (v4 if v3 else X) + U × dt
V = v9
```

`G` 是该路径读取的配置参数。Datamine `2.63.0.47` 的 `config/gameplay.blkx:8565` 给出 `0.2` 秒。具体对局实际加载的值未确认。O 对应输出 `from`。`v4` 是可覆盖的视线基点，携带它的物理设备未确定。`filterAlpha` 与 `filterBetta` 不参与此处运算。

**点分支**（`hasDist = 1`）。`v6` 是三个小端 binary32 值，表示参考点。`v9` 为六字节，按三个小端有符号 int16 逐轴读取。编码端每轴使用 `q = trunc(clamp(x, −4000, 4000) × 32767 / 4000)`，乘法与除法各按 binary32 舍入，向零截断。解码端计算 `x = float32(q × (4000 / 32767))`。编码器只产生 `[−32767, +32767]`，从不写出 `−32768`；解码器接受任意 int16，因此 `−32768` 解出 `−4000.1220703125`。满量程为 ±4000 输入单位，该单位的物理量纲未决。V 在此分支是相对速度项。

```text
R = (U + V) × dt − O + v6
distance = max(‖R‖, 1)
los = R / distance
losOmega = (V × los) / distance
distanceRate = dot(los, V)
hasRange = true
```

叉积 `V × los` 中 V 在前。距离下限为 1，极近处 `los` 长度可小于 1。按实数运算，R 可化简为 `v6 − (v4 if v3 else X) + V × dt`。

算例取 X = (0, 0, 0)、U = (10, 0, 0)、`v3 = 0`、`v6 = (3, 4, 0)`、V = (0, 0, 0)、T − `v5` = 1 秒、G = 0.2 秒。得 dt = 0.2 秒、O = (2, 0, 0)、R = (3, 4, 0)、distance = 5、`los` = (0.6, 0.8, 0)、`point` = (5, 4, 0)。量化示例：+4000 编码为 32767，解回 +4000；+1 编码为 8，解回约 0.9765923；−1 编码为 −8，解回约 −0.9765923。

**方向分支**（`hasDist = 0`）。`v7` 与 `v9` 各为三个小端 binary32 值。V 是随时间叠加到方向上的变化项，其物理来源未确定。若 `v7` 无量纲，公式中 V 按每秒使用。

```text
D = v7 + V × dt
los = D / ‖D‖   当 ‖D‖ > float32(4e−19)，否则为零向量
losOmega = V × los
hasRange = false
distance = distanceRate = 0
```

**共同输出。** `v8` 控制 `hasDopplerSpeed`。置位时 `dopplerSpeed = −dot(los, V)`，否则数值为零。点分支中接近目标时 `distanceRate` 为负、`dopplerSpeed` 为正。`v8` 为零不能解释为测得静止。两支均写 `point = O + distance × los` 与 `vel = U + V`。无距离时 `point` 等于 O，不能用作目标位置。方向分支的 `vel` 仅记录原生加法行为。`v12` 为 `radarIllumination` 标志。原生反射表命名了记录中的 `uid` 字段，相邻的目标 ID 在该类中没有独立成员项。`targetUid` 与 `targetId` 注册在 `GuidanceDesc` 中。保留两个标识的宽度和缺省状态，不把脚本命名当作已验证的成员映射。

## 参考点外推

这里用载机快照内各条记录的 `v2` 选择公式输入。零值记录也可能提供有效参考点。推算在飞投射物的状态还需要独立的投射物标识和时间序列。

**候选公式。** 对 101404 中的比利时 F-16A 分支，先读取 [FlightModel 目标块](../flight/)。本文用 `v2` 表示目标条目第 1 步的第二个字节，`v5` 表示第 4 步的原始字按小端 binary32 重解释得到的秒数，`v6` 表示第 3 步 hasDist = 1 分支的三维点。用三个小端 binary32 读取该点 P。这是 101404 历史布局的样本检验。当前 2.63.0.50 写端发出的头部版本为 101431，并在目标尾部再追加一个可选字段，因此本检验不是指定结果构造函数的逐帧记录。

仅对目标首字节 `v1 = 2`、时间基准一致、主体第 16 步载荷长 1176 位的已观察分支做此检查。从长度字之后的第一位开始，按 MSB 优先、从零计数。要求前缀为 `100`、位 81 置位、区间 [39,48) 为 `100011000`。从 [82,178) 读取 A，从 [178,274) 读取 B，各含三个小端 binary32。P 与 v5 必须取自同一个条目。掩码组合为 {7} 或 {7,0} 时取 7，为 {1,6,0} 时取 0。其他组合保留未知。

```text
age       = packet_ms / 1000 − v5
horizon   = clamp(age, 0, 0.2)
A_est     = P + B × horizon
error     = norm(A − A_est)
```

单轴算例取 P = 100、B = 10。时间差为 0.15 秒时得到 101.5，为 0.50 秒时得到 102.0。历史检验只覆盖正时间差。上文的指定构造器使用对称限幅。无量纲增益 `filterBetta` 单独用于滤波。保留消息中的原始 A。在 `100100000` 分支的目标表冻结及恢复更新期间，该近似式失效。101345 的 AH-64A 上也无法稳定复现。

## 方向复算

**候选公式。** 在 101345 直升机前缀 `100` 的分支中，长度为 378 或 886 位且位 81 为零时，候选方向起点 p = 147；长度为 1174 位且位 81 置位时，p = 435。在 p − 64、p − 32 处各读一个 binary32 角度，在 p 处读取三分量方向，位序与字节序同上。此历史布局需使用独立读取器。

示例把 FM 位置后的第一个 32 位字解释为 `packedEuler`。全部角度使用弧度，依次用滚转、俯仰和航向旋转局部方向。可用复算结果与消息单位向量的夹角检验布局和坐标约定。其他版本应保留原始字段。

```python
from math import cos, sin, pi


def direction(packed, yaw=0.0, pitch=0.0):
    h = ((packed >> 19) & 1023) * pi / 1023
    a = ((packed >> 10) & 511) * pi / 1022
    r = (packed & 1023) * pi / 1023
    if packed & (1 << 31):
        h = -h
    if packed & (1 << 30):
        a = -a
    if packed & (1 << 29):
        r = -r
    x, u, w = cos(yaw) * cos(pitch), sin(pitch), sin(yaw) * cos(pitch)
    u, w = u * cos(r) + w * sin(r), w * cos(r) - u * sin(r)
    x, u = x * cos(a) - u * sin(a), x * sin(a) + u * cos(a)
    return x * cos(h) - w * sin(h), u, -x * sin(h) - w * cos(h)


assert direction(0) == (1.0, 0.0, 0.0)
assert abs(direction(511 << 10)[1] - 1.0) < 1e-12
assert abs(direction((511 << 10) | (1 << 30))[1] + 1.0) < 1e-12
```

## 当前构建量化

以下规则来自 2.63.0.50 成对的写端与读端代码，字段的线上布局见 [FlightModel 目标块](../flight/)。量化码本身不证明物理量纲或字段语义。

### 激光束角度码

`laserBeamMaxAngle` 使用 1 位存在标志与 u8 码，缺席为 −1.0。对有限正角度，写端使用 `q = clamp(trunc(float32(x × 255)), 0, 255)`；非正角度省略。正角度小到不足一步时仍以码 0 存在，例如 `0.001 → 0`，与缺席不同。读端解码为 `float32(q × float32(1/255))`，故 `0.5 → 127 → 约 0.498039`。角度单位未证。两端均为正时插值为 `a + (b − a) × t`；否则 `t ≤ 0.5` 取左端、`t > 0.5` 取右端，所取端非正则得到 −1。

### 归一化通道码

VR 手部子流在无启用槽时不产生 `0xd146` 载荷：写端跳过 8 位槽掩码写入，调用者随后因位数为零跳过该事件，因此线上长度为 0 字节。存在启用槽时先写非零 u8 槽掩码，每个启用槽依次复制两块各 384 位的数据，再写三个归一化 u8。有限输入编码为 `trunc(float32(clamp(x, 0, 1) × 255))`，因此 0.5 得 127，1 及更大值得 255。令 `p = popcount(mask & 3)`，则 `p > 0` 时总位数为 `8 + 792 × p`，总字节数为 `1 + 99 × p`：掩码 1、2 各 100 字节，掩码 3 为 199 字节，零掩码的线上长度为 0。读端入口的 8 位掩码读取只适用于已存在的 `0xd146` 事件。掩码 bit 0 为左手，bit 1 为右手，按左、右顺序写入。每槽的两个块为 4×3 仿射变换，三个字节依次为食指、握持、拇指。
