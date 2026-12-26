# Contributing / 贡献指南

Use a pull request for definitions and an issue for open questions. Include the protocol layer, identifier, version scope, a reproducible check and any counterexample. Credit original authors with project, file, symbol and revision where available. Distinguish upstream projects from forks. Submit only material you have permission to publish.

请通过 PR 提交定义，通过 Issue 讨论未决问题。标注协议层、编号、版本范围、复核方法、反例和原始贡献者。同源实现不能当作独立证据。请勿上传回放、玩家信息、内部路径、样本数量、命中统计或第三方源码。

## Editorial rules / 编辑规范

- Use a stable layer-qualified ID. Preserve community aliases separately from declared names. 编号必须带协议层，社区别名与原生名称分开维护。
- Evaluate layout and meaning separately. Use unknown, hypothesis, observed, verified or confirmed. Reserve confirmed for an explicit declaration or implementation checked against wire data. 结构与语义分开评级，明确声明或实现与实际数据一致时才标为 confirmed。
- Keep version differences explicit. A changed upstream declaration triggers review. Preserve older layouts until compatibility is established. 上游变动需要复核，不直接改写历史定义。
- Keep run statistics private. Update the reference when a rule, exception or attribution changes. 仅在知识或出处变化时更新公开文档。
- Run python tools/build.py and python tools/build.py --check before submitting. Include regenerated docs in the PR. 请同时提交生成页。

## Sources / 资料来源

[War Thunder Datamine](https://github.com/gszabi99/War-Thunder-Datamine) provides game declarations. [DagorEngine](https://github.com/GaijinEntertainment/DagorEngine) provides engine context. [wrpl-acmi](https://github.com/3794432/wrpl-acmi) and its upstream [wrpl-inspector](https://github.com/maxsupermanhd/wrpl-inspector) are community implementation references. Listing a project does not attribute every definition to that project.
