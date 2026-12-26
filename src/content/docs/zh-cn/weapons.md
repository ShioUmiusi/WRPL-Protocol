---
title: 武器构造与位置批次
---

按完整 EID 和生命周期关联构造、位置批次与独立状态。包序决定同一时间戳下实体是否存续。

## 构造前缀

在 bomb 和 rocket 组件内依次读取变长武器编号、两个服务器 EID、一个标志字节和 99 字节固定区。首个引用可指向来源实体。以下偏移相对固定区起点。

| 偏移 | 编码 | 含义 |
| --- | --- | --- |
| +4、+6 | 各 u16 | 挂载组合编号与分类候选 |
| +8 | 3 × f32 | 构造位置 XYZ，米 |
| +20 | 4 × f32 | 姿态四元数 |
| +36 | 3 × f32 | 速度候选，米每秒 |

## F0DB 位置批次

类型 4 包体前缀为 `02 58 DB F0` 时，打开按位计长的嵌套流。按顺序读取 rocket、bomb 和用途待核的第三组。每组先读 u8 条数。每条依次读一位 branch、一位 omitTail、未对齐 u32 实体引用、一位 raw。

实体索引为 `entity >>> 10`，代际为 `entity & 1023`。raw 置位时位置为三个 f32，否则读取两个小端 u32。

```js
const ix = c1 >>> 10;
const iy = ((c1 & 1023) << 10) + (c2 >>> 22);
const iz = c2 & 4194303;
const x = (ix / 2097152 - 1) * 15000;
const y = (iy / 524288 - 1) * 15000;
const z = (iz / 2097152 - 1) * 15000;
```

omitTail 为零时，读取一个变长标量、三个 u32、六个 u16，再读一位，置位时追加 u16。随后读取 u8 标志，低四位从低到高每个置位对应一个变长标量。

- branch 为零时，继续读 u32 和一位，再读 u16 位长并跳过对应位数。
- branch 为一时再读一位。置位的扩展布局待核，遇到该分支时隔离整包。

## 鱼雷与发射平台

沿挂载预设的 `blk` 引用进入 `gamedata/weapons/torpedoes/`。下列配置均使用 `torpedoGun = true` 和 `torpedo.bulletType = torpedo`。

| 平台 | 预设 | 鱼雷配置 |
|---|---|---|
| 航空 | `tbd_1_mk13_torpedo` | `us_mk13_torpedo` |
| 水面舰艇 | `it_p493_freccia_torpedoes` | `it_533mm_si270_tipo_l_torpedo` |
| 潜艇 | `us_sub_dolphin_default` | `us_533mm_21in_mark14_mod3_torpedo` |

ECS 的 `torpedo` 模板继承 `shell`。按发射实体和挂载识别平台，按鱼雷实体跟踪航行。`torpedo__syncWaterEntryTime` 与 `torpedo__syncCourseDistTraveled` 可作为跨平台比对点。潜艇的发射深度限制和水下发射效果属于平台与预设配置。潜射分支的初始化和同步布局待回放验证。
