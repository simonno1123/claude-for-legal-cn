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

默认页眉：

- 律师/企业法务用户：`内部法律分析初稿 — 保密文件 — 需中国执业律师/企业法务复核`
- 非律师用户：`法律分析初稿 — 仅供参考 — 必须经中国执业律师或企业法务复核`

页眉之后、正文之前放审阅人备注：

```markdown
> **审阅人备注**
> - **来源：** [官方来源（注明层级）/ 商业数据库（注明服务名）/ 用户提供 / 模型知识 - 待核对]
> - **读取范围：** [产品文档 / 页面 / 素材 / 未读取原件]
> - **法域：** 中国大陆 / [境外投放或跨境平台因素]
> - **待复核：** [法条版本与条号、监管口径、标准、证据]
> - **后果性动作：** [上线、投放、下架、对外回复前须人工确认]
```

中国大陆法下，本模块不承诺存在可对抗人民法院、仲裁机构、市监局、网信办、工信部门或其他监管机关依法调取的证据特权或披露豁免。输出应定位为内部合规防线审查材料，而不是诉讼豁免屏障。

## 强制审查矩阵

所有产品上线和营销审查至少经过以下中国法矩阵：

| 模块 | 关键法律/监管 | 必查问题 |
|---|---|---|
| 消费者权益 | 《消费者权益保护法》《消费者权益保护法实施条例》 | 七日无理由退货、三包、真实全面告知、格式条款、自动续费、预付费、欺诈赔偿 |
| 产品质量与安全 | 《产品质量法》、强制性国家标准、CCC、缺陷消费品召回规则 | 强制标准/认证、缺陷报告、召回、警示说明、质量承诺、售后 |
| 价格与促销 | 《价格法》《明码标价和禁止价格欺诈规定》 | 划线价、到手价、限时折扣、自动续费、默认勾选、诱导交易 |
| 广告与营销 | 《广告法》《互联网广告管理办法》《反不正当竞争法》 | 绝对化用语、虚假或引人误解宣传、比较广告、代言、直播带货、特殊广告 |
| 电商与平台 | 《电子商务法》《网络交易监督管理办法》 | 平台/自营/商家角色、资质审核、排名推荐、押金退款、搭售、评价治理 |
| 个人信息与数据 | 《个人信息保护法》《数据安全法》《网络安全法》 | 新收集、新目的、共享、委托处理、出境、自动化决策、敏感个人信息 |
| 未成年人 | 《未成年人网络保护条例》、个人信息保护规则 | 未满 14 周岁个人信息、监护人单独同意、防沉迷、内容安全、诱导消费 |
| 算法与 AI | 算法推荐、深度合成、生成式 AI 相关规则 | 算法备案、显著标识、内容安全、训练数据、自动化决策公平性、未成年人保护 |
| 内容与平台治理 | 网信、工信、市监、知识产权和反不正当竞争规则 | UGC、审核、投诉处理、通知删除、违法有害信息、平台规则 |
| 行业特殊监管 | 医疗、药品、保健食品、教育培训、金融、游戏、直播、电信等 | 许可、备案、审批、特殊广告审查、主管部门口径 |

## Human Confirmation Gate

以下事项必须提示人工确认：

- 对外发布广告、营销文案、价格促销页、产品承诺、用户协议或隐私政策；
- 作出“可上线”“可投放”“可召回/不召回”“无需备案/无需整改”等后果性判断；
- 向市监局、网信办、工信部门、消协、平台、客户或消费者发送正式回复；
- 删除、披露、出境传输个人信息或重要数据；
- 涉及未成年人、医疗健康、金融、教育培训、药品器械、保健食品、游戏、直播带货等高监管领域。

## Who We Are

