---
title: WRPL 协议字典
---

从[文件头与压缩流](./wire/)读取[版本号](./versions/)，解压后按[帧长、类型与时间戳](./frames/)定位包体。已知包类型时，直接按去掉时间继承位后的 `ptype` 查表。

| ptype | 字典入口 | 包体 |
| ---: | --- | --- |
| `0` | [包流结束](./frames/#control) | 空包体，停止读取。 |
| `1` | [继续读取](./frames/#control) | 空包体，读取下一帧。 |
| `2` | [FM 飞行模型字典](./fm/) | UID 条目、状态块、可选第二组 |
| `3` | [聊天与系统消息](./frames/chat/) | 发送者、正文、控制字节、两位标志、第三个字符串 |
| `4` | [Dagor MPI](./mpi/encoding/) | 对象引用 → 消息编号 → 参数区 |
| `5` | [下一分段](./frames/segment/) | 小端 u16 分段编号 |
| `6` | [ECS 实体与消息](./entities/) | 控制码 → 复制块或独立消息 |
| `7` | [回放快照](./frames/snapshot/) | 快照表 → 实体组 → 带长度的内层快照 |
| `8` | [起始记录](./frames/#control) | 按帧长确定包体边界。 |

## 按字段查找

- **FM** · [记录位序](./fm/) · [发动机槽](./fm/engines/) · [传感器](./fm/sensors/) · [目标指定 v1–v15](./fm/designation/) · [导引头状态](./fm/seeker/)
- **MPI** · [消息编号索引](./reference/mpi-index/) · [正文分帧](./framing/)
- **ECS** · [消息类](./ecs/classes/) · [组件哈希](./ecs/components/) · [模板](./ecs/templates/)

## 按问题查阅

- **弹药架还剩多少弹？** [弹药架快照](./reference/ecs-event-0x68e53f5d/)区分空槽、满槽和部分装填。满槽需要车型配置。
- **如何还原近爆位置？** [近爆视觉毁伤](./reference/ecs-event-0xb99f9703/)说明局部坐标与收件单位的关系。
- **舰船哪里进水？** 对照[进水同步](./reference/ecs-event-0x93a6ec2c/)和[破口同步](./reference/ecs-event-0xba3383c0/)的列表顺序。
- **字段能读出，含义仍待核？** [F117](./reference/mpi-0xf117/)展示布局与语义的独立评级。

## 更多主题

- [武器事件](./systems/weapon-events/) — 武器事件记录及其字段。
- [发动机](./systems/engines/) — 发动机相关记录与字段。
- [组件匹配](./ecs/component-matching/) — ECS 组件如何匹配到已知定义。

- [Python 示例](https://github.com/ShioUmiusi/WRPL-Protocol/tree/main/examples/python) — 标准库入口，包括[分帧](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/framing.py)、[反射记录](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py)、[弹药快照](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/ammo.py)、[舰船事件](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py)、[D047](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d047.py)、[F09A](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/f09a.py)、[实体 ID](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/eid.py)，以及**实验性** [F0AB](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/experimental_f0ab.py)。在 `examples/python` 下运行 `python -m unittest discover`。

[贡献与证据要求](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/CONTRIBUTING.md)
