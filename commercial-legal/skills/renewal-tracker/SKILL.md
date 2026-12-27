---
name: renewal-tracker
description: >
  中国商事合同续约、取消通知、涨价和送达期限的本地 YAML 台账；支持人工录入、导入、更新、查询、关闭和历史留痕。
argument-hint: "<status | add | import | list | update | due | close> [renewal-id] [--next 30|60|90|180|365]"
---

# /renewal-tracker

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/commercial-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## 强制规则

- 调用 `references/china-renewal-deadline-rules.md`。
- 关注“送达期限”，不是只关注“发送日期”。
- 节假日和工作日按 `references/china-contract-authority-template.md` 收的当年国务院办公厅安排算（2027 年已收：放假日不算工作日，调休上班的周末算工作日），状态按样板写；当年安排没有收的，标 `[待核对]`，但仍然按“只扣周末”算出一个日期，并写明放假可能让截止日提前。
- **倒算口径。** “期满前 N 日”“期满前 N 个工作日”同时写字面日期和稳妥日期（再提前一个自然日；稳妥日期落在周末或者放假日、又要对方签收的，再提前到之前最后一个工作日），台账的 `cancel_notice_deadline` 填稳妥日期，notes 写字面日期（见条文样板“期间和工作日”）。
- **建议内部启动日** = 稳妥送达截止日 − 在途和签收缓冲（EMS、快递一般 3—5 日，邮件、系统通知按 1 日）− `approval_lead_days`（内部审批用印天数；没有写自然日还是工作日的，按工作日算出较早的日期，并写明口径）。启动日在今天或者今天以前的，写“立即启动”，并写离送达截止还剩几日；在今天以后的，写出日期。
- 对方拒签、拖延签收，合同又没有约定处理办法的，标 `[待法务确认]`，提示同时用可以留证的其他方式送达，不改变合同约定的方式。
- 若通知需盖章、纸质件、EMS、系统确认或对方签收，必须前置缓冲。
- 本地台账位于 `~/.claude/plugins/config/claude-for-legal/commercial-legal/renewal-register.yaml`；不得写入插件目录。
- 所有写操作先显示 diff 并取得人工确认；不得自动发送通知或决定续约。

## 台账 Schema

以本节为准。`references/renewal-register.yaml` 是旧格式示例（顶层 `renewals:`），导入旧格式时按字段含义对应过来（例如 `notice_delivery_deadline` 对应 `cancel_notice_deadline`），在 diff 里写明对应关系。“必提字段”里本节没有专门字段的（我方身份、金额和含税与否、通知地址和收件人、送达认定规则、审批人），写进 `notes`，输出中另列缺失字段表，不编造。

```yaml
version: 1
updated_at: "ISO datetime"
entries:
  - renewal_id: "renewal-counterparty-contract-2027"
    contract_name: "合同名称"
    counterparty: "相对方"
    owner: "负责人"
    status: active
    start_date: "YYYY-MM-DD"
    end_date: "YYYY-MM-DD"
    auto_renewal: true
    renewal_term: "12 months"
    cancel_notice_deadline: "YYYY-MM-DD"
    price_notice_deadline: null
    notice_method: "盖章纸质件/EMS/邮箱/系统"
    approval_lead_days: 15
    matter_slug: null
    source_files: []
    notes: []
```

允许状态：`active`、`decision_pending`、`renewing`、`cancelling`、`expired`、`closed`。

## 子命令

- `status`：只读显示台账状态、条目数和最近更新时间。
- `add`：采集单条记录，预览确认后写入。
- `import`：解析用户本次上传的合同/台账，列出拟新增、疑似重复和缺失字段，确认后写入。
- `list`：按 owner、status、相对方或日期筛选。
- `update <renewal-id>`：显示字段 diff，确认后更新。
- `due --next N`：只读生成 N 天窗口报告；N 可以是使用人要求的任何天数，30、60、90、180、365 只是常用值；默认使用画像中的窗口。
- `close <renewal-id>`：确认后设为 `closed`，保留记录，不删除。
- **已经自动续展的条目：** 原取消期限已过、对方已按续展期开票或者履行的，不写成“还可以取消”；建议更新 `end_date` 和下一次 `cancel_notice_deadline`，在 notes 记“已自动续展”；已经错过的旧期限列为台账更正，再按更新后的到期日和通知期限判断是否落在查询窗口内，落在窗口内的照常列入待办。

`renewal_id` 必须匹配 `^renewal-[a-z0-9][a-z0-9-]{0,62}$`；现有台账里不符合的，不自行修补，提出改名并单独确认。写入前按 ID 去重；规范化相对方、合同名称和 end date 相同的条目作为疑似重复交用户判断。每次写入向 `renewal-run-history.yaml` 追加唯一事件。写前解析旧 YAML，写后验证 schema；失败时保留旧状态或 `.bak` 并披露。

## 必提字段

- 合同名称、相对方、我方身份、金额、币种、含税/不含税。
- 起止日期、自动续约期限、取消通知期限、涨价通知期限。
- 通知方式、通知地址/邮箱/系统、收件人、送达认定规则。
- 是否需要盖章件或授权签字。
- 预算归口、经办部门、法务/财务/采购审批人。

## 输出格式

```markdown
# 续约与通知期限台账

> **内部法律分析初稿 — 保密文件 — 需中国执业律师/企业法务复核**
>
> **审阅人备注**
> - **来源：** [合同/台账]
> - **读取范围：** [完整文件 / 第 X-Y 页 / 未读取原件]
> - **法域：** 中国大陆 / [涉外因素]
> - **待复核：** [节假日调休/送达方式/用印要求]
> - **后果性动作：** [发送、签署、提交、付款等须人工确认]

| 风险 | 合同 | 到期/续约 | 通知送达截止 | 建议内部启动日 | 送达方式 | 负责人 |
|---|---|---|---|---|---|---|

## 高风险提醒
- [ ] 自动续约
- [ ] 自动涨价
- [ ] 需盖章通知
- [ ] 预算/采购审批
```

## Matter 联动与边界

`matter_slug` 只可引用存在且未归档的 commercial matter；引用无效时保留 `null`。不得因续约条目自动创建或切换 matter。法定节假日、送达认定、合同效力和解除权仍须法务/律师复核。