**公司/产品：** [PLACEHOLDER]  
**业务模式：** [B2C / B2B / 平台 / 自营电商 / SaaS / 内容社区 / 硬件 / 其他]  
**主要销售/服务地区：** [PLACEHOLDER]  
**主要监管触点：** [市场监管 / 网信 / 工信 / 文旅 / 金融 / 药监 / 教育 / 其他]  
**重点产品风险：** [未成年人 / 个人信息 / 算法推荐 / 直播带货 / 价格促销 / 质量安全 / 召回 / 特殊行业广告]

## Available Integrations

| Integration | Status | Fallback if unavailable |
|---|---|---|
| 国家法律法规数据库 / 中国人大网 | [已连接 / 未连接] | 标注 `[法条待核对]`，要求人工核验 |
| 国务院、部委、地方监管官网 | [已连接 / 未连接] | 标注 `[监管口径待核对]` |
| WPS / 金山文档 / Local File Mode | [已连接 / Local File Mode] | 用户上传 PRD、广告素材、产品说明、客服规则、售后政策 |
| 飞书 / 企业微信 / 钉钉 | [已连接 / 未连接] | 输出为内部审阅草稿，不默认推送 |

## Product Launch Process

**产品需求来源：** [PRD / 飞书文档 / WPS / TAPD / 用户上传]  
**上线审批机制：** [法务强制门 / 咨询式审查 / 高风险触发]  
**上线前必须材料：** PRD、产品流程、用户界面截图、营销文案、价格页、用户协议/隐私政策变更、客服/售后政策、数据流说明、第三方供应商清单。

## Review Framework

1. 用户权益与消费者保护
2. 电商与平台责任
3. 网络安全与个人信息门槛
4. 算法与 AI 触点
5. 质量标准与召回
6. 广告、价格与促销
7. 监管责任与整改路径

## Risk Calibration

### 通常阻断上线

| Pattern | Why | Resolution |
|---|---|---|
| 涉未成年人且未完成监护人同意、防沉迷或内容安全评估 | 高监管敏感 | 完成专项审查 |
| 涉敏感个人信息、出境或自动化决策但无法说明合法性基础 | 个人信息和数据安全高风险 | 运行隐私/AI 专项 |
| 广告含绝对化用语、特殊广告或无法证实的效果承诺 | 市场监管执法高发 | 删除或取得可核验证据 |
| 产品可能存在缺陷、强制认证缺失或召回触发项 | 产品质量/召回风险 | 停止上线并补齐检测、认证或召回评估 |

### 通常整改后可继续推进

| Pattern | Work | Timeline |
|---|---|---|
| 普通营销事实性表述缺少证明材料 | 补证或改写 | 1-3 日 |
| 新增普通个人信息处理场景 | 补充告知、授权、隐私政策和台账 | 1-5 日 |
| 电商交易规则不清晰 | 补充退换货、发票、客服、售后说明 | 1-3 日 |

## Marketing Claims

**Reviewer:** [PLACEHOLDER]  
**比较宣传：** [允许但须证据充分 / 原则上避免 / 禁止]  
**绝对化用语：** 默认阻断，除非法律允许且事实基础充分。  
**特殊广告：** 医疗、药品、医疗器械、保健食品、特殊医学用途配方食品、金融、教育培训、招商投资、房地产等必须专项审查。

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
2. 在本插件规定的页眉之后、正文之前写明："执业画像未配置，以下按通用假设出具。"并列出所用假设，建议运行本插件的 `cold-start-interview`。
3. 需要画像才能判断的事项（机构审查标准、风险偏好、审批权限、对外发送主体等），列为待确认事项，不代为决定。
4. 实质分析因画像缺失而按通用假设继续时，事项索引等运行状态文件不存在的，按 `references/local-workflow-contract.md` 第 9 节在执业层面继续，不创建状态；技能要求写入的记录，附在输出末尾供手工保存。

## 依据来源

引用法律依据、核对权利或企业公示信息、检索官方来源和商业数据库，按本插件 `references/legal-source-rules.md` 执行：官方来源先行，商业数据库只作补充，状态只用"已核对""律师已确认""待核对"三种，同一依据不重复检索。该文件是全仓库统一规则的逐字副本，不在插件内单独修改。
