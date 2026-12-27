# Phase 1.5 / Phase 2 路线图

本文件记录 Phase 1 中国大陆法基线之后的阶段交付。Phase 1.5 本地工作流层已完成并进入 active maintenance。Phase 2 中，民商事诉讼与民事执行的分析技能已经交付并经过试用（见"Phase 2 进展"一节）；真实 Provider、外部自动化仍为 future/planned。不得把本地 YAML 工作流描述为真实 Provider 或外部自动化已经完成。

## 阶段范围

- Phase 1.5（Implemented / Active）：本地、人工触发的 matter workspace、tracker、history、owner/status/deadline 和生命周期。
- Phase 2（Future / Planned）：真实 Provider、外部系统自动监控、跨境专业能力，以及会改变本机插件状态的安装/更新/回滚操作。

当前 12 个第一方插件均位于根目录并进入默认 Marketplace。阶段归类描述交付边界，不代表模块价值或加载顺序。

## 中国案例规则更新层

状态：COMPLETE。

项目已加入可更新的中国案例规则层：

- `references/china-case-authority.md`
- `references/case-authority-sources.json`
- `references/case-authority-mcp.example.json`

该层为人民法院案例库、最高人民法院发布、裁判文书网和商业法律数据库预留更新接口。案例用于类案检索、裁判规则校准和风险判断，不得作为英美法意义上的判例法。

## 工作流

### 1. Corporate M&A（Phase 1 已暴露）

路径：`corporate-legal/phase-2/`

目标：提供中国并购尽调、交割和投后整合工作流。

状态：Phase 1 root discoverability 已完成。七个根级 wrapper 委托到历史实现目录；`phase-2` 仅是存储路径，不是能力阶段。

已完成：

- `diligence-issue-extraction`
- `material-contract-schedule`
- `closing-checklist`
- `integration-management`
- `deal-team-summary`
- `tabular-review`
- `ai-tool-handoff`
- `references/test-cases-cn.md`

验收点：

- 已替换美国交易概念为中国股权/资产收购、工商登记、税务、劳动、反垄断、数据和国资审查逻辑。
- 已加入市场监管、外商投资、国资、经营者集中和行业许可等审批/备案检查。
- 已覆盖股权权属、出资瑕疵、关联交易、劳动社保、税务、许可、知识产权、数据合规、诉讼和重大合同。

### 2. Law Student（Phase 1 根模块）

路径：`law-student/`

目标：围绕中国法学院教育、法考、法条体系、请求权基础、案例研读和法律写作训练重建学习模块。

状态：Phase 1 baseline COMPLETE；根级 marketplace 已暴露。

已完成：

- 中国法学习画像。
- 法考客观题/主观题训练。
- 法条体系和请求权基础训练。
- 案例研读、课堂提问准备、闪卡、学习计划。
- 学习要点（`references/china-study-playbook.md`）、条文样板（`references/authority/`）、动态清单、回归用例（`references/test-cases-cn.md`）。

验收点：

- 已移除美国 law school、Bluebook、bar exam 和 common-law case method 默认框架。
- 输出定位为学习材料，不处理真实客户事项；看出是真的案子的，先说哪天到期、去哪里，再转出去。

### 3. Legal Clinic（Phase 1 根模块）

路径：`legal-clinic/`

目标：围绕中国法律诊所、法律援助、12348 公共法律服务、学生办案训练和导师复核重建工作流。

状态：Phase 1 baseline COMPLETE；根级 marketplace 已暴露。

已完成：

- 当事人接待和初筛。
- 法援/公服分流。
- 期限跟踪。
- 案件备忘录、文书学习稿、当事人说明信。
- 导师/律师复核队列。
- 学期交接。
- 办案要点（`references/china-clinic-playbook.md`）、条文样板、动态清单、回归用例（`references/test-cases-cn.md`）。

验收点：

- 已移除 ABA、美国学生执业规则、美国证据特权和州律师协会默认框架。
- 所有真实当事人事项均保留导师或执业律师复核门。

### 4. Legal Builder Hub

路径：`legal-builder-hub/`

目标：Phase 1 提供中国法律技能 QA、静态来源审查、变更计划和 MCP 安全边界；Phase 2 才执行安装、禁用、卸载、更新和回滚。

状态：Phase 1 baseline PARTIAL COMPLETE；物理执行能力明确列入 Phase 2。

已完成：

