# 法律诊所和法律援助（中国大陆）

给高校法律诊所、法律援助机构、公益组织、公共法律服务点的学生、志愿者和指导老师用。来访的人大多没有律师、没有钱、只剩几天，所以这个插件的顺序是：**先保人，再保期限，再写文书。**

写出来的都是给老师审的稿子。插件不替老师批准，不替当事人决定，也不能让学生变成律师。

## 从哪里开始

| 情况 | 用哪个 |
|---|---|
| 有人来了，不知道先做什么；有危险；快到期 | `/legal-clinic:client-intake` |
| 算最晚哪天；核对别人留下的台账 | `/legal-clinic:deadlines` |
| 写仲裁申请、保护令申请、起诉状、上诉状、执行申请、复议申请、申诉书、工伤认定申请 | `/legal-clinic:draft` |
| 给当事人写说明、写能念的话、更正说错的话 | `/legal-clinic:client-letter` |
| 把已有的稿子、判决书改成白话 | `/legal-clinic:plain-language-letters` |
| 给老师写备忘录、结案说明 | `/legal-clinic:memo` |
| 不知道从哪里查起 | `/legal-clinic:research-start` |
| 提交审核、老师口头同意了怎样记 | `/legal-clinic:supervisor-review-queue` |
| 记电话、面谈；写现在到哪一步 | `/legal-clinic:client-comms-log`、`/legal-clinic:status` |
| 学期末、换人 | `/legal-clinic:semester-handoff` |
| 空白表格 | `/legal-clinic:form-generation` |
| 做一份以后反复用的办案指南 | `/legal-clinic:build-guide` |
| 新人培训、桌面卡片 | `/legal-clinic:ramp` |
| 老师第一次设置、以后更新 | `/legal-clinic:cold-start-interview`、`/legal-clinic:customize` |

没有设置过也能用，会说明假设。

## 几条不变的规矩

- 人身危险、快到期的，第一句就说现在做什么，不等审核。
- 诊所给出去的东西要老师本人批准；批准写清到哪一步；不补写、不代写批准。
- 当事人本人可以自己去交申请、起诉、申诉，不因为老师不在而过期。
- 学生不自称律师，不凭诊所身份在法院代理，不收任何钱。
- 老师或者学校和案子有冲突的，不由他审，当天到期的先帮当事人自己交，再转出去。
- 没有问清安全的联系方式，不寄信、不发短信。材料不发群，不留在学生手机里。

## 依据

- `references/china-clinic-authority-template.md`：条文样板，官方原文，2026-12-26 核对，2027-01-25 以后要重新核对。收了法律援助、劳动、家暴和家庭、租房、消费和预付卡、借贷、学生处分、罚款和扣东西、行政复议和诉讼、民事诉讼里诊所常用的条文。
- `references/china-clinic-playbook.md`：怎样判断，按案由写。
- `references/currency-watch.md`：近两年的新规、每次核对看哪里。
- `references/preflight.md`：每个技能开始以前读什么。
- `references/legal-source-rules.md`：来源层级和核对状态。
- `references/china-case-authority.md`、`references/case-authority-sources.json`：案例怎样用。
- `references/test-cases-cn.md`：回归用例。
- `deadlines-ledger.yaml`、`review-queue.yaml`：台账和复核队列的模板。

没有收的：各地的经济困难标准、最低工资、裁审口径、法院和仲裁委的表格；刑事辩护；港澳台和境外法律。

## 和其他插件

单位一方的劳动问题：`employment-legal`；正式诉讼材料：`litigation-legal`；学法律、备考：`law-student`；公司合同：`commercial-legal`。没有装的，写明要请谁看，不因此不答。

## 例子

```text
/legal-clinic:client-intake 来了一位后厨阿姨，1 月 4 日离职，欠三个月工资，老师下周才回来
/legal-clinic:deadlines recheck 上一届留下的台账，下周放假
/legal-clinic:draft 帮她写人身安全保护令申请书，人在诊所
```
