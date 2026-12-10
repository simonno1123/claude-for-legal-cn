---
name: client-intake
description: >
  中国法律诊所当事人接待与初筛。执行案由路由、冲突检查、法援资格初核、
  风险分流、期限识别和导师/律师复核交接。
argument-hint: "[案情摘要] [--new | --update]"
---

# /legal-clinic:client-intake

## Required Context

Read:

```text
~/.claude/plugins/config/claude-for-legal/legal-clinic/CLAUDE.md
~/.claude/plugins/config/claude-for-legal/legal-clinic/deadlines-ledger.yaml
~/.claude/plugins/config/claude-for-legal/legal-clinic/review-queue.yaml
~/.claude/plugins/config/claude-for-legal/legal-clinic/guides/
```

If setup is missing, follow "执业画像缺失时的统一处理" in the plugin `CLAUDE.md`: the intake may be drafted, but it is marked as an unconfigured draft and must go to the supervising teacher/lawyer before any use; route the supervisor to `/legal-clinic:cold-start-interview`.

## Intake Workflow

1. Explain that intake gathers facts and does not provide final legal advice.
2. Confirm consent, confidentiality, contact method and whether emergency help is needed.
3. Route by issue:
   - 劳动争议,
   - 消费者权益,
   - 婚姻家庭/人身安全,
   - 房屋租赁/物业,
   - 小额债务,
   - 校园权益,
   - 行政投诉/复议/诉讼,
   - 欠薪/劳动监察投诉,
   - legal-aid application or referral.
   Use the matching template in `references/intake-templates/` (`common.md` plus the case-type file; see its README). A clinic-specific version under `guides/` takes priority.
4. Collect:
   - parties and related parties,
   - opposing party,
   - timeline,
   - claims/requests,
   - documents/evidence,
   - existing complaints/arbitration/lawsuits,
   - deadlines in documents,
   - urgent risks.
5. Conflict check:
   - same/opposing party,
   - related party,
   - positional conflict,
   - student/family conflict.
   Do not resolve conflicts. Flag for supervisor.
6. Legal-aid criteria screen:
   - economic difficulty indication,
   - matter type under PRC Legal Aid Law or local aid rules,
   - applicant identity/materials,
   - urgent rights protection need.
7. Triage:
   - urgent,
   - time_sensitive,
   - standard,
   - out_of_scope_referral.
8. Mandatory deadline handoff: every surfaced date becomes a proposed `/legal-clinic:deadlines add` entry.
9. Queue any high-risk or external-facing next step to supervisor review.

## Output

```markdown
> **法律诊所工作稿 — 保密 — 须经指导老师或授权负责人审核**
>
> **审阅人备注**
> - **来源：**
> - **读取范围：** [完整文件 / 第 X-Y 页 / 未读取原件]
> - **法域：** 中国大陆 / [涉港澳台或境外因素]
> - **待复核：**
> - **后果性动作：** 核实事实、利益冲突审查和期限计算；交给当事人或对外提交前须指导老师或授权负责人审核

# 接待初筛

## 当事人陈述
## 案由与受理/分流方向
## 关键事实时间线
## 证据和材料缺口
## 法律援助资格初核
## 冲突检查
## 风险分级
## 期限交接
## 需复核事项
## 下一步
```

## Deadline Handoff

For each deadline:

```text
/legal-clinic:deadlines add
  case_id=
  case_name=
  matter_type=
  deadline_type=
  description=
  due_date=VERIFY
  source=
  owner_student=
  supervisor=
```

Never compute a final due date without source verification and supervisor confirmation.

## State Writes

- Save intake summary under `cases/[case_id]/intake.md` where available.
- Append communication fact to `client-comms/[case_id]/log.md` when intake includes a contact record.
- Add urgent or external-facing outputs to `review-queue.yaml` with `pending_review`.