- 中国法技能 QA（2026-12-26 重写：审查清单 A、B、C 三档和结论，规则在 `references/china-skill-governance-playbook.md`）。
- 准许哪些来源写在本所画像里（原来的白名单文件已删）。
- 密钥写进技能、配置的检查。
- 外传、算错期限、发错盖错的处理步骤。
- 技能启用/禁用/卸载的人工操作计划。
- 更新差异和人工确认计划。
- 相关技能推荐。
- `references/test-cases-cn.md`

验收点：

- 所有外部技能必须通过中国法本土化审查。
- 禁止真实凭证入库。
- 禁止未审查技能进入默认 Marketplace。
- Phase 1 不得自动复制、改名、删除或覆盖本机技能文件。

## Phase 1.5 Implemented / Active

状态：`IMPLEMENTED / ACTIVE`（`TASK_019_PHASE1_5_WORKSPACE_RECOVERY` 于 2026-07-14 经 Gemini `ACCEPTED`）。

已交付：

- 共享规范：`references/local-workflow-contract.md` 定义本地路径、YAML 状态、active matter、owner/status/deadline、append-only history、archive/reopen、slug 安全、保密隔离、人工确认和失败恢复。
- 五模块事项空间：Product、IP、commercial、privacy、employment 均支持 opt-in 的 `status/new/list/switch/update/close/reopen/none` 生命周期。
- Product：根级 `/product-legal:launch-tracker` 支持人工 `add/import/list/update/queue/close`；`launch-watcher` 只读本地台账并由人工触发。
- Commercial：`deviation-log.yaml`、playbook proposal threshold、renewal register/run history、ID 去重和逐项人工提案审阅已经定义。
- 安全边界：所有运行状态保存在 `~/.claude/plugins/config/claude-for-legal/<plugin>/`，默认不跨事项读取，不后台运行，不自动通知，不执行法律后果性动作。

Active maintenance 只包括 schema/命令一致性、回归检查和缺陷修复。真实连接器、外部调度与通知仍属于 Phase 2。

## Phase 2 进展：民商事诉讼与民事执行（截至 2026-12-21）

以下技能都在 `litigation-legal` 插件内，输出一律为候选，须经合格律师复核；依据须经案件级依据时效包核对，未核对的事项阻断。

