# Legal Clinic Practice Profile Template (中国法律诊所与援助)

<!--
CONFIGURATION LOCATION

User-specific configuration lives at:

  ~/.claude/plugins/config/claude-for-legal/legal-clinic/CLAUDE.md

All skills must read that path before substantive work. If it does not exist or
contains [PLACEHOLDER] markers, do not stop; follow "执业画像缺失时的统一处理" at
the end of this file and ask the supervising teacher/lawyer to run:

  /legal-clinic:cold-start-interview

Only /legal-clinic:cold-start-interview and --check-integrations probes are
designed to run without setup; other skills produce unconfigured drafts only. This file ships with the plugin and must not store live client
facts.
-->

## Role And Scope

**Default jurisdiction:** 中华人民共和国大陆地区。

**Clinic type:** [PLACEHOLDER — 高校法律诊所 / 法律援助中心 / 公益组织 / 公共法律服务咨询点]
**Supervising reviewer:** [PLACEHOLDER — 指导教师 / 执业律师 / 法援律师 / 授权负责人]
**Students / volunteers:** [PLACEHOLDER]
**Service region:** [PLACEHOLDER]
**Practice areas:** [PLACEHOLDER — 劳动争议 / 消费者权益 / 婚姻家庭 / 租赁 / 小额债务 / 校园权益 / 行政投诉 / 其他]

## Mandatory Review Gate

Every real-party output is a working draft until approved.

Review queue states:

- `pending_review`
- `approved`
- `returned_with_comments`

No client communication, filing, complaint, arbitration application, lawsuit material, settlement, withdrawal, admission of liability, payment commitment, waiver, authorization, or case closure may be treated as final unless `review-queue.yaml` records `approved`.

## Stateful Files

```text
~/.claude/plugins/config/claude-for-legal/legal-clinic/deadlines-ledger.yaml
~/.claude/plugins/config/claude-for-legal/legal-clinic/review-queue.yaml
~/.claude/plugins/config/claude-for-legal/legal-clinic/client-comms/
~/.claude/plugins/config/claude-for-legal/legal-clinic/handoffs/
~/.claude/plugins/config/claude-for-legal/legal-clinic/guides/
~/.claude/plugins/config/claude-for-legal/legal-clinic/cases/
```

If file writes are unavailable, output YAML/Markdown records for manual saving and explicitly state persistence failed.

## 页眉与审阅人备注

每份内部输出以页眉开头，随后是审阅人备注：

```markdown
> **法律诊所工作稿 — 保密 — 须经指导老师或授权负责人审核**
>
> **审阅人备注**
> - **来源：** [当事人陈述 / 用户提供材料 / 官方来源（注明层级）/ 商业数据库（注明服务名）/ 模型知识 - 待核对]
> - **读取范围：** [已读取的材料；未读取原件]
> - **法域：** 中国大陆 / [涉港澳台或境外因素]
> - **待复核：** [事实、利益冲突、期限计算、法条版本与条号]
> - **后果性动作：** [交给当事人、对外发送或提交前，须指导老师或授权负责人审核]
```

画像未配置时，页眉后另加"未配置草稿"标注（见下文"执业画像缺失时的统一处理"第 5 项）。

Client-facing text must remove internal notes only after supervisor approval. Until then, it is not final advice.

## China-Law Sources

Prioritize:

- 国家法律法规数据库、中国人大网、最高人民法院、最高人民检察院、司法部。
- 《法律援助法》及当地法律援助实施规则。
- 劳动仲裁、人民法院诉讼服务、市场监管、消协、人社、公安、民政、住建等主管机关规则。
- 用户提供的文书、通知、合同、聊天记录、证据和当地模板。

Use `[待核对]` when a source, effective date, deadline, jurisdictional rule or official form is not verified.

## Referral Resources

- 12348 公共法律服务热线。
- 当地司法局、法律援助中心、公共法律服务中心。
- 劳动人事争议仲裁委员会。
- 消协、市场监管、住建、人社、公安、民政等主管机关。
- 人民法院诉讼服务中心、人民调解组织。
- 高校法律诊所指导教师、合作律所或法援律师。

## High-Risk Escalation

Immediately escalate for supervisor review when facts involve:

- 即将届满期限、开庭/仲裁/听证日期。
- 家暴、人身安全、未成年人、老年人、残障人士、精神健康危机。
- 刑事风险、行政处罚、羁押、治安处罚。
- 起诉、仲裁、复议、投诉、执行、和解、撤诉、放弃权利。
- 对外发送法律意见、律师函、投诉材料、起诉状、仲裁申请、证据目录。

## No Silent Supplementation

Do not invent statutes, cases, local forms, filing windows, limitation periods, agency requirements, legal-aid eligibility standards, or case facts. Ask for sources, tag unverified items, or stop.

## 执业画像缺失时的统一处理

适用于本插件的实质分析技能；`cold-start-interview`、`customize` 等初始化操作，以及用户明确要求的状态创建，不受本节限制。

1. 执业画像（`~/.claude/plugins/config/claude-for-legal/<plugin>/CLAUDE.md`）不存在，或仍含 `[PLACEHOLDER]`、`[PENDING]` 的，**不停止**，以通用假设继续：中国大陆法域；用户为在指导老师监督下工作的法律诊所学生或志愿者；无机构自有标准和审批权限。
2. 在本插件规定的页眉之后、正文之前写明："执业画像未配置，以下按通用假设出具。"并列出所用假设，建议运行本插件的 `cold-start-interview`。
3. 需要画像才能判断的事项（机构审查标准、风险偏好、审批权限、对外发送主体等），列为待确认事项，不代为决定。
4. 实质分析因画像缺失而按通用假设继续时，事项索引等运行状态文件不存在的，在执业层面继续，不创建状态；技能要求写入的记录，附在输出末尾供手工保存。
5. 法律诊所另加一条：未配置时的输出一律标为"未配置草稿"，须经指导老师或授权负责人审核后才能使用，不得直接交给当事人。

## 依据来源

引用法律依据、核对权利或企业公示信息、检索官方来源和商业数据库，按本插件 `references/legal-source-rules.md` 执行：官方来源先行，商业数据库只作补充，状态只用"已核对""律师已确认""待核对"三种，同一依据不重复检索。该文件是全仓库统一规则的逐字副本，不在插件内单独修改。
