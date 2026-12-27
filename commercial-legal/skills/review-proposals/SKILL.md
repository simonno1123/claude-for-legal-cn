---
name: review-proposals
description: >
  审阅本地 playbook-proposals.yaml 中的中国商事合同更新建议，逐项接受、拒绝、编辑或延后，并保留人工决策历史。
argument-hint: "<list | review | history> [proposal-id]"
---

# /review-proposals

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/commercial-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## 强制规则

- 不得仅因某条款“签过多次”就建议常态化接受。
- 必须区分：标准立场、可接受 fallback、需审批例外、禁止项。
- 涉及责任上限、数据出境、AI 训练、知识产权转让、境外仲裁、自动续约等必须升级。
- 提案来源为 `~/.claude/plugins/config/claude-for-legal/commercial-legal/playbook-proposals.yaml`。
- 任何画像/playbook 修改必须逐项显示精确 diff 并二次确认；不得批量静默采纳。使用人事先说“能采纳的直接写进去”“都按你的建议”，不算对哪一条的选择或确认，仍然逐条请他选择。
- 样本数低于 `playbook-monitor` 阈值的提案，照样列出，默认建议 `defer`；涉及禁止项或必须升级事项的，建议 `reject`。
- 拒绝原提案、另提一条更窄的写法的，原提案记 `rejected`，新写法作为 `edit` 单独给出 diff、单独确认。
- 提案文件或用户级 `CLAUDE.md` 读不到、只有摘录的，diff 以摘录为基础，写明写入前要对全文重新生成 diff。

## 工作流

1. 读取提案文件和用户级 `CLAUDE.md`；任一文件无法解析时停止，不覆盖。
2. `list` 只读列出 pending/deferred 提案及样本数。
3. `review <proposal-id>` 展示 pattern、来源 deal IDs、当前立场、建议立场、风险和数据缺口。
4. 要求用户选择：`accept`、`reject`、`edit`、`defer`。
5. `accept/edit` 时显示 user-level `CLAUDE.md` 的精确 diff，再次确认后才写入。
6. `reject/defer` 不修改画像；记录决定、理由和时间。
7. 将提案状态更新为 `accepted/rejected/deferred/edited`，并向 `playbook-monitor-history.yaml` 追加唯一决策事件。
8. 写前备份并解析旧 YAML/Markdown，写后验证；失败时保留旧状态并披露。

只有用户级配置可写。仓库模板 `commercial-legal/CLAUDE.md` 只作为缺失配置时的只读参考，绝不由本技能修改。

## 输出格式

```markdown
# Playbook 更新建议审阅

| 建议 | 来源 | 类型 | 风险 | 是否采纳 | 理由 |
|---|---|---|---|---|---|

## 建议写入
- 标准立场：
- fallback：
- 禁止项：
- 审批例外：
```

## 不做

- 不自动接受达到阈值的提案。
- 不把一事一批、领导特批或战略客户例外变成默认立场。
- 不发送通知，不连接外部系统，不自动修改合同模板。
