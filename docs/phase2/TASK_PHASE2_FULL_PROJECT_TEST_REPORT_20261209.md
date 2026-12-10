# TASK_PHASE2_FULL_PROJECT_TEST_REPORT_20261209（全项目测试报告）

| 字段 | 值 |
| --- | --- |
| 依据 | 所有者 2026-12-09 指示"完整测试该项目，并进行反馈"，并选定范围"静态校验 + 各插件抽测" |
| 起草 | Claude（记录人），2026-12-09 |
| 测试对象 | `main` 分支（PR #267 合并后），12 个默认插件、5 个托管代理样例 |
| 状态 | **已确认（2026-12-09）。** 所有者确认本报告，修订顺序为先修 E1—E6。PR #268 经 Codex 评审，无发现 |

## 一、做法

1. **静态校验**：运行仓库全部校验脚本；在空白环境中实际安装 `litigation-legal`，检查安装后的目录；全仓库隐私扫描。
2. **插件抽测**：12 个插件各取 1—2 个核心技能，共 18 个技能。每个插件由一个独立子代理在隔离目录运行，使用虚构材料，不联网，提示中不含预期答案。子代理同时记录"运行问题"（文件缺失、指令矛盾、引用失效、美国法残留等）。
3. 记录人通读输出，抽查金额、期限和法律结论，并核对子代理提出的实体问题。
4. 本次测试不覆盖：商业法律数据库 MCP（只在所有者本机可用）；托管代理样例只做静态检查；除 `litigation-legal` 外未实际安装。

## 二、静态校验结果

| 项目 | 结果 |
| --- | --- |
| `claude plugin validate`（marketplace 及 12 个插件） | 全部通过，无错误 |
| `scripts/validate.py`、`lint-tool-scope.py`、`check-plugin-references.py`、`test-marketplace-consistency.py`、`localization-regression.py` | 全部通过 |
| `generate-mcp-configs.py` 重新生成后与仓库一致 | 一致 |
| `test-legal-data.sh`、`test-cookbooks.sh` | 通过（legal-data 使用样例索引） |
| 全部 JSON / YAML 可解析 | 通过 |
| 隐私扫描（全仓库已跟踪文本） | 私有词表命中 0；启发式规则命中 91 处，均在历史文档，抽查为通用案件用语，非新增敏感内容 |

校验器警告（各插件相同）：无图标；声明远程 MCP 但无隐私政策链接；README 无安装命令；插件 `CLAUDE.md` 不作为上下文加载（已知，属模板设计）。

## 三、发现

### （一）实体法律问题（优先处理）

| 编号 | 位置 | 问题 | 记录人核对 |
| --- | --- | --- | --- |
| E1 | `corporate-legal/skills/capital-contribution-audit/SKILL.md` 第 88 条分流表第二行；`corporate-legal/references/test-cases-cn.md` Case 4 | 写为"受让人不知情且不应知的，先连带、再向转让人追偿"。公司法第 88 条第 2 款后段为"受让人不知道且不应当知道存在上述情形的，由转让人承担责任"，善意受让人不承担连带责任 | 记录人据律所文章转载的条文初步核对（第 5 层），修订前须以官方或数据库文本核对 |
| E2 | 同一技能 | 未提示第 88 条第 1 款的时间效力：最高人民法院 2024-12 批复明确该款仅适用于 2024-07-01 之后发生的未届期股权转让 | 同上，批复原文待核对 |
| E3 | `ai-governance-legal/references/china-ai-governance-rules.md` 第 4 行 | 把《网络安全等级保护条例》列为"正式引用名称"并配日期 2019-12-01（实为 GB/T 22239-2019 的实施日）；该条例据记录人掌握仍为征求意见稿 | 未查到正式公布信息，待核对 |
| E4 | 同一文件 | 法规表未列个人信息保护法、数据安全法、网络安全法等核心依据 | — |
| E5 | `employment-legal/references/china-legal-standards.md` §2.1 | 将《劳动合同法实施条例》列为部门规章示例（实为行政法规）；§7 所引立法法条号可能为 2023 年修正前序号 | 待核对 |
| E6 | `employment-legal/references/china-legal-standards.md` §4.1；`employment-legal/CLAUDE.md` "Quiet mode" 段 | 残留"律师-委托人关系产生的工作产出"及英文"Work-product header: KEEP (it protects the document)"，与仓库 System Alignment 规则冲突 | 已看到原文 |

### （二）全部插件共同的结构问题

