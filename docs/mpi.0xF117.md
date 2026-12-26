# mpi.0xF117 · Unknown / 功能未知

Unknown / 未知

Packet 4 → MPI → after opcode / 从编号后起算

Observed layout only / 仅适用于已验证布局

Layout / 结构 **verified** · Meaning / 语义 **unknown**

| Field / 字段 | Encoding / 编码 | Meaning / 含义 |
|---|---|---|
| tableOffset | u16le @ +0 | 14 bytes / 字段表偏移 |
| mask | u8 @ +2 | 0x0E |
| field1 | 48 bits @ +3 | Unknown / 未知 |
| field2 | 8 bits @ +9 | Unknown / 未知 |
| field3 | 32 bits @ +10 | Possible f32le / 浮点候选 |
| widthTable | 24 bits @ +14 | 17 descriptor bits and 7 unresolved bits / 位宽描述及剩余位 |

17 bytes after opcode. Receivers include tank, aircraft, ship and fortification. / 编号后 17 字节，收件实体包括坦克、飞机、舰船和工事。
The final 32 bits of field1 do not consistently resolve to a live entity. Do not infer target lock. / 字段一末 32 位无法稳定对应存续实体，不能据此判定锁定。

## Sources / 来源

- [WRPL-Unknown#0xf117](https://github.com/ShioUmiusi/WTACRP/wiki/WRPL-Unknown#0xf117)
