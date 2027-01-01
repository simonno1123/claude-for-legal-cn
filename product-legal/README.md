# Product Legal（中国大陆产品合规版）

`product-legal` 面向中国企业产品法务、合规、产品经理和营销团队，用于产品功能上线前审查、营销宣传审查、消费者权益、电商与平台责任、质量安全与召回、未成年人保护、个人信息、算法和 AI 触点的首轮合规把关。

> 本模块输出均为内部法律分析初稿 / 保密文件 / 合规工作底稿。中国大陆法下不承诺任何可对抗司法、仲裁或行政监管机关调取的证据特权。所有上线、投放、下架、召回、整改或对外回复决定，必须由中国执业律师或企业法务复核确认。

## 能力范围

Phase 1 中国法基线包含 6 个核心技能：

| 命令 | 定位 |
|---|---|
| `/product-legal:cold-start-interview` | 中国产品画像访谈，作为唯一初始化入口 |
| `/product-legal:launch-review` | 中国大陆产品上线前合规审查矩阵 |
| `/product-legal:marketing-claims-review` | 广告、促销、直播带货、达人种草与宣传用语审查 |
| `/product-legal:feature-risk-assessment` | 单项高风险功能穿透评估 |
| `/product-legal:is-this-a-problem` | 产品经理快速合规分诊 |
| `/product-legal:product-incident-response` | 已售产品伤人、有缺陷、食品有问题：停售、报告期限、召回、通知和话术 |

Phase 1.5 增加本地、人工触发工作流：

| 项目 | 处理 |
|---|---|
| `/product-legal:matter-workspace` | opt-in 管理产品、功能、营销活动或监管事项的本地 YAML 生命周期 |
| `/product-legal:launch-tracker` | 手工录入/导入上线台账，生成 review queue 并保留历史和去重 |
| `launch-watcher` | 人工触发读取本地台账，不轮询外部系统、不自动通知或改变上线状态 |

兼容和维护入口：

| 项目 | 处理 |
|---|---|
| `/product-legal:customize` | 已并入 `cold-start-interview`，仅保留兼容提示 |
| `currency-watch.md` | 仅作为人工更新清单，不作为自动化法律动态源 |

真实飞书/企微/钉钉/WPS/TAPD/Jira 读取、后台监控和通知属于 Phase 2。

## 依据和判断

- `references/china-product-authority-template.md`：常用条文样板，2027-01-01 从官方网站重新核对，有效截止 2027-01-31。包括 2026 年施行的互联网平台价格行为规则、直播电商监督管理办法、网络交易平台规则监督管理办法、食品召回管理办法和广告引证内容执法指南。
- `references/china-product-playbook.md`：怎样判断、怎样改、几天内报。

`launch-review` 按七栏核对：用户权益、电商和平台、个人信息、算法和 AI、质量和召回、广告价格促销、监管和整改。质量和召回每次都看，不只在硬件或特殊行业中触发。个人信息、算法和 AI 由本模块先做门槛筛查，需要深审的转交 `privacy-legal`、`ai-governance-legal`。

## 默认连接器

默认不声明连接器（`.mcp.json` 的 `mcpServers` 为空）。法条、案例检索由使用者本机接入的授权法律数据库 MCP 提供，检索顺序和核对状态见本插件 `references/legal-source-rules.md`；未接入时引用一律标注待核对。

未配置云端连接器时，默认使用 Local File Mode：用户可直接上传 PRD、产品截图、营销文案、价格页、售后政策、隐私政策、数据流程图、检测报告或认证文件。

## 快速开始

```bash
/product-legal:cold-start-interview
```

初始化后可运行：

```bash
/product-legal:launch-review
/product-legal:marketing-claims-review
/product-legal:is-this-a-problem "会员自动续费上线前需要法务看吗？"
/product-legal:launch-tracker queue --days 30
/product-legal:product-incident-response
```

## 输出要求

- 先回答能不能上、能不能用、改成什么；一件事一个结论，不因为一件不能上就把别的也拦下来。
- 五级结论：阻断、高风险、待复核、有条件推进、可推进，定义见 playbook 第 2 节。
- 提问人是业务人员的，用白话，备注放文末；是法务、律师的，用报告格式。
- 没有核对的条文、地方口径标"待核对"；执法指南不写成法律。
- 没有问题的写"没有问题"。

## 测试

虚构材料试跑见仓库 `validation/product_core/`。没有执业律师复核过输出。
