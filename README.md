# War Thunder Replay Protocol Reference

[English](https://shioumiusi.github.io/WRPL-Protocol/en/) · [中文](https://shioumiusi.github.io/WRPL-Protocol/zh-cn/) · [Contributing](CONTRIBUTING.md)

Community documentation for reading War Thunder replay files offline. Search by packet type, MPI identifier, ECS event or field.

战争雷霆回放协议社区参考手册。按协议层、消息编号和字段检索，结构与功能分别评级。欢迎通过 PR 补充已验证的布局、社区别名和反例。

Flight reconstruction: [FlightModel snapshots and second-group boundaries](https://shioumiusi.github.io/WRPL-Protocol/en/reconstruction/flight/) · [FlightModel 快照与第二组边界](https://shioumiusi.github.io/WRPL-Protocol/zh-cn/reconstruction/flight/)

## Local development / 本地开发

Use Node.js 24 and Python 3.10+ from the repository root.

```sh
npm ci
npm run dev
```

Run `npm run build` to generate the Starlight site with Pagefind search. Preview it with `npm run preview`. GitHub Actions publishes the site from main.

- [Definitions](definitions/) — edit the JSON source for generated field pages. 字段页由 JSON 生成。
- [Guides](src/content/docs/) — edit paired English and Simplified Chinese Markdown guides. 指南按语言分别维护。
- [Generator](tools/build.py) — run `python tools/build.py --check` after building to check the generated pages. 构建后校验生成结果。

## Python examples / Python 示例

Standard-library entrypoints are in [`examples/python/`](examples/python/). They accept caller-supplied bytes, and `f09a.py` takes a caller-supplied LZ4 callback. Run the synthetic tests from that directory with `python -m unittest discover`.

标准库示例入口位于 [`examples/python/`](examples/python/)。它们接收调用方提供的字节，其中 `f09a.py` 由调用方注入 LZ4 回调。进入该目录后运行 `python -m unittest discover` 执行合成测试。

- [`framing.py`](examples/python/framing.py) — decompressed packet framing and timestamp restoration. 已解压包流的分帧与时间戳还原。
- [`reflection.py`](examples/python/reflection.py) — reflection record fields, widths and padding. 反射记录的字段、位宽与填充。
- [`ammo.py`](examples/python/ammo.py) — ammunition snapshot substreams. 弹药快照子流。
- [`naval.py`](examples/python/naval.py) — naval event payloads and list layouts. 舰船事件载荷与列表布局。
- [`d047.py`](examples/python/d047.py) — D047 engine-slot array bodies. D047 发动机槽数组正文。
- [`f09a.py`](examples/python/f09a.py) — F09A framing and plain deltas with a bounded LZ4 callback. F09A 分帧与原文增量，使用受限的 LZ4 回调。
- [`eid.py`](examples/python/eid.py) — ECS wire entity IDs and MPI object references. ECS 线路实体 ID 与 MPI 对象引用。
- [`experimental_f0ab.py`](examples/python/experimental_f0ab.py) — **experimental** F0AB candidate-record reader, a working hypothesis without prospective blind validation. **实验性** F0AB 候选记录读取器，仅属工作假设，未经前瞻性盲验。

Each reader has a copyable synthetic example in the paired English and Simplified Chinese guides. 每个读取器都在成对的英文与简体中文指南中提供了可直接复制的合成示例。
