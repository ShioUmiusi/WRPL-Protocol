---
title: 战争雷霆回放协议参考
---
从文件偏移开始解析 WRPL，或按编号查找单条消息。按 **Ctrl + K** 可搜索事件名、十六进制编号和字段。

[配置与回放对照](./datamine/) · [MPI 编号索引](./reference/mpi-index/) · [ECS 消息类](./ecs/classes/) · [组件哈希](./ecs/components/) · [战场重建](./reconstruction/identity/) · [研究领域](./research-fields/) · [待核问题](./research/)

## 解析顺序

1. [文件、分帧与 MPI 编码](./wire/) — 定位压缩流、恢复时间戳、读取包类型。
2. [MPI 消息](./mpi/) — 读取类型 4 的对象引用与字段表，核对功能依据。
3. [ECS 实体与消息](./entities/) — 跟踪完整 EID，区分复制块和独立消息。

## 按问题查阅

- **弹药架还剩多少弹？** [弹药架快照](./reference/ecs-event-0x68e53f5d/)区分空槽、满槽和部分装填。满槽需要车型配置。
- **如何还原近爆位置？** [近爆视觉毁伤](./reference/ecs-event-0xb99f9703/)说明局部坐标与收件单位的关系。
- **舰船哪里进水？** 对照[进水同步](./reference/ecs-event-0x93a6ec2c/)和[破口同步](./reference/ecs-event-0xba3383c0/)的列表顺序。
- **字段能读出，含义仍待核？** [F117](./reference/mpi-0xf117/)展示布局与语义的独立评级。

## 更多主题

- [武器事件](./systems/weapon-events/) — 武器事件记录及其字段。
- [发动机](./systems/engines/) — 发动机相关记录与字段。
- [组件匹配](./ecs/component-matching/) — ECS 组件如何匹配到已知定义。
- [FlightModel 快照](./reconstruction/flight/) — 位打包的 FlightModel 记录与可选第二组边界。
- [Python 示例](https://github.com/ShioUmiusi/WRPL-Protocol/tree/main/examples/python) — 标准库入口，包括[分帧](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/framing.py)、[反射记录](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/reflection.py)、[弹药快照](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/ammo.py)、[舰船事件](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py)、[D047](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d047.py)、[F09A](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/f09a.py)、[实体 ID](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/eid.py)，以及**实验性** [F0AB](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/experimental_f0ab.py)。在 `examples/python` 下运行 `python -m unittest discover`。

[贡献与证据要求](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/CONTRIBUTING.md)
