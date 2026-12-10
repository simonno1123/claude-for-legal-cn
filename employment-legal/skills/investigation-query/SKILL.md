---
name: investigation-query
description: >
  Ask questions against an open investigation log — what witnesses said, where
  accounts conflict, what gaps exist, what the strongest evidence is on each
  issue. Use when the attorney needs to query the investigation record without
  re-reading every entry.
argument-hint: "[matter name] [question]"
---
<!-- CHINA_LOCALIZATION_START -->
## 中国法域与引用规则（强制）

- 默认法域为中华人民共和国大陆地区法律；不得默认套用美国法、州法、普通法或欧盟法框架。
- 引述中国法律法规时，必须标注法律全称/缩略 + 条文序号（条/款/项）；无法确认时写 `[法条待查证]`，并停止编造式引用。
- 区分法律、行政法规、部门规章、司法解释、地方性法规、规范性文件、指导案例/典型案例的效力层级。
- 涉及地方差异（最低工资、社保、公积金、产假、监管口径、法院管辖等）时，必须标注适用省/市及 `[地方规定 — 待查证]`。
- 输出均为中文法律工作初稿，供执业律师或企业法务审阅；涉及发送、签署、备案、申报、起诉、仲裁、解除劳动合同等后果性动作前，必须设置人工确认门。
<!-- CHINA_LOCALIZATION_END -->


# /investigation-query

Answers questions against the investigation log — what witnesses said,
where accounts conflict, what gaps exist, what the strongest evidence is
on each issue.

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## Instructions

1. Load the `internal-investigation` reference skill and run Mode 3 (Query).
2. Always cite log entry IDs in the answer.
3. If the log contains nothing relevant to the question, say so explicitly —
   "I have not seen any information on [topic] in this investigation log
   ([N] entries reviewed)" — and offer to flag it as a gap.

## Examples

```
/employment-legal:investigation-query [matter name]
What did the respondent say about the December team dinner?
```

```
/employment-legal:investigation-query [matter name]
Where do the complainant's and respondent's accounts conflict?
```

```
/employment-legal:investigation-query [matter name]
What do we still need?
```

> Detailed log-query process, citation rules, and gap-flagging templates live
> in the `internal-investigation` reference skill — load it before doing
> substantive work.
