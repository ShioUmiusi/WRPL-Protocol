# ecs.event.0xBA3383C0 · Ship breaches / 舰船破口同步

EventShipBreachesNetSync

Packet 6 → 0x20/0x21 → 0x82 → nested bitstream / 嵌套位流

Observed layout only / 仅适用于已验证布局

Layout / 结构 **verified** · Meaning / 语义 **confirmed**

| Field / 字段 | Encoding / 编码 | Meaning / 含义 |
|---|---|---|
| eventType | u32le | FNV-1a of event name / 事件名哈希 |
| unitVersion | u8 | Unit version / 单位版本 |
| breachesPosAndSize | compressed count + Point4[N] | x, y, z, size (f32le) / 坐标和大小 |
| breachesIds | compressed count + i32le[3N] | ID, packed part ID, cover ID / 破口、打包部件和覆盖区编号 |
| breachesRepairProgress | compressed count + f32le[3N] | Amount to repair, leaked amount, depth scale / 待修复量、已漏入量、深度系数 |

Receiver: ship. Each list carries its own element count. N may be zero. / 收件实体为舰船。各列表独立计数，零破口快照有效。

## Sources / 来源

- [ship_events.das#L78-L87](https://github.com/gszabi99/War-Thunder-Datamine/blob/6142de74d1e9a7125f0fd7e6517d4af7411db29e/game.vromfs.bin_u/gamecommon/unit/ship_events.das#L78-L87)
- [ship_breaches.das#L852-L925](https://github.com/gszabi99/War-Thunder-Datamine/blob/6142de74d1e9a7125f0fd7e6517d4af7411db29e/game.vromfs.bin_u/gamecommon/unit/ship_breaches.das#L852-L925)
