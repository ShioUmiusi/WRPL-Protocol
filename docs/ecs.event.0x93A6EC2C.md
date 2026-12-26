# ecs.event.0x93A6EC2C · Ship flooding / 舰船进水同步

EventShipWaterNetSync

Packet 6 → 0x20/0x21 → 0x82 → nested bitstream / 嵌套位流

Observed layout only / 仅适用于已验证布局

Layout / 结构 **verified** · Meaning / 语义 **confirmed**

| Field / 字段 | Encoding / 编码 | Meaning / 含义 |
|---|---|---|
| eventType | u32le | FNV-1a of event name / 事件名哈希 |
| unitVersion | u8 | Unit version / 单位版本 |
| coverPartsWaterAndBalance | compressed count + f32le[2N] | All x values then all y values / 先全部 x，后全部 y |

Receiver: ship. Reject an odd element count. N is the part count. / 收件实体为舰船。元素数须为偶数，N 为部位数。

## Sources / 来源

- [ship_events.das#L78-L87](https://github.com/gszabi99/War-Thunder-Datamine/blob/6142de74d1e9a7125f0fd7e6517d4af7411db29e/game.vromfs.bin_u/gamecommon/unit/ship_events.das#L78-L87)
- [ship_breaches.das#L852-L925](https://github.com/gszabi99/War-Thunder-Datamine/blob/6142de74d1e9a7125f0fd7e6517d4af7411db29e/game.vromfs.bin_u/gamecommon/unit/ship_breaches.das#L852-L925)
