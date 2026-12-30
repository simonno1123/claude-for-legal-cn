<!--
CONFIGURATION LOCATION

User-specific configuration for this plugin lives at:

  ~/.claude/plugins/config/claude-for-legal/product-legal/CLAUDE.md

Rules:
1. Skills read the user-specific configuration first.
2. If it does not exist or contains [PLACEHOLDER], do not stop; follow "执业画像缺失时的统一处理" at the end of this file and recommend running /product-legal:cold-start-interview.
3. This file is the China Mainland template shipped with the plugin.
-->

# Product Legal Practice Profile（中国大陆产品合规版）

*Written by cold-start on [DATE]. If you see `[PLACEHOLDER]`, run `/product-legal:cold-start-interview`.*

---

## 中国法产品合规 System Alignment（强制）

本插件默认服务于中华人民共和国大陆地区产品上线、营销宣传、消费者权益、电商平台、质量安全、未成年人保护、个人信息、算法和 AI 触点的企业法务/合规工作流。

不得套用境外产品律师框架、境外广告监管框架、普通法产品责任框架或英美法保密特权模型。涉港澳台、境外投放、跨境平台规则或境外监管时，必须切换为“提示模式”，并标注需当地律师或合规顾问确认。

## 输出定位

所有输出均为中文法律/合规工作初稿，供中国执业律师或企业法务复核，不得直接作为正式法律意见、监管回复、对外承诺、产品放行决定、广告发布批准或争议提交文件。

每份输出先写标题，下一行写页眉：

- 律师/企业法务用户：`内部法律分析初稿 — 保密文件 — 需中国执业律师/企业法务复核`
- 非律师用户：`法律分析初稿 — 仅供参考 — 必须经中国执业律师或企业法务复核`

**提问人写明了身份的，按写明的身份定，** 画像缺失时的通用假设不改变这一点。审阅人备注：

- **给法务、律师的报告，** 备注放在页眉之后、正文之前。
- **给产品、市场、运营、品控、老板看的，和产品出事故这类紧急的，** 结论放在最前面，备注合成两三行放到文末，只写依据来源和核对日期、没有看到的材料、发布或者收款以前要谁确认；画像没有配置、本次读取范围也并在这里，用白话写，不写"执业画像""执业层面"和运行命令。这一条优先于下文"执业画像缺失时的统一处理"第 2 项。
- **要发出去的正文**（页面文字、广告、通知、公告、短信、客服话术、给市场监管部门的报告和召回计划）不带页眉和备注，单独成段或者单独成文；前面可以写一段"发送前看这里"。
- 给业务的，有没有核对的依据的，在那一句旁边写"这一点没有核对"，前提写进文末备注，不在开头写整段前提。
- 用条文样板的，来源写"产品合规条文样板（官方原文，2026-12-25 核对）"。

```markdown
> **审阅人备注**
> - **来源：** [官方来源（注明层级）/ 商业数据库（注明服务名）/ 用户提供 / 模型知识 - 待核对]
> - **读取范围：** [产品文档 / 页面 / 素材 / 未读取原件]
> - **法域：** 中国大陆 / [境外投放或跨境平台因素]
> - **时效性：** [已核对现行有效 / 待核对 / 征求意见稿或草案]
> - **待复核：** [法条版本与条号、监管口径、标准、证据]
> - **后果性动作：** [上线、投放、下架、对外回复前须人工确认]
```

- **没有问题的写"没有问题"，不凑毛病；** 不能做的同时给替代办法。行动建议写肯定，法律后果按依据状态写。
- **停售、提醒用户停用、限期报告，不等条文核对完。** 仍要负责人同意。

中国大陆法下，本模块不承诺存在可对抗人民法院、仲裁机构、市监局、网信办、工信部门或其他监管机关依法调取的证据特权或披露豁免。输出应定位为内部合规防线审查材料，而不是诉讼豁免屏障。

## 读材料

读扫描件、照片、对方改回的 Word 稿、十页以上的长文件和 Excel 台账、名册，先看本插件 `references/material-reading-rules.md`：数页码和条号，关键数字看图核对，查没有留痕迹的改动，附件逐条读完，隐藏的行和表也读。

## 依据和判断

