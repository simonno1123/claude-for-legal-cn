# 记录：claim-basis 只读副本升级到 v0.4.0

- 所有者 2026-12-11 指示"统一合并掉，尽快实现统一"，据此立项并确认升级。
- 上游：`simonno1123/claim-basis-cn` 标签 `v0.4.0`，提交 `c24d8abe4f697b502501230bc449164b47609103`。10 个副本文件整体替换，字节与上游一致，SHA-256 已更新于 `VENDORED.md`。
- 差异比对（v0.3.0 → v0.4.0，副本范围内）：只有 `METHOD.md` 第 8 步（调用方已有依据清单的不再检索）、`06-data-interface.md`（数据层规则）、`07-output-format.md`（状态由六种改为七种）、`tests/regression-cases.md`（验证记录）有变化；方法本体 `01`—`05` 未变。
- 不兼容变更：新增状态"未检索"。处理：`VENDORED.md` 覆盖规则第 1 项改为七种状态均不作为可引用依据；`references/legal-source-rules.md` 第七节对应表已含"未检索"。
- 回归：本仓库不执行副本第 8 步和 06 的数据层检索，方法本体未变，故不重跑 claim-chart 试跑；上游 0.4.0 已完成北大法宝数据层验证（见上游 `tests/data-layer/2026-12-pkulaw/`）。
