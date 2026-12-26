---
title: ECS 实体与消息
---

以下类头按 `101404`、`101421` 布局解释。[版本 101431](../versions/) 中的 `0x88` 可承载脚本事件。

去掉类型 6 的包头后，从 `+0` 读取控制字节。下表偏移均从该字节起算。

| 操作 | 未压缩 | LZ4 块起点 |
| --- | --- | --- |
| 创建 | `0x24`，正文从 `+1` 开始 | `0x25`，从 `+1` 开始 |
| 复制 | `0x22`，正文从 `+5` 开始 | `0x23`，从 `+5` 开始 |
| 独立消息 | `0x20` | `0x21`，紧随类头 |

## 服务器 EID

先按小端 u16 读取 `f`，按表中顺序取首个匹配分支。四字节分支将包含前两字节的完整 EID 按小端 u32 读作 `v`。

| 条件 | 字节数 | 索引 | 代际 |
| --- | ---: | --- | --- |
| `f & 1` | 2 | `f >>> 2` | `(f >>> 1) & 1` |
| `f & 2` | 3 | `f >>> 2` | `thirdByte + 2` |
| 其余 | 4 | `(v >>> 2) & 0xFFFFF` | `v >>> 22` |

就这套编码而言，版本 `101404`、`101421`、`101431` 共用同一组分支。其他文档中的版本差异涉及类头、事件分派和载荷布局。二字节与三字节分支已有回放流量验证。四字节分支仅由源码实现和合成向量验证，本文不将其表述为回放实证。四字节线上 EID 的索引为 20 位，代际位于高位。Dagor 内存中的 `EntityId` 与 MPI 扩展值采用另一种排布，以 `(index << 10) | generation` 打包 22 位索引和 10 位代际。线上与内存两套排布应分开处理。

## 生命周期

每局新建活动实体表，以 `(index, generation)` 为键。按录制顺序处理，同一时间戳内也保留原始包序。

- **创建** — 从解压后的正文或原文读取条数 `u8 + 1`。每条依次为 EID、ULEB128 字节长度和实体块。块首是 ULEB128 模板编号。登记 EID，即使组件解码失败，也按声明长度跳到块尾。
- **模板** — 首次遇到模板时，读取名称、小端 u16 组件数和各个 ULEB128 组件索引。每个新索引后保留两个 u32 原值。本局内复用已读定义。
- **销毁** — `0x26` 在 `+1` 读取条数 `u8 + 1`，从 `+2` 起逐个读取完整 EID 并从活动表移除。

## 复制流

1. 从还原后的正文读取 16 位序号。实体存在位为零时结束，为一时读取服务器 EID 和 ULEB128 字节长度 `n`。
2. 计算块尾 `end = currentBit + 8 * n`。在块内循环读取组件存在位。为一时读取 ULEB128 服务器组件索引，核对该活动实体的模板，再按类型读取值。为零时组件列表结束。
3. 块尾允许不足八位的填充。若值解码失败，跳到已校验的块尾。直接从 `end` 读取下一实体存在位，不做字节对齐。声明长度超出父流时拒绝该块。

## 独立消息

从 `+1` 读取收件 EID，再保留完整的类头字节，包括校验位和可能的补齐位。按收件模板和协议版本解释载荷。收件实体可能与事件来源或目标不同。此处的 `0x22` 表示类头。

原始类头为 `0x12`、`0x18`、`0x22`、`0x5A`、`0x6A`、`0x82` 时，从还原后的载荷起点读取嵌套位流。`bomb` 的 `0x14`、`0x30` 先保留五字节载荷，再读位流。

读取 ULEB128 有效位数 `n`，对齐到字节边界，父流跨过 `ceil(n / 8)` 字节。子流只读前 `n` 位。字节内从高位向低位读，定宽多字节标量按小端还原。

## Python 参考读取器

[`eid.py`](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/eid.py) 仅依赖标准库，读取服务器 EID 和类型 4 的 MPI 对象引用。[`test_eid.py`](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_eid.py) 只含合成测试。在 `examples/python` 下运行 `python -m unittest discover`。

```python
from eid import BitCursor, decode_mpi_object_ref, decode_server_eid

entity = decode_server_eid(BitCursor(bytes.fromhex("05 00")))
assert (entity["form"], entity["index"], entity["generation"]) == ("2", 1, 0)

reference = decode_mpi_object_ref(BitCursor(bytes.fromhex("ff 07 80 30")))
assert (reference["kind"], reference["index"], reference["generation"]) == ("extended", 6, 0)
```
