---
title: 字段计算与算例
description: 应用 filterAlpha 与 filterBetta 增益，构造指定结果，检验参考点外推，并用压缩姿态角复算方向。
---

| 查找项 | 输入 | 证据 |
| --- | --- | --- |
| [滤波增益](#滤波增益) | `filterAlpha`、`filterBetta`、前态、观测、步长 | 已核对配置和引擎算法，武器调用关系待验证 |
| [FM · 指定结果构造](../../fm/designation/#指定结果构造) | 已选目标记录、调用方位置、速度与时间 | 2.63.0.50 静态路径已核验 |
| [参考点外推](#参考点外推) | `v2`、`v5`、`v6`、包时间、A 和 B | 101404 特定分支的样本候选 |
| [方向复算](#方向复算) | `packedEuler`、相对偏航角和俯仰角 | 101345 几何假设 |
| [当前构建量化](#当前构建量化) | 角度码、归一化通道值 | 2.63.0.50 读写端已核验 |

## 滤波增益

Datamine 2.63.0.47 中，AS-30L 和 AGM-114K 的激光导引头配置均给出 `filterAlpha = 0.85`、`filterBetta = 0.2`。保留原键名拼写，使用前核对武器及配置版本。Dagor 通用滤波器中的两个增益均无量纲。具体武器与该函数之间仍缺直接调用证据。本滤波器不参与FM 字典中的的指定结果构造。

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

[FM · 指定结果构造](../../fm/designation/#指定结果构造)

## 参考点外推

这里用载机快照内各条记录的 `v2` 选择公式输入。零值记录也可能提供有效参考点。推算在飞投射物的状态还需要独立的投射物标识和时间序列。

**候选公式。** 对 101404 中的比利时 F-16A 分支，先读取 [FlightModel 目标块](../../fm/designation/)。本文用 `v2` 表示目标条目第 1 步的第二个字节，`v5` 表示第 4 步的原始字按小端 binary32 重解释得到的秒数，`v6` 表示第 3 步 hasDist = 1 分支的三维点。用三个小端 binary32 读取该点 P。这是 101404 历史布局的样本检验。当前 2.63.0.50 写端发出的头部版本为 101431，并在目标尾部再追加一个可选字段，因此本检验不是指定结果构造函数的逐帧记录。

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

### 激光束角度码

[FM · 激光束角度码](../../fm/designation/#激光束角度码)

### 归一化通道码

VR 手部子流在无启用槽时不产生 `0xd146` 载荷：写端跳过 8 位槽掩码写入，调用者随后因位数为零跳过该事件，因此线上长度为 0 字节。存在启用槽时先写非零 u8 槽掩码，每个启用槽依次复制两块各 384 位的数据，再写三个归一化 u8。有限输入编码为 `trunc(float32(clamp(x, 0, 1) × 255))`，因此 0.5 得 127，1 及更大值得 255。令 `p = popcount(mask & 3)`，则 `p > 0` 时总位数为 `8 + 792 × p`，总字节数为 `1 + 99 × p`：掩码 1、2 各 100 字节，掩码 3 为 199 字节，零掩码的线上长度为 0。读端入口的 8 位掩码读取只适用于已存在的 `0xd146` 事件。掩码 bit 0 为左手，bit 1 为右手，按左、右顺序写入。每槽的两个块为 4×3 仿射变换，三个字节依次为食指、握持、拇指。
