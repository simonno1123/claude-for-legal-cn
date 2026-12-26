---
name: gap-surfacer
description: >
  参考：整改台账和征求意见台账的字段、状态、提醒和人工确认。供 gaps、comments、policy-diff、reg-feed-watcher 共用。
argument-hint: "[台账 | 筛选条件]"
user-invocable: false
---

# /gap-surfacer

几个技能共用的台账规则。怎样排先后、什么时候能关、谁能接受风险，见 `references/china-regulatory-playbook.md` 第 13 节，这里只写字段和状态。

空台账和例子：本技能的 `references/gap-tracker.yaml`、`references/comment-tracker.yaml`。

## 整改台账

默认 `~/.claude/plugins/config/claude-for-legal/regulatory-legal/gap-tracker.yaml`。

```yaml
gaps:
  - id: GAP-001
    requirement: "[具体要求]"
    regulation: "[文件名称和第几条；公司自己的要求写'内部要求']"
    source_level: "[法律/行政法规/地方性法规/部门规章/地方政府规章/规范性文件/机关文书/监管问答/内部要求]"
    source_tag: "[官方来源/商业数据库/用户提供/企业制度库/模型知识]"
    verification: "[已核对/律师已确认/待核对]"
    effective_date: "[规定的施行日期 或 null]"
    policy_affected: "[制度、合同、话术的名称，或者'要新建']"
    gap_type: "partial" # none | partial | full | new-policy | watch
    severity: "unassessed" # always_material | review_worthy | fyi | unassessed
    owner: "[负责人 或 unassigned]"
    opened: "2026-07-04"
    due: "2026-08-01"
    due_basis: "statutory" # statutory（法律或者机关文书定的） | internal（公司定的）
    status: "open" # open | in-progress | closed | risk-accepted | not-applicable | merged
    notified: false
    evidence: ""
    resolution: ""
    closed_at: null
    accepted_by: ""
    accepted_authority: ""
    accepted_rationale: ""
    accepted_at: null
    accepted_until: null # 接受到哪天
    review_date: null # 哪天复核
    interim_controls: "" # 期间怎样控制风险、批准的条件
    review_trigger: ""
    notes: ""
```

- 旧台账只有 `status_verified: true/false` 的照样读：`true` 当作"已核对"，`false` 当作"待核对"。缺的字段按空值显示，不擅自补。
- 用户自己的台账字段不同的，不改他的格式。
- 编号重复的，写入以前先提醒。

## 征求意见台账

默认 `~/.claude/plugins/config/claude-for-legal/regulatory-legal/comment-tracker.yaml`。只登记**正在公开征求意见**的文件。

```yaml
comments:
  - id: CMT-001
    document: "[征求意见稿名称]"
    regulator: "[发布机关]"
    level: "[拟以什么形式发布：法律/行政法规/部门规章/地方性法规/地方政府规章/规范性文件]"
    summary: "[拟调整什么]"
    official_link: "[官方链接]"
    comment_deadline: "2026-08-01"
    detected: "2026-07-04"
    decision: "undecided" # undecided | submit | not-submit | submitted | waived
    owner: "[谁决定]"
    notified: false
    rationale: ""
    submitted_at: null
    notes: ""
```

## 给用户看的说法

| 台账里 | 写给用户 |
|---|---|
| `open` / `in-progress` | 还没做完 / 正在做 |
| 期限已过，`statutory` | **已超过法定期限** |
| 期限已过，`internal` | 已超过公司期限；规定已经施行的，前面加"现在就该做到" |
| 30 日以内到期 | 快到期 |
| `watch` | 关注（草案、趋势），不算逾期 |
| `closed` / `risk-accepted` | 已关闭 / 已接受风险 |
| `not-applicable` / `merged` | 不适用 / 已合并到某某 |

**有发布机关和条号、只是来源待核对，期限又到了的，照样放进"已超过"或者"快到期"，** 旁边写"依据待核对"，不藏进"关注"。

## 提醒

没有消息工具的，列出"要人工提醒谁"。有工具的，先给用户看内容和收件人，同意以后再发。不自动对外发送、提交、关闭。
