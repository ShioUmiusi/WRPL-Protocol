# War Thunder Replay Protocol Reference

[English](https://shioumiusi.github.io/WRPL-Protocol/en/) · [中文](https://shioumiusi.github.io/WRPL-Protocol/zh-cn/) · [Contributing](CONTRIBUTING.md)

Community documentation for reading War Thunder replay files offline. Search by packet type, MPI identifier, ECS event or field. Maintained independently of [WTACRP](https://github.com/ShioUmiusi/WTACRP).

战争雷霆回放协议社区参考手册。按协议层、消息编号和字段检索，结构与功能分别评级。欢迎通过 PR 补充已验证的布局、社区别名和反例。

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
