---
title: 弹药架、装填与后勤
---

## 槽位快照

在 `0x82` 中读取小端 `eventType:u32`。`0x68E53F5D`（`EventAmmoStowageNetSync`）后只有一个嵌套位流。用无符号变长整数读取有效位数，对齐后限定子流。字节内从高位读，布尔值占一位，之后不对齐。子流里的计数和弹数用有符号变长整数，按 ZigZag 解码。直接使用无符号值会错读列表长度。

1. 读架数。每架读 `isReplenishing:bool`，仅为真时读补给剩余时间 `f32`。
2. 全部架读完后读一次槽数。每槽先读 `isEmpty:bool`，为空则记零并进入下一槽。
3. 非空时读本单位弹种索引 `u8` 和 `isFull:bool`。满槽按对应型号与槽位容量还原，容量未知则只标满。仅部分装填时读取显式弹数。

检查计数非负并恰好读至有效位终点。按局、完整收件 EID、生命周期、槽序号更新，保留同毫秒包序。重复快照不能累计成射击次数，快照频率也不能证明锁定。

## Python 读取器

仓库提供仅依赖标准库的读取器，输入为一个 `0x68E53F5D` 事件载荷。在 `examples/python` 中可这样导入：

```python
from ammo import decode_event

payload = bytes.fromhex("5d 3f e5 68 22 00 02 03 86 80")
snapshot = decode_event(payload)
print(snapshot["slots"][0]["state"])   # partial
print(snapshot["slots"][0]["rounds"])  # 13
```

该合成载荷含一个部分装填槽，弹种索引为 7。畸形输入会抛出 `AmmoDecodeError`。架数与槽数采用 `100000` 项的解析器保护上限。传入 `capacities={ordinal: capacity}` 可还原满槽弹数；若已知外层事件位长，可传入 `outer_bits`。不超过七位的非零外层尾位记入 `warnings`，不判作字段解析失败。

从 `examples/python` 运行合成测试：

```text
python -m unittest discover
```

文件：[弹药架读取器](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/ammo.py) · [合成测试](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_ammo.py)。

## 装填与补给事件

|类型及声明|类型后字段|含类型位数|
|---|---|---|
|`0x0BB08A3B` · `CmdAmmoStowageForceReloadGun`|`stowageId:i32`|64|
|`0x41D8DEA8` · `EventAmmoStowageNetSyncReplanishmentReset`|`stowageId:i32`, `endTime:f32`|96|

按同一实体生命周期和架 ID 记录命令与结束时间重置。保留声明拼写。结束时刻与剩余时长分别保存。用后续槽位快照核实装填结果。

## MPI 后勤序列

按局和编号前的完整对象头分组，按包序处理。正文从编号后算起。`D046` 装填正文 8 字节，宽度表偏移 7、掩码 `06`，`+3/+5` 各为小端 `u16`，暂称组和索引。遇到空正文补给 `F054` 时回查同毫秒之前的全部同对象 `D046`，同组相邻索引递增一可作核对。允许多条或无匹配。枪位、弹数和反向必然关联均未证实。

跨毫秒配对空正文 `F075` 与 5 字节 `F077`，允许其他消息穿插。起止语义来自顺序推断。`F077` 宽度表偏移 4、掩码 `02`，取 `+3 u8`，从低到高按置位顺序核对以下空正文通知。

- 0 · `F033` 维修
- 1 · `F054` 补给
- 2 · `F0F9` 加油

选中动作后还固定追加 `F033`，再到 `F077`。码 0 仍有尾部 `F033`，码 1 会出现两次。码 4、6 未核实。序列外也有维修和补给通知。单条通知无法证明维修完成，起止间隔也不能直接换算实际补给耗时或数量。