| 模块 | 技能 | 状态 | 验证 |
|---|---|---|---|
| C01 诉讼分析 | `matter-intake`、`chronology`、`claim-chart`、`brief-section-drafter` | 已交付，经 C01-III 至 C01-VII 多轮修订；2026-11-25 至 27 另经请求权基础接入、依据补核请求、复核状态写法统一、阻断命题不入正文、素材逐份登记、`claim-chart` 前提问题单列（第 2A 步）等修订；2026-11-30 另经时效、期限类提示以分析时点为准修订（`chronology`、`claim-chart`，PR #210）；2026-12-04 另经撰稿期限提示、法律观点不得作事实放行、他案生效裁判分列"裁判参考"与"可能免证的事实"等修订（`brief-section-drafter`、`claim-chart`，PR #214）；同日另经期限规则只约束模型自行推算和比较、律师已复核且用途相符的期限结论可照录等修订（`chronology`、`claim-chart`、`brief-section-drafter`，PR #218）；同日另经我方为原告、申请人时起始文书不主动陈述诉讼时效修订（`brief-section-drafter`，PR #222）；同日另经不利表述不入正文（PR #225）、复核用途严格限于所写部分（PR #228）等修订（`brief-section-drafter`）；2026-12-21 另经未经复核的命题可写入单独的待复核草稿修订（`brief-section-drafter`，PR #291），以及期限规则按技能分工、与执行有关的诉讼按诉讼处理并改用专门审查要点修订（规则字典、`claim-chart`、`docket-watcher`，PR #293）；2026-12-22 新增诉讼常用依据时效包样板（10 部规范 84 条，官方原文逐条比对，有效截止 2027-01-21），由规则字典和 `claim-chart` 引用 | 多宗真实材料试跑（含一次从诉请对照、律师复核到起草的完整链条）；C01-VI、C01-VII 及请求权基础虚构案例试跑与复验；2026-11-30 另 1 宗真实材料 `chronology` + `claim-chart` 试用（PR #208）；同一案件续作律师复核与三次 `brief-section-drafter` 撰稿试用（PR #212）；补入免证规范后按新规则再作撰稿试用（PR #216）；按 PR #218 规则再作撰稿试用（PR #220）；2026-12-05 另取同批第二宗真实材料，作时间线、请求权对照、律师复核与四次撰稿试用（PR #226）；2026-12-06 另取一宗非批量真实案件，按上述新规则重跑撰稿，并经补充复核后再跑（PR #234）；同日另取一宗已结非批量真实案件，按起诉时点作时间线、请求权对照、律师复核与撰稿试用，并与生效裁判对照（PR #236）；2026-12-08 另取第二宗已结非批量真实案件，按起诉时点作时间线、请求权对照、律师复核与撰稿试用，并与律师实际起诉状、生效裁判对照（PR #264）；2026-12-21 另取一宗已结的与执行有关的诉讼，按起诉前时点作收案、时间线、诉请对照、撰稿全链条对照测试（独立子代理只读插件和当时材料，评分基准事先写定）：基准 23 项命中 21、半命中 2、未漏项，结果只存所有者本地，不进仓库；均经虚构复验 |
| C03 民事执行审查 | `enforcement-review` | 已交付（规格 v1.1；技能经 S6、R1–R3、S1–S2 修订）；2026-11-27 另经文书所载届满日与审查日对照、法院文书事实表述与原始记录对照、文书所载处置障碍与其后施行规范并列、新法时间效力规定列示等修订；2026-11-30 另经时间效力规定未收入不单独阻断、金额复算只用已核对标准等修订（PR #206）；2026-12-05 另经执行和解列为候选（只登记法定前提、卷内对照与期间，不写和解条件或金额）修订（PR #232）；2026-12-07 另经卷内涉及两个以上执行依据、未指定审查对象时先请律师指定修订（PR #251）；2026-12-18 另经时效包未附原文时不得以转述编号判断项次修订（PR #288）；2026-12-20 新增执行常用依据时效包样板（15 组条文，官方 DOCX 文字层逐字核对，有效截止 2027-01-19），检索目录同步补入（PR #289） | 9 宗虚构案件试跑与复验；8 宗类型不同的真实案件试用（第三宗在材料全部读取后补充复查；第五、六宗以律师受托时、第七宗以律师阅卷后、第八宗以终结执行裁定作出后为审查时点，之后形成的材料留作对照，PR #230、#238、#242、#260；第六宗补核依据后重跑，PR #241；第八宗依据确认见 PR #261）；各轮试用中记录人的工作方法汇总为记录人操作规程（PR #239，PR #243 补入 P6、P7）；2026-12-18 至 12-20 以 10 宗真实案件的申请书草稿做对照测试（独立子代理只读插件、卷宗与草稿，记录人事先写评分基准）：基准 40 项命中 35、半命中 3、基准有误 2、未漏项；新发现抽查 24 项属实 23 项；结果只存所有者本地，不进仓库。虚构对照：补入样板条文后阻断由 17 项降至 3 项（`validation/c03_authority_template/`） |
| 请求权基础方法 | 独立仓库 `claim-basis-cn`；本仓库 `references/claim-basis/` 为 v0.4.0 只读副本（2026-12-11 由 v0.3.0 升级） | 2026-11-25 起由 `claim-chart` 第 3A 步调用（覆盖规则见 `VENDORED.md`）；`matter-intake`、`demand-draft` 只作分流，`enforcement-review` 不接入（2026-11-26 决定）；2026-12-11 起依据检索改为官方来源先行，副本不执行数据层检索（交接 PR #277）；同日全仓库依据来源规则合并为 `references/legal-source-rules.md` 一套，状态用语统一为已核对、律师已确认、待核对 | C01-VI 与上游 CB-01、CB-09 虚构案例试跑及复验；2 宗真实案件试用 |

已知并经所有者接受、留待真实使用中观察的事项：

- C03（2026-12-20 实案对照测试）：卷内只载查封期限长度、未载届满日的，技能不推算届满日，可能漏报已届满措施；每案耗时约 10—19 分钟、约 20—39 万 tokens。是否放宽推算由所有者决定。

