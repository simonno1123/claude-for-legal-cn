---
name: international-expansion
description: >
  Phase 2 reference stub for cross-border employment expansion. Not user-invocable in Phase 1; retained only to prevent old offshore employer and entity-planning logic from loading.
user-invocable: false
---

# International Expansion - Phase 2 Stub

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## Status

This reference skill is suspended for the China Mainland employment-law Phase 1 release.

Do not use the original international expansion framework, offshore employer/entity decision tree, foreign parent company assumptions, permanent establishment prompts, or foreign employment-law checklists as substantive guidance for China Mainland employment-law work.

## Safe behavior

If loaded by another skill, respond in Chinese:

> 涉外用工/境外雇佣扩张属于 Phase 2 暂缓能力。本模块不输出 EOR、境外实体设立、境外劳动法、税务或移民结论。请由目标法域当地律师、税务顾问和移民顾问确认；本工具仅可整理用户提供的待核对问题清单。

## Allowed output

- 目标国家/地区、岗位、人数、时间表；
- 已有外部顾问和待确认事项；
- 中国员工外派、跨境数据、个税、社保、签证等问题清单；
- 明确标注目标法域的实体法律结论待当地专业人士确认；中国一侧的问题（外派、国内社保公积金、个税、员工个人信息出境）按 `expansion-kickoff` 的分栏，交中国执业律师或企业法务。
