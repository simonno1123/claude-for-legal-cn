# 要办的事和命令

命令名以仓库里的文件夹为准，`scripts/test-marketplace-consistency.py` 会检查有没有写错。**不要整张发给用户，** 挑他问的几行。用户没有装那个插件的，说要先装。

| 哪一类 | 要办的事 | 命令 |
|---|---|---|
| 劳动 | 员工要开除、试用期不合格、裁员 | `/employment-legal:termination-review` |
| 劳动 | 算经济补偿、赔偿金 | `/employment-legal:severance-calculator` |
| 劳动 | 没交社保、少交，员工以此要走 | `/employment-legal:social-insurance-audit` |
| 劳动 | 加班、年休假、工资怎样算 | `/employment-legal:wage-hour-qa` |
| 劳动 | 员工手册、新旧两版比较 | `/employment-legal:handbook-audit`；`/employment-legal:handbook-updates` |
| 劳动 | 写一项人事制度 | `/employment-legal:policy-drafting` |
| 劳动 | 录用通知、劳动合同、试用期 | `/employment-legal:hiring-review` |
| 劳动 | 算不算劳动关系（外包、合作、退休返聘） | `/employment-legal:worker-classification` |
| 劳动 | 内部调查 | `/employment-legal:investigation-open` |
| 合同 | 审合同，不知道是哪一类 | `/commercial-legal:review` |
| 合同 | 采购、销售 | `/commercial-legal:vendor-agreement-review` |
| 合同 | 保密协议 | `/commercial-legal:nda-review` |
| 合同 | 软件、云服务 | `/commercial-legal:saas-msa-review` |
| 合同 | 哪天到期、要不要续 | `/commercial-legal:renewal-tracker` |
| 诉讼 | 新案子，先看管辖、时效、保全 | `/litigation-legal:matter-intake` |
| 诉讼 | 收到法院、仲裁委的文书，算日子 | `/litigation-legal:court-order-triage` |
| 诉讼 | 收到律师函、催款函 | `/litigation-legal:demand-received` |
| 诉讼 | 发律师函 | `/litigation-legal:demand-draft` |
| 诉讼 | 查最高人民法院法答网怎样答复（法条、案例查过以后） | `/litigation-legal:fadawang-qa` |
| 诉讼 | 请求、抗辩、证据对照，看案子弱在哪里 | `/litigation-legal:claim-chart` |
| 诉讼 | 写起诉状、答辩状、上诉状、代理意见 | `/litigation-legal:brief-section-drafter` |
| 诉讼 | 开庭、证人 | `/litigation-legal:witness-trial-prep` |
| 诉讼 | 有生效判决、调解书、裁决书，对方不给钱：整理执行材料、期限、线索 | `/litigation-legal:enforcement-review`（只整理卷宗，不替人查财产）；写执行申请书用 `/litigation-legal:brief-section-drafter` |
| 诉讼 | 还没有判决，对方不给钱 | `/litigation-legal:demand-draft`；`/litigation-legal:matter-intake` |
| 诉讼 | 向老板、客户汇报案件 | `/litigation-legal:matter-briefing` |
| 公司 | 股东没有出资、能不能追股东 | `/corporate-legal:capital-contribution-audit` |
| 公司 | 股权转让、质押 | `/corporate-legal:equity-transfer-pledge-review` |
| 公司 | 会议记录、书面决议 | `/corporate-legal:board-minutes`；`/corporate-legal:written-consent` |
| 公司 | 章程、治理 | `/corporate-legal:articles-of-association-audit`；`/corporate-legal:governance-audit` |
| 公司 | 并购尽调、交割 | `/corporate-legal:diligence-issue-extraction`；`/corporate-legal:closing-checklist` |
| 个人信息 | 这样收集、使用行不行 | `/privacy-legal:use-case-triage` |
| 个人信息 | 数据处理协议 | `/privacy-legal:dpa-review` |
| 个人信息 | 泄露了 | `/privacy-legal:pi-incident-response` |
| 个人信息 | 影响评估 | `/privacy-legal:pia-generation` |
| 个人信息 | 有人要求查询、删除 | `/privacy-legal:pi-rights-request` |
| 产品 | 产品上线 | `/product-legal:launch-review` |
| 产品 | 广告、宣传语 | `/product-legal:marketing-claims-review` |
| 产品 | 产品伤了人、要召回 | `/product-legal:product-incident-response` |
| AI | AI 功能能不能上线、要不要备案 | `/ai-governance-legal:use-case-triage` |
| AI | 采购 AI 工具的合同 | `/ai-governance-legal:vendor-ai-review` |
| AI | 公司内部 AI 使用规定 | `/ai-governance-legal:policy-starter` |
| AI | AI 说错话、被投诉 | `/ai-governance-legal:ai-incident-response` |
| 监管 | 来检查、责令改正、要罚款 | `/regulatory-legal:enforcement-response` |
| 监管 | 新规影响哪些制度 | `/regulatory-legal:policy-diff` |
| 知识产权 | 被抄、被说侵权，不知道走哪条路 | `/ip-legal:infringement-triage` |
| 知识产权 | 名字、商标能不能用 | `/ip-legal:clearance` |
| 知识产权 | 链接被投诉下架 | `/ip-legal:takedown` |
| 知识产权 | 员工带走资料 | `/ip-legal:trade-secret` |
| 知识产权 | 产品里的开源组件（技能的许可证只能参考） | `/ip-legal:oss-review` |
| 诊所、援助 | 来了一位当事人 | `/legal-clinic:client-intake` |
| 学习 | 备考计划、练题、看案例、作业意见 | `/law-student:study-plan`；`/law-student:bar-prep-questions`；`/law-student:case-brief`；`/law-student:legal-writing` |
| 技能 | 这个技能、插件能不能用 | `/legal-builder-hub:skills-qa` |
| 技能 | 停用、出事了 | `/legal-builder-hub:disable` |

## 现在没有的

这些没有专门的技能，直说没有，再说能帮哪一部分：

- **建设工程施工合同：** 通用条款用 `/commercial-legal:review`；资质、招标、违法分包、签证、结算、质保金、优先受偿权、鉴定要律师自己列。
- **刑事辩护；** 房产买卖、婚姻家事、继承（诊所插件只管到诊所常见的几类）；税务；涉外仲裁和外国法。
- 把起诉状一键套成法院的表格、网上立案、登录法院系统、代签、代交费。可以写内容，由律师自己填、自己交。
- 自动查企业信息、财产、别的官司：要自己接北大法宝、企查查一类的数据库，或者到国家企业信用信息公示系统、中国执行信息公开网、中国裁判文书网查。
- 预测胜诉率。看案子强弱用 `/litigation-legal:claim-chart`。
- 录音转文字、一般的会议纪要（股东会、董事会的用 `/corporate-legal:board-minutes`）、盖电子章、合并 PDF。

诊所（`legal-clinic`）和学习（`law-student`）的技能，不推荐给律师办自己的案子。