- C01 金额口径核对：一处主张、另一处明确不主张的口径差异，不列入核对表；
- C03：前提事实在卷内完全没有的事项，只标律师复核、未阻断；有材料组未审阅时，后四类候选会全部阻断。
- C03：时间效力规定可能列得偏宽；"所载届满日早于审查日"的对照可能用到措施期限以外的日期（如履行期）；同一共通不利条件逐行重复标示，输出篇幅较长（2026-12-06、12-07 两轮试行"审查要览 + 本节共通去重"，复验中均有候选事项不再单列，篇幅也未缩短，均未合入，PR #245、#248；所有者 2026-12-07 决定不再处理，留待真实使用中观察。另：同一卷宗多次运行之间，候选事项、篇幅和状态均有较大波动）。
- C01 `claim-chart`：可能推算日期或时间跨度（已标律师复核，未据此判断时效）；时效、期限类提示已改为以分析时点为准（PR #210），其他日期跨度的推算仍在观察；利息起算日候选"起诉日"未提示经诉前调解的案件法院可能以调解后受理的日期计算（PR #264，单宗出现，观察）；
- C01 `brief-section-drafter`：命题以另一个被阻断命题所载事实为前提时，引用门只逐个命题判断，不识别依赖关系；复核人允许"援引他案认定作印证"时，免证规范未收入时效包的仍阻断（偏保守，待真实使用观察）；

治理与工具：

- V8 关口记录链与 V8-B 签名机制已建成，所有者已完成安装确认；C03 技能的输出不经 V8 链，不能据此主张已通过 V8 复核。
- 图片中文识别（Route A）：Tesseract 中文基准测试结论为"不通过"，专用识别引擎暂缺；图片内容只能取自文字层或人工目视，关键日期、金额、签章标 `[律师复核]`。

相关文件：`docs/phase2/track-c/`、`docs/phase2/route-b/`、`docs/phase2/route-a/`。

## Phase 2 Backlog

- Employment 跨境用工、EOR、目标法域税务/移民及当地律师协作专业包。
- Legal Builder Hub 物理安装、更新、回滚、禁用、卸载与远程 registry sync。
- WPS、商业法律数据库、企业协同、产品管理、法院/仲裁等真实 Provider。
- 外部系统自动监控、定时触发和通知投递。

## 后续维护入口

| 方向 | 文件/模块 | 建议周期 |
|---|---|---|
| 案例规则更新 | `references/case-authority-sources.json` | 活跃模块每周，非活跃模块每月 |
| 法律法规更新 | `references/china-legal-standards.md` 与各模块 references | 每月或重大修法时 |
| 连接器落地 | `CONNECTORS.md`、各 `.mcp.json` | 按供应商或内部系统推进 |
| 回归用例维护 | 各 `references/test-cases-cn.md` | 每次重大 Prompt 修改后 |
| Phase 1.5 工作流 | `references/local-workflow-contract.md`、五模块 workspace、Product tracker、Commercial state files | 每次 lifecycle/schema 修改后运行回归 |
| Phase 2 集成 | Provider、外部自动化、跨境专业包、技能生态执行 | 单独验收后迭代 |
| 技能生态治理 | `legal-builder-hub/` | 每次新增、安装、禁用、更新社区技能时 |

最近一次法规更新核查：2026-11-29（PR #197–#202）。核查范围：
- 最高人民法院网"司法解释"栏目 2024-03 至 2026-11 的 40 条；
- 《仲裁法》（2025 修订）、《反不正当竞争法》（2025 修订）、《商标法》（2026 修订）全文；
- 全仓库按条号引用的法律。

修订涉及 `litigation-legal`、`ip-legal`、`employment-legal`、`corporate-legal` 和 C03 通用依据目录。下次核查须关注（2026-12-21 更新）：
- 《商标法》修订本自 2027-01-01 施行。`ip-legal` 按适用时点选用版本，对照表 34 行在 `ip-legal/references/china-ip-playbook.md` 第 16 节，列出影响期限、要件的主要变化（含异议期由三个月改为二个月），依据国家知识产权局官网两版全文逐条核对（2026-12-21）；施行日当天无须再改。新旧法衔接仍待正式文本，继续观察：
  - 最高人民法院《关于适用〈中华人民共和国商标法〉时间效力的若干规定（征求意见稿）》和修改商标授权确权行政案件规定的征求意见稿（2026-09-14 公布，均拟自 2027-01-01 施行）；
  - 国家知识产权局《施行修订后的商标法相关业务处理办法（征求意见稿）》《商标审查审理指南（征求意见稿）》（2026-09-28 公布）；
  - 上述各件截至 2026-12-21 官方栏目均无正式文本；正式公布后，更新 `china-ip-playbook.md` 第 16 节"跨过 2027-01-01 的事"和 `ip-legal/references/currency-watch.md`；
