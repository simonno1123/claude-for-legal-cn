---
name: customize
description: >
  局部更新 AI 治理画像：负责人、审批、手续状态、采购底线、允许的用法、输出设置，并列出受影响、要重新看的台账条目。
argument-hint: "[要更新的内容]"
---

# /customize

改的是 `cold-start-interview` 建的那一份画像，不另建：

`~/.claude/plugins/config/claude-for-legal/ai-governance-legal/CLAUDE.md`

还没有画像的，建议先用 `/ai-governance-legal:cold-start-interview`；用户只想记一两项的，建一份只含这几项的。

1. 读画像和有关的台账。
2. 列出：哪一项、原来、改成什么、影响哪些条目。
3. 用户确认以后写入。
4. 受影响的系统、场景、供应商标成要重新看，**不直接改它们的结论。**

| 改了什么 | 接着看什么 |
|---|---|
| 不允许的用法、上线条件 | `use-case-registry.yaml` 里相关的条目 |
| 采购底线 | 已经审过的合同 |
| 备案号、许可证、等级保护状态 | `ai-systems.yaml` 里相关的系统 |
| 换了模型、加了功能、下线 | 做过算法备案的，变更十个工作日、注销二十个工作日；只办过登记的，问属地。用 `/ai-governance-legal:ai-inventory` 记下来 |
| 自查设置 | 不改上一次自查日期 |

输出：标题、页眉（按 `CLAUDE.md`）；改动表；要重新看的条目；备注放文末。
