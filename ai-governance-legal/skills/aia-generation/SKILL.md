---
name: aia-generation
description: >
  AI 影响评估：在 security-assessment 的基础上，加上台账、公司 AI 制度和使用场景条件的对照，存成评估记录并更新台账。
argument-hint: "[系统名称、台账编号，或者 triage 结果]"
---

# /aia-generation

`security-assessment` 查法律手续和安全措施；本技能再加三样：和公司自己的制度对照、更新台账、留一份记录。公司没有台账、没有 AI 制度的，直接用 `security-assessment`，不走本技能。

1. 读画像、`ai-systems.yaml`、`use-case-registry.yaml`、公司的 AI 使用规定、以前的评估。给了编号的先读那一条。
2. 对公众的系统，按 `skills/security-assessment/SKILL.md` 做；只在内部用的，按 `references/china-ai-governance-playbook.md` 第 8、9、10 节查数据、供应商、对人作决定三样。
3. **制度对照：** 公司规定怎么说、实际怎么做、差在哪里。按 `policy-monitor` 的四类写：改做法、改规定、补规定、待查。
4. 处理个人信息要做影响评估的（个人信息保护法第55条），提醒另做，转 `/privacy-legal:pia-generation`。
5. 设了输出文件夹的，存成 `[系统名]-AI影响评估-[日期].md`；没有设的，在答复里给，并说明没有存到文件夹。
6. 更新台账的 `last_assessment`、`assessment_status`、`open_assessment_gaps`、`next_review`。不写"已上线""已批准""已备案"，除非看到凭据。

输出：标题、页眉、结论、手续表、差距表、制度对照表、台账改了什么、审阅人备注。
