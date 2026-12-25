# 劳动人事法务插件

面向中国企业法务和 HR 的劳动用工合规工作流：招聘审查、劳动合同解除/终止、N/N+1/2N 测算、员工手册与规章制度、工时休假、劳动争议、内部调查和政策起草。

> **专业提示：** 本插件输出均为法律工作初稿，必须由中国执业律师或企业内部专业法务复核。解除劳动合同、发出处分决定、签署协商解除协议、作出赔偿承诺或提交仲裁/诉讼材料前，必须人工确认。

## 适用对象

| 角色 | 主要工作流 |
|---|---|
| 企业法务 | 解除/终止审查、员工手册审计、劳动争议预案、政策起草 |
| HRBP / 员工关系 | 证据材料整理、流程检查、补偿金测算初稿 |
| 总法律顾问/管理层 | 高风险解除、群体性裁员、重大劳动争议升级 |

## 首次运行

运行冷启动访谈，建立企业劳动用工画像、审批路径和风险偏好：

```bash
/employment-legal:cold-start-interview
```

配置文件存放在：

```text
~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md
```

## 中国劳动法核心卡点

- 中国法不承认 `employment-at-will`。企业解除劳动合同必须落入法定事由并完成程序。
- 第39条过错解除需重点审查事实、证据、规章制度合法有效、严重性、工会通知。
- 第40条解除需审查医疗期满、不胜任、客观情况重大变化及培训/调岗/协商等前置程序。
- 第41条经济性裁员需审查人数/比例门槛、说明情况、听取意见、向劳动行政部门报告和优先留用规则。
- 先查第42条保护情形（看请假台账附件），再谈路径；有保护情形的，到期一般也不能按期终止（第45条；工伤伤残的按等级分流，七级至十级期满可以终止）。
- 单方解除（第39条、第40条）都要事先通知工会（第43条）。
- 补偿不得泛化为 `severance`，必须拆解为 N、N+1、2N；月工资按应得工资，不是基本工资。
- 员工手册和规章制度作为解除依据时，必须满足“内容合法 + 民主程序 + 公示告知”。

## 技能列表

| Skill | 用途 |
|---|---|
| `/employment-legal:cold-start-interview` | 冷启动访谈，学习用工地区、员工规模、审批路径、员工手册和解除风险偏好 |
| `/employment-legal:hiring-review` | 入职合规与试用期风控审查，覆盖录用条件、前单位关系、竞业限制、背调和双倍工资风险 |
| `/employment-legal:termination-review` | 中国劳动合同解除/终止审查，覆盖保护情形、第39/40/41条、到期终止、协商解除、工会通知、证据和 N/N+1/2N 风险；审查现成的通知书和解除协议；处理已经解除后的争议 |
| `/employment-legal:severance-calculator` | 测算 N、N+1、2N 的适用路径、工作年限折算、平均工资和三倍封顶，以及年休假、奖金等一并结清的项目 |
| `/employment-legal:policy-drafting [topic]` | 起草单项制度，或者只改写几条；正文与内部说明分开，附流转排期表和签收单 |
| `/employment-legal:handbook-audit` | 员工手册审查：哪些条款必须改、哪些可以留，现在能不能用来处分解除，怎样补程序 |
| `/employment-legal:handbook-updates` | 对员工手册或规章制度变更做 diff 审查，识别加重责任、剥夺权利和重新民主程序要求 |
| `/employment-legal:wage-hour-qa [question]` | 工时、加班、休假、最低工资、社保公积金等劳动用工问答初稿 |
| `/employment-legal:worker-classification` | 判断劳务、外包、平台接单、实习、非全日制、退休返聘、转包等实际上是什么关系，算二倍工资，列先后和日期 |
| `/employment-legal:social-insurance-audit` | 审计社保公积金缴纳基数、第38条被迫解除、异地/第三方代缴和假外包风险 |
| `/employment-legal:investigation-open` | 内部调查开案：今天先做什么、哪天到期、谁来查、谁要回避、怎样谈话 |
| `/employment-legal:investigation-add` | 登记调查材料：怎样取得、能证明什么、能不能用、还缺什么，复算数字 |
| `/employment-legal:investigation-query` | 根据调查台账回答问题，引用条目编号 |
| `/employment-legal:investigation-memo` | 调查纪要：能认定的、还不能认定的、本人怎样说、可以怎样处理 |
| `/employment-legal:investigation-summary` | 按看的人写摘要；给总经理的一页纸先写今天签什么 |
| `/employment-legal:leave-tracker` | 跟踪病假、医疗期、产假、育儿假、工伤等休假事项 |
| `/employment-legal:log-leave` | 添加新的休假记录 |
| `/employment-legal:matter-workspace` | 管理员工、调查、解除、社保或制度事项的 opt-in 本地 YAML 生命周期 |

## Phase 1.5 本地事项工作区

企业单一用工画像默认关闭 matter workspace；需要隔离敏感员工、内部调查、解除、群体事项或外部律师客户时，可人工启用 `status/new/list/switch/update/close/reopen/none`。默认不跨事项读取，员工敏感个人信息和调查材料不得写入 slug 或隐式跨读。该能力不连接 HRIS/OA，也不自动解除、处分、付款、发送或提交材料。

## 数据和材料

优先提供：

- 劳动合同、岗位说明、offer、薪酬记录、考勤和绩效材料
- 员工手册、规章制度、民主程序材料、公示告知/签收/培训记录
- 违纪证据、沟通记录、工会通知材料
- 工作地点、社保缴纳地、当地社平工资和地方人社口径

未配置云端 MCP 时，可直接上传本地 `.docx`、`.xlsx`、`.pdf` 作为 Local File Mode 输入。

## 法律依据

常用条文和指导性案例裁判要点见 `references/china-employment-authority-template.md`（2026-12-24 核对，2026-12-25 补收退休返聘、规章制度、确立劳动关系、内部调查等依据，有效截止 2027-01-23）。地方口径没有收入，用到时另行核对。

## 不做什么

- 不直接替企业作出解除、处分、裁员、调岗降薪或付款承诺。
- 不在缺少关键事实或地方口径时给出确定金额。
- 不把美国劳动法、州法或任意就业原则作为默认分析框架。

## 回归测试

中国劳动法 Prompt 验收用例见 `references/test-cases-cn.md`。重写技能后，至少抽取第39条解除、第40条不胜任解除、2N 测算、员工手册无民主程序、三期女职工解除等案例做人工回归。
