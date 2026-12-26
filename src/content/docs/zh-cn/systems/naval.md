---
title: 舰船进水与破口重建
---

按局和包序解析收件完整 EID，确认该时刻实体存续且模板为 `ship`。在解压后的 `0x82` 有效位流内读小端 `eventType:u32`，再读 `unitVersion:u8`。保留版本，按实体生命周期分别保存两类快照。同毫秒以包序为准。

每个列表都有独立的压缩整数计数。按实际编码宽度读取，检查计数、剩余位数、浮点有限性和有效位流终点，全部通过后再替换对应快照。

## 进水量

`0x93A6EC2C` · `EventShipWaterNetSync`

计数为小端 `f32` 元素数，必须为偶数 `2N`。前半段为所有部位的 x，后半段为所有 y。部位 i 取 `(values[i], values[N+i])`。例如 `[x0,x1,y0,y1]` 的首对为 `(x0,y0)`。每次从计数求 N。

## 破口

`0xBA3383C0` · `EventShipBreachesNetSync`

依次读完整列表，再按同一下标 i 合并。第一表计向量，后两表计标量。

|计数|元素|第 i 个破口的字段顺序|
|---|---|---|
|N|4 × f32|位置 x、y、z，大小|
|3N|i32|从 3i 起取破口 ID、打包部件 ID、覆盖区 ID|
|3N|f32|从 3i 起取待修复量、已漏入量、深度系数|

同一舰船生命周期内按破口 ID 比较相邻快照。首次观测建立基线，重复 ID 更新状态，三个零计数清空当前破口表。缺包时保留未知区间，消息条数不能代表新增破口数。

仅当各计数都占一字节时，含事件类型的有效位长分别为进水 `48 + 64N`、破口 `64 + 320N`。计数变宽时按实际位宽重算。

## Python 读取器

仓库提供仅依赖标准库的读取器，输入为一条完整、已解压的舰船事件有效位载荷。载荷从 `eventType:u32` 开始，包含 `unitVersion:u8` 及全部已编码列表。在 `examples/python` 中可这样导入：

```python
import struct
from naval import decode_naval_event

# 合成进水快照：两个部位，单位版本为 7。
payload = (
    struct.pack("<IB", 0x93A6EC2C, 7)
    + b"\x04"
    + struct.pack("<4f", 1.5, -2.25, 3.5, 4.0)
)
snapshot = decode_naval_event(payload)
print(snapshot["parts"])       # [[1.5, 3.5], [-2.25, 4.0]]
print(snapshot["valid_bits"])  # 176
```

畸形载荷会抛出 `NavalDecodeError`，其 `code` 指出未通过的结构检查。读取器原样保留 `unitVersion`，并报告精确的有效位长。

从 `examples/python` 运行合成测试：

```text
python -m unittest test_naval
```

文件：[舰船事件读取器](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py) · [合成测试](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_naval.py)。
