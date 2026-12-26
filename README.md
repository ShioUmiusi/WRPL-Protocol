# War Thunder Replay Protocol Reference

[中文](#中文) · [Protocol index](docs/Home.md) · [Contributing](CONTRIBUTING.md)

An independent community reference for reading War Thunder replay files offline. Look up a wire identifier, inspect its fields and find the evidence behind each interpretation. The project is maintained separately from [WTACRP](https://github.com/ShioUmiusi/WTACRP) and is not affiliated with Gaijin.

Start with [ship flooding](docs/ecs.event.0x93A6EC2C.md) for a decoded event or [F117](docs/mpi.0xF117.md) for a known layout with unresolved semantics. The initial catalog is deliberately partial.

## 中文

本仓库汇集 War Thunder 回放协议的社区研究。通过[协议索引](docs/Home.md)查询编号、字段、证据和未决问题。收录范围仍在扩展。欢迎补充其他解析器采用的名称、实现出处和有效反例。

## Build / 构建

The JSON files in **definitions/** are the source of truth. Run **python tools/build.py** to validate and regenerate the bilingual reference. Run **python tools/build.py --check** to detect stale pages. Python 3.10+ is sufficient. No replay files or network access are required.

协议定义采用 JSON。运行上述命令即可离线校验并生成文档。使用 python tools/build.py --wiki 生成待发布的 Wiki 页面。请勿手改生成页。