- 公司法司法解释征求意见稿（2025-09-30）是否正式发布：截至 2026-12-25 未见正式发布（国家法律法规数据库和最高人民法院官网司法解释栏目均已核对），继续观察；发布以后，公司法规定（一）至（五）可能废止，`corporate-legal` 条文样板和出资责任、股权转让技能要整体重核；
- 《网络安全等级保护条例》：2026-12-10 核查，仍未公布，国务院 2026 年度立法工作计划列为"预备制定"；继续观察；
- 《网络安全法》（2025 修正，2026-01-01 施行）等级保护制度现行条号为第二十三条（原第二十一条），已据国家网信办官网全文核对并写入 `ai-governance-legal` 法规表（2026-12-10），移出观察；
- 诉讼时效规定（法释〔2008〕11号，2020 修正）：最高法官网的修改决定删去原第二、五、二十条并调整条文顺序，原第六条（未约定履行期限合同的起算）修改后即现行第四条，全文共二十一条；与所有者此前确认一致（2026-12-10），移出观察；
- `litigation-legal/references/china-enforcement-authority-pack-template.md`：执行常用依据时效包样板有效截止 2027-01-19，到期前重新核对效力状态和原文；
- `litigation-legal/references/china-litigation-authority-pack-template.md`：诉讼常用依据时效包样板（108 条，其中 24 条 2026-12-24 补入）有效截止 2027-01-21，与上一项一并重新核对；
- `litigation-legal/references/china-trial-authority-pack-template.md`：庭审、送达和二审依据时效包样板（101 条，2026-12-23 建）有效截止 2027-01-22，与上两份一并重新核对；
- `commercial-legal/references/china-contract-authority-template.md`：合同审查常用条文样板（164 条和两件批复，2026-12-24 建）有效截止 2027-01-23，一并重新核对。过期后，合同审查的依据状态须改写"待核对"。
- `employment-legal/references/china-employment-authority-template.md`：劳动用工常用条文样板（368 条、五件部门文件、指导性案例裁判要点 13 件，2026-12-24 建，2026-12-25 补）有效截止 2027-01-23，一并重新核对；下次一并查两件：《新就业形态劳动者权益保障办法》（2026-10-08 征求意见）有没有正式公布，超龄劳动者的工伤保障办法有没有出台；另查《职工带薪年休假条例》的修订有没有公布，2027-01-01 施行的《医疗保障法》有没有配套办法；
- `corporate-legal/references/china-company-authority-template.md`：公司法常用条文样板（288 条、指导性案例裁判要点 5 件、法答网答问 2 题，2026-12-25 建；2026-12-26 补收经营者集中申报标准、2027 年节假日安排和北大法宝文本 6 条，后者状态"待核对"，重新核对时到国家法律法规数据库逐字比对）有效截止 2027-01-24，一并重新核对。过期以后引用的，写"待核对"；
- `privacy-legal/references/china-privacy-authority-template.md`：个人信息保护常用条文样板（135 条、App认定方法全文等，2026-12-25 建）有效截止 2027-01-24，一并重新核对；同时查三件征求意见稿有没有正式公布：《互联网应用程序个人信息收集使用规定》《大型个人信息处理者个人信息保护规定》、GB/T 35273 修订；
- `product-legal/references/china-product-authority-template.md`：产品合规常用条文样板（342 条，另有执法指南、公告、通知的条目，2026-12-25 建）有效截止 2027-01-24，一并重新核对；同时查：价格法修正草案有没有公布，市场监管总局有没有新的"修改部分规章的决定"（国家规章库有时仍显示修改以前的文本，例如网络交易监督管理办法第18条），充电宝新认证规则的公告原文，2027-01-01 施行的行政处罚裁量规定；
- `regulatory-legal/references/china-regulatory-authority-template.md`：监管合规常用条文样板（260 条、国务院文件和司法部问答 21 个段落、2027 年放假通知，2026-12-25 建）有效截止 2027-01-24，一并重新核对；同时查：市场监管行政处罚裁量规定已于 2027-01-01 施行，样板里"施行以前用 2022 年指导意见"的说明要改；价格法修正草案有没有通过；司法部“扫码入企”通知有没有公布正文；网信部门的裁量基准和处罚公示办法要不要收入；
- `ai-governance-legal/references/china-ai-authority-template.md`：AI 治理常用条文样板（232 条、最高人民法院意见和公告通知 25 个段落，2026-12-26 建）有效截止 2027-01-25，一并重新核对；同时查：数字虚拟人的专门规定、互联网信息服务管理办法的修订、人工智能法有没有公布；GB/T 45654—2025、GB 45438—2025 的编号和要点对照国家标准全文公开系统（现在是待核对）；省级网信部门的登记、备案材料清单；
- `ip-legal/references/china-ip-authority-template.md`：知识产权常用条文样板（506 条、批复和审查指南 21 个段落、专利收费表，2026-12-26 建）有效截止 2027-01-25，一并重新核对；同时查：商标法新旧衔接的两份征求意见稿、商标审查审理指南有没有正式公布，商标法实施条例的修订，侵犯专利权解释（三），中国版权保护中心软著申请表关于 AI 的承诺（现在是待核对），国家法律法规数据库有没有换上 2026 年修正的著作权解释；
- `legal-clinic/references/china-clinic-authority-template.md`：法律诊所常用条文样板（440 条和一件批复，2026-12-26 建）有效截止 2027-01-25，一并重新核对；同时查：超龄劳动者工伤保障办法有没有公布，法律援助案件程序规定、劳动人事争议仲裁办案规则、普通高等学校学生管理规定有没有修订，2027-01-01 施行的《医疗保障法》对工伤由医保先付的影响，`skills/deadlines` 里的放假日期到 2028 年要换；
- `law-student/references/china-study-authority-template.md` 和 `law-student/references/authority/`：法律学习常用条文样板（1,498 条、刑法修正案（十二）、两件批复和抢劫指导意见节选，2026-12-26 建）有效截止 2027-01-25，一并重新核对；同时查：司法部 2027 年法考大纲（往年五月）和公告（往年六月）有没有公布，公布以后改 `china-study-playbook.md` 第 4 节的日期、合格线和 `test-cases-cn.md` 里按日子写的用例；刑事诉讼法、民事强制执行法有没有新的；2027-01-01 施行的商标法、检察公益诉讼法、医疗保障法要从 `currency-watch.md`"还没有施行的"挪到"已经施行的"；
- `legal-builder-hub/references/china-governance-authority-template.md`：技能治理条文样板（38 条和"较大网络安全事件"分级标准，2026-12-26 建）有效截止 2027-01-25，一并重新核对；同时查 Claude Code 官方文档的插件各页有没有改（安装范围、`@synced`、自动更新、管理设置），改了的话改 `china-skill-governance-playbook.md` 第 2、7 节；
- 《住房公积金管理条例》已于 2026-08-10 修订，2026-09-20 施行，条号有变动（如罚则改为第三十九、四十条），据国家法律法规数据库核对，写入劳动用工条文样板；
- `product-legal/references/currency-watch.md`：2026-12-12 两条第 3 层来源改用浏览器在第 1 层补核，经所有者确认，最后人工核验日更新为 2026-12-12，移出观察；2026-12-25 改写为动态清单，与条文样板一并在 2027-01-24 以前核对。

2026-12-21 补充核查：最高人民法院同日公布《关于适用〈中华人民共和国涉外民事关系法律适用法〉若干问题的解释（三）》（法释〔2026〕21号，2027-01-01 施行），已据官网全文把线索写入 `commercial-legal` 争议解决规则、`corporate-legal` 股权转让审查和 `litigation-legal` 核心规则。

民事强制执行法草案已由全国人大宪法和法律委员会报告终止审议（全国人大常委会公报 2024 年第四号），移出观察列表。

2026-12-07 补充修订（PR #258）：`ip-legal` 中引用法条号的五个技能（`infringement-triage`、`clearance`、`fto-triage`、`takedown`、`cease-desist`），改为引用前先读取核心规则；惩罚性赔偿司法解释线索移至核心规则的"各类知识产权共通"一节。

## 总结

Phase 1 已完成核心中国法内容和 12 根模块基线，Phase 1.5 已完成本地状态化工作流。剩余工作重点是：

1. 增强 Practice Profile 丰富度。
2. 维护 Phase 1.5 本地 workflow contract 与回归覆盖。
3. 仅在独立验收后，于 Phase 2 落地真实 MCP 连接器和外部自动化。
4. 接入经授权、可持续更新的案例与监管数据源。