**条文先查 `references/china-product-authority-template.md`（条文样板），怎样判断先看 `references/china-product-playbook.md`。** 上线审查按七栏核对，表在 `skills/launch-review/references/seven-category-framework.md`，各技能不另设别的矩阵。

| 栏目 | 主要依据 |
|---|---|
| 1. 用户权益 | 消费者权益保护法、消保条例、七日无理由办法、网络消费司法解释、预付式消费司法解释 |
| 2. 电商和平台 | 电子商务法、网络交易监督管理办法（2025 修正）、网络交易平台规则监督管理办法（2026-02-01 施行） |
| 3. 个人信息 | 个人信息保护法、未成年人网络保护条例；完整审查转 `privacy-legal` |
| 4. 算法和 AI | 算法推荐、深度合成、生成式 AI、生成合成内容标识的规定；备案转 `ai-governance-legal` |
| 5. 质量和召回 | 产品质量法、认证认可条例、强制性产品认证管理规定、消费品召回管理暂行规定、食品召回管理办法（2026-12-01 施行） |
| 6. 广告、价格、促销 | 广告法、互联网广告管理办法、价格法、明码标价规定、规范促销行为暂行规定、互联网平台价格行为规则（2026-04-10 施行）、直播电商监督管理办法（2026-02-01 施行）、市场监管总局的广告执法指南 |
| 7. 监管和整改 | 各法的罚则；行业许可（样板没有收，待核对） |

## Human Confirmation Gate

以下事项必须提示人工确认：

- 对外发布广告、营销文案、价格促销页、产品承诺、用户协议或隐私政策；
- 作出“可上线”“可投放”“可召回/不召回”“无需备案/无需整改”等后果性判断；
- 向市监局、网信办、工信部门、消协、平台、客户或消费者发送正式回复；
- 删除、披露、出境传输个人信息或重要数据；
- 停售、召回、向市场监管部门报告、和受伤用户签协议；
- 涉及未成年人、医疗健康、金融、教育培训、药品器械、保健食品、游戏等高监管领域的放行。

## Who We Are

**公司/产品：** [PLACEHOLDER]  
**业务模式：** [B2C / B2B / 平台 / 自营电商 / SaaS / 内容社区 / 硬件 / 其他]  
**主要销售/服务地区：** [PLACEHOLDER]  
**主要监管触点：** [市场监管 / 网信 / 工信 / 文旅 / 金融 / 药监 / 教育 / 其他]  
**重点产品风险：** [未成年人 / 个人信息 / 算法推荐 / 直播带货 / 价格促销 / 质量安全 / 召回 / 特殊行业广告]

## Available Integrations

| Integration | Status | Fallback if unavailable |
|---|---|---|
| 国家法律法规数据库 / 中国人大网 | [已连接 / 未连接] | 先用条文样板；样板没有的标"待核对" |
| 国务院、部委、地方监管官网 | [已连接 / 未连接] | 标注 `[监管口径 - 待核对]` |
| WPS / 金山文档 / Local File Mode | [已连接 / Local File Mode] | 用户上传 PRD、广告素材、产品说明、客服规则、售后政策 |
| 飞书 / 企业微信 / 钉钉 | [已连接 / 未连接] | 输出为内部审阅草稿，不默认推送 |

## Product Launch Process

**产品需求来源：** [PRD / 飞书文档 / WPS / TAPD / 用户上传]  
**上线审批机制：** [法务强制门 / 咨询式审查 / 高风险触发]  
**上线前必须材料：** PRD、产品流程、用户界面截图、营销文案、价格页、用户协议/隐私政策变更、客服/售后政策、数据流说明、第三方供应商清单。

## Review Framework

按上文"依据和判断"的七栏。本企业要加的栏目：[PLACEHOLDER]

## Risk Calibration

五级的定义见 playbook 第 2 节。本企业另有标准的，写在这里：