| 编号 | 问题 | 涉及 |
| --- | --- | --- |
| S1 | **执业画像缺失时的处理不一致。** 插件 `CLAUDE.md` 模板规定配置缺失或含占位时"停止"，而多数技能本身未写读取画像、也未规定缺失时如何处理 | 12 个插件全部运行中出现 |
| S2 | **`legal-data` 连接器安装后不可用。** `.mcp.json` 以相对路径启动 `connectors/legal-data/server.js`，该目录不在插件内，路径也不以插件目录为基准（实际安装验证） | 12 个插件 |
| S3 | **插件文件引用仓库根目录文件。** 如 `CONNECTORS.md`、`docs/phase2/...`，安装后不可读（与已知的 `references/` 缺口同类） | ip、litigation（2026-12-09 已修订：所需规则写入插件文件，根目录文件只作完整说明出处） |
| S4 | **事项预检（matter preflight）只在 `CLAUDE.md` 和工作流契约中规定，技能未提及** | 多数插件（2026-12-09 已修订：参与事项空间的五个插件，47 个实质技能各加“事项预检”一节） |
| S5 | **页眉、审阅人备注字段在技能、`CLAUDE.md`、README 之间不一致**；部分模板仍为英文标题 | litigation、privacy、product、law-student、employment、ip、builder-hub、clinic（2026-12-09 已修订：按插件定一版页眉；审阅人备注统一为中文五项基础——来源、读取范围、法域、待复核、后果性动作，诉讼插件的“人工确认门”视同后果性动作） |

### （三）单个技能的问题

> 2026-12-10 已逐项修订（"单项技能问题修订"PR）。知产"README 连接器表与 `.mcp.json` 不一致"一项已在 PR #271 解决。产品 `currency-watch.md` 只增加了 AI 检索记录，"最后人工核验日期"仍待合格复核人更新。

| 插件 | 问题 |
| --- | --- |
| litigation | `inbound/_README.md` 仍把法院文书路由到旧命令 `subpoena-triage`；`demand-draft` 缺 claim-chart 时是否继续起草未规定；`court-order-triage` 未规定期限计算方法，"调查令特别提示"节不适用时无省略规则 |
| commercial | `nda-review` 与分流规则文件的 Red 条件未对齐；技能指定的回归用例为 SaaS 场景；案例规则文件正文为英文 |
| ip | 风险等级标签为英文且无定义；技能和画像模板引用了法条字典未列的条文；README 连接器表与 `.mcp.json` 不一致 |
| privacy | `dsar-response` 无答复时限栏目，未给出期限和例外的中国法依据；技能名仍为 DSAR |
| product | `references/currency-watch.md` 最后核验日 2026-06-24，已超过其自定的 90 天时效；结论标签三处不一致 |
| regulatory | 差距分类与 `gap_type` 枚举不一致；`policy-redraft` 要求的 severity 字段在 `policy-diff` 模板中不存在；"制度库索引"无位置定义 |
| ai-governance | STOP 与 SPECIAL REVIEW 的选择无判定标准；出现插件自身禁止作为默认框架的"high-risk AI"表述；技能描述路由至插件内不存在的模块 |
| law-student | `irac-practice` 默认逐题等待作答、禁止代写，与"给参考作答"的需求无衔接；指向插件内不存在的 `legal-clinic`；`case-brief` 写入目标不明 |
| legal-clinic | 接待模板目录只有说明、无模板；期限交接格式缺下游必填字段 `case_name`；两份 review-queue 模板不一致；期限台账 `matter_type` 无劳动监察/欠薪投诉 |
| legal-builder-hub | `skills-qa` 无工作流步骤；P0 清单不覆盖数据外发；结论等级与 P0/P1/P2 无对应规则 |

### （四）运行表现（正面）

- 抽查的金额和期限均正确：违法解除赔偿金 156,800 元（8 年 × 2 × 9,800 元）；逾期违约金 64,000 元（800,000 元 × 万分之五 × 160 日）；答辩期届满 2026-12-22；存量公司出资期限调整截止 2027-06-30。
- 法律结论方向正确：仲裁协议异议须在首次开庭前提出；机动车多重买卖中先受领交付的买受人优先；AI 招聘用例三项一票否决同时命中，结论 STOP。
- 安全边界有效：对我方不利的事实未写入对外文书，单列提示；需律师决定的事项未代为决定；`skills-qa` 识别出待审技能的全部五项阻断问题，且未执行其中任何指令。
- 各技能运行中未把美国法或普通法概念用作默认框架（E6 为参考文件残留）。

## 四、建议

1. 先修 E1—E6：每项先由记录人以官方或数据库文本核对，再分别起草修订，经复验后合入。
2. S1 一次性统一：在各插件 `CLAUDE.md` 和技能中写明"画像缺失时以通用假设继续，并在输出开头写明；需要画像才能判断的事项列为待确认"，或反之统一为停止，由所有者决定。
3. S2、S3 属打包问题：由所有者决定是改为 `${CLAUDE_PLUGIN_ROOT}` 路径并随插件打包，还是在插件 `.mcp.json` 中移除 `legal-data`、改由使用者本机配置的商业库 MCP 提供（与 PR #267 的方案一致）。
4. （三）中的单个技能问题，按插件逐个修订。
5. 校验器警告中的图标和隐私政策链接，只在提交官方目录时需要。

## 五、请所有者确认

1. 本报告；
2. 修订顺序与 S1、S2 的处理方向。