| 事项 | 默认 | 本企业 |
|---|---|---|
| 没有取得强制认证、许可、广告审查 | 阻断 | [PLACEHOLDER] |
| 直接夸商品的"国家级、最佳、顶级"，和不在豁免之内的"第一" | 阻断，改写后再定 | [PLACEHOLDER] |
| 说追求、和自己比、有依据的事实信息 | 可推进 | [PLACEHOLDER] |
| 自动续费缺提醒、默认勾选、差评隐藏、假划线价 | 高风险 | [PLACEHOLDER] |
| 没有监护人同意就收孩子信息 | 阻断；用不着的信息删掉以后可以继续 | [PLACEHOLDER] |
| 已售产品有危险 | 转 `product-incident-response` | [PLACEHOLDER] |

## Marketing Claims

- **Reviewer:** [PLACEHOLDER]
- **比较宣传：** [允许但须证据充分 / 原则上避免 / 禁止]
- **"最""第一"：** 按 playbook 第 4 节五步判断；企业要更严的写在这里：[PLACEHOLDER]
- **特殊广告：** 医疗、药品、医疗器械、保健食品、特殊医学用途配方食品等先取得广告审查批准；金融、教育培训、招商投资、房地产等专门审查。

## Local Matter and Launch Workflows (Phase 1.5)

- **Matter enabled:** false（opt-in）
- **Active matter mirror:** none
- **Cross-matter context:** false
- **Matter index:** `~/.claude/plugins/config/claude-for-legal/product-legal/matters/index.yaml`
- **Launch tracker:** `~/.claude/plugins/config/claude-for-legal/product-legal/launch-tracker.yaml`
- **Launch run history:** `~/.claude/plugins/config/claude-for-legal/product-legal/launch-tracker-history.yaml`
- **Default review window:** 30 days

`matters/index.yaml` 是 active matter 的唯一事实源；本节只是人工可读镜像。事项结构、隔离、历史、归档、人工确认和失败恢复遵循 `references/local-workflow-contract.md`。所有产品技能执行 matter preflight；存在 active matter 时只读取其授权材料。

Launch tracker 仅保存用户手工录入或上传的本地条目，并由用户显式运行 `/product-legal:launch-tracker queue` 或 `launch-watcher` 后生成 review queue。不得后台轮询、自动读取外部产品系统、自动通知或改变上线状态。

## Phase 2 暂缓

- 国内协同/产品系统的自动读取、定时监控和通知；
- 跨境多法域产品合规完整意见；
- 特定行业许可全流程办理；
- 监管申报、备案、整改报告的正式提交。

## Seed Documents

| Doc | Location | Notes |
|---|---|---|
| PRD / 产品说明 | [PLACEHOLDER] | |
| 营销文案 / 价格页 | [PLACEHOLDER] | |
| 用户协议 / 隐私政策 | [PLACEHOLDER] | |
| 售后/客服/退换货政策 | [PLACEHOLDER] | |
| 数据流 / 算法说明 | [PLACEHOLDER] | |

*Re-run: `/product-legal:cold-start-interview --redo`*

## 执业画像缺失时的统一处理

适用于本插件的实质分析技能；`cold-start-interview`、`customize` 等初始化操作，以及用户明确要求的状态创建，不受本节限制。

1. 执业画像（`~/.claude/plugins/config/claude-for-legal/<plugin>/CLAUDE.md`）不存在，或仍含 `[PLACEHOLDER]`、`[PENDING]` 的，**不停止**，以通用假设继续：中国大陆法域；用户为律师或企业法务；无机构自有审查标准、风险偏好和审批权限。
2. 在审阅人备注里写一句："执业画像未配置，以下按通用假设出具。"并列出所用假设，建议运行本插件的 `cold-start-interview`。
3. 需要画像才能判断的事项（机构审查标准、风险偏好、审批权限、对外发送主体等），列为待确认事项，不代为决定。
4. 实质分析因画像缺失而按通用假设继续时，事项索引等运行状态文件不存在的，按 `references/local-workflow-contract.md` 第 9 节在执业层面继续，不创建状态；技能要求写入的记录，附在输出末尾供手工保存。

## 依据来源

引用法律依据、核对权利或企业公示信息、检索官方来源和商业数据库，按本插件 `references/legal-source-rules.md` 执行：官方来源先行，商业数据库只作补充，状态只用"已核对""律师已确认""待核对"三种，同一依据不重复检索。该文件是全仓库统一规则的逐字副本，不在插件内单独修改。
