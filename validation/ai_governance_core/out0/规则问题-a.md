# 规则问题（ai-governance-legal，AG-01 和 AG-06 两件事中碰到的）

本次没有联网。涉及法律内容的判断来自模型知识，改规则前要对照官方原文；涉及文本矛盾的，引文本身就能证明。

## 一、我确定错的

### 甲、法律内容错误或缺失

**1. 没有"登记"这条路，两件事都卡在这里。**
`references/china-ai-governance-rules.md` 只有 "Generative AI service filing path"，全插件没有提到生成式人工智能服务的"登记"。调用已备案模型的应用在省级网信办走登记，并要公示模型名称和备案号，这是 AG-01"人家备案了我们是不是不用办"和 AG-06"作文批改"的核心答案。
后果：照插件写，只能告诉用户"查备案路径"，既答不了问题，也看不出"作文批改"缺公示。用户台账里的 `registered` 在插件里没有对应的取值。
建议：第 2 节加"备案 / 登记 / 都不需要"三分，写明调用已备案接口的应用该走哪条，以及公示义务。

**2. 没有任何办理期限，也没有"变更备案"。**
第 1 节只写 "Algorithm filing through the Internet Information Service Algorithm Filing System."。没有写上线后十个工作日内备案、变更后十个工作日内办变更、公示备案编号。
后果：AG-06 里唯一当天到期的事（12 月 14 日换模型，12 月 28 日到期），照插件做会完全漏掉。
建议：写入三个期限和工作日算法，台账加"最近一次模型变更日期"。

**3. 没有《人工智能拟人化互动服务管理暂行办法》，也没有"情感陪伴"触发条件。**
"Governing Regulations" 表最后一条是 2025-09-01 的标识办法；`currency-watch.md` 的 "Must-Watch Topics" 和 `CLAUDE.md` 的 "P0 Launch Gates" 也都没有。
后果：全部材料里风险最大的"小桥老师"，照插件只会当成普通生成式人工智能加未成年人处理。

**4. 安全标准的编号写错，而且已经被取代。**
"use TC260-PG-20241A, `生成式人工智能服务安全基本要求`, as the operational baseline"（`china-ai-governance-rules.md`；`CLAUDE.md`、`currency-watch.md`、`security-assessment`、`vendor-ai-review`、`policy-starter` 同错）。这份文件的编号是 TC260-003；TC260-PG 是"网络安全标准实践指南"系列的编号。现在应当用 GB/T 45654—2025。
题量也对不上：规则表写 "Overall safety test set, with 2,000"，`security-assessment` 第 3 节写 "Safety assessment test set, with 2,000"，而 "Overall safety test set size" 没有数字。

**5. "24 小时报告"到处都有，但没有一处写依据。**
"Report to the local CAC within 24 hours where required."（规则表）；"24-hour report mechanism"（`CLAUDE.md` P0）；`ai-inventory`、`security-assessment`、`policy-starter` 同样。规则表自己说各项义务"均应可溯源至本表"，这一条溯不到。README 的同一项则没有写 24 小时。
据我所知，《生成式人工智能服务管理暂行办法》第十四条没有小时数，网络安全事件报告对一般单位是较大以上事件 4 小时内。用户正好问的就是这个，插件会把一个查无出处的数字当成 P0 门槛交给他，而真正更短的 4 小时却没有写。

**6. 把等保当成上线否决项，而且五处标准不一样。**
"`STOP`: Real-name, ICP/App filing, ICP License, MLPS, … red line blocks launch."（规则表）。表里给的依据只有网络安全法第二十三条，那是持续义务，不是上线许可。
缺什么才算触发，各处写法不同：`CLAUDE.md` 是 "lacks MLPS 2.0 assessment **status**"；`use-case-triage` 是 "no MLPS 2.0 assessment **plan**"；`security-assessment` P0 是 "MLPS 2.0 assessment **report**"；`policy-starter` 是上线前要有 "assessment status"；README 是 "must **check** MLPS 2.0 status"。
后果：按 report 判，AG-01 两个功能都要停，等于支持技术总监的错误说法；按 plan 判，补一份计划就能过。

**7. 标识义务写窄了，示例还给了反的答案。**
规则只在深度合成一节写 "Visible marking in a prominent place where synthetic content may mislead the public"。`ai-systems-schema.yaml` 和 `ai-inventory` 的示例是面向公众的客服大模型，却写 `visible_marking: not_applicable`、`implicit_watermark: not_applicable`。智能对话属于要标识的服务。照示例填，"问问禾苗"会被填成不用标识。
规则表收了标识办法，正文没有使用；强制性国家标准 GB 45438—2025 没有收。

**8. 关键门槛"舆论属性或社会动员能力"没有定义。**
规则表和 P0 反复用 "Public opinion attributes or social mobilization capability"，没有写怎么判断，也没有收那份安全评估规定。AG-01 特意交代"没有论坛、没有评论区"，插件没有给出这个事实该怎么用。

**9. 孩子和人脸的硬要求没有写出来。**
只有 "children's personal information … without lawful basis and controls" 这类泛称。没有 14 周岁分界、监护人同意、专门处理规则，也没有收《儿童个人信息网络保护规定》和《未成年人网络保护条例》。深度合成一节没有写提供人脸生成、编辑功能要单独做安全评估，对被编辑者只写了 "Authorization for another person's portrait"，没有写单独同意。这几项是"宝宝长大照"最硬的理由，全靠我自己补。

**10. 没有写手机号注册算实名。**
P0 第一条是 "lacks real-name authentication"，各处都没写什么算满足。照字面做，会要求母婴 App 加身份证认证。深度合成规定明文列了移动电话号码。

### 乙、插件文本自相矛盾、有漏洞或没用

**11. 用户提供的传闻可以当结论依据。**
"仅使用中国官方或用户提供来源作中国结论"（`reg-gap-analysis`）。AG-06 的六条消息都是"用户提供"，照字面，家长群截图里的《人工智能法》也能用。这与 `legal-source-rules.md` 的"不能核对的记'待核对'"冲突。技能里也没有核实用户消息的步骤。

**12. 供应商没给备案号，两个技能的结论不同。**
`vendor-ai-review`："required China filing/security assessment evidence is missing, output `STOP / Critical`"。`use-case-triage`："Not yet confirmed (facts incomplete, status unverified)" 归 `SPECIAL REVIEW`。乙公司正是"没有提供"。我按后者处理，靠合同第 9 条等已确认的缺失才定 STOP。

**13. 用户是谁，规则互相打架。**
`CLAUDE.md` 第 1 条假设"用户为律师或企业法务"，没有写"用户已经说明身份的，以其说明为准"。小周明说不是律师，我没有照这条假设做。
`CLAUDE.md` 规定两种页眉，`use-case-triage`、`ai-inventory`、`vendor-ai-review` 等模板却只写死律师版；`security-assessment`、`reg-gap-analysis` 的模板没有页眉也没有审阅人备注。合规经理算哪一种，没有写。

**14. 只管上线前，不管已经在用的系统。**
P0 和分类表全按 "before launch" 写。"小桥老师"和"短视频配音"都已在线，没有"先停什么、停用时怎么安置用户、已收集的数据怎么办"的规则，分类表也只能硬套。

**15. 登记状态对不上分类。**
`use-case-triage` 的 "Registry status mapping" 没有 `SPECIAL REVIEW` 和 `PROCEED` 对应什么，也没有写法务确认之前的 `STOP` 记什么，只能从后面的 "Non-Lawyer Decision Gate" 倒推。`customize` 又用了映射里没有的 `review_needed`。同一节要求 "output an attorney brief"，但没有写内容和格式。

**16. `SPECIAL REVIEW` 太宽，分不出轻重。**
"Triggered only by sector, content or data type, with no P0 item missing" 就进 `SPECIAL REVIEW`，行业包括 education 和 minors。照字面，教育公司的五个系统除了 STOP 的那个，全部是 `SPECIAL REVIEW`，连只给老师用的"教案助手"也是，这又与 `PROCEED` 的 "Low-risk internal use" 冲突。我把它记成 `PROCEED`，另加 `priority` 才排得出先后。

**17. 台账结构不够用。**
- 各备案字段没有列可用取值；没有备案编号、日期、模型变更日期。
- `service_scope` 是单选，`minors` 和 `public_china` 并列，面向公众的中学生 App 只能选一个。
- `classify` 要写 `classification`、`classification_basis`、`gates`、`evidence_gaps`，结构文件和示例里都没有。
- `assessments` 在结构文件里有，在 `ai-inventory` 的 "Record Format" 里没有。
- 技能只认配置目录里的固定文件，没有写用户自带台账、要求另存时怎么办。

**18. 差距分析模板答不了"排先后"。**
"| 差距 | 现状 | 要求 | 动作 | Owner |" 没有时限和急缓，也没有要求读台账、逐个系统对照。时限、急缓和系统对照表都是我加的。技能全文不到一屏，基本没有步骤。

**19. 核对状态有几套说法。**
`legal-source-rules.md` 说"状态只用以下三种"，而规则表、`security-assessment` 等用 `[to verify]`。同一文件说模型知识一律"待核对"，`security-assessment` 却要求 "do not mark the 100,000 / 1,000,000 / 10,000 thresholds themselves as unverified"，而出境门槛那几处没有核对记录。
规则表第 4 行写了 2026-12-10 的核对记录，但来源标签里没有"插件规则表"这一类，本次能不能引用为"已核对"也没有写。我只能在正文里解释。

**20. README 与实际不符。**
README 说 `customize` 是 "kept only as a compatibility placeholder"，会转到初始化；实际 `customize` 有完整的更新流程。README 说 `aia-generation` 是 "Legacy alias for `security-assessment`"；实际是一个五步工作流。README 列的 `references/test-cases-cn.md` 不存在。

**21. 固定格式让非律师读者的输出变差。**
页眉、六行备注、结论前提、画像说明都要放在正文前，小周先看到的是十几行说明，不是"能不能上"。分类模板是英文，"Trigger Matrix" 和 "Multi-Track" 两张表内容大半重复，还要求把给机器读的登记记录"附在输出末尾"。我合并成一张中文表，登记记录另存文件。
建议：非律师版只留页眉和一句话提醒，备注移到文末。

**22. 与本插件无关的内容。**
`security-assessment` 第 5 节："treat credit card repayment as consumer spending behavior"，与 AI 安全评估无关，像是别处混进来的。`legal-source-rules.md` 的"持股比例与冻结对象"和第七节（指向插件里不存在的 `litigation-legal/references/claim-basis/`）在这里完全用不上，每次仍要读。

## 二、我怀疑的

1. **备案系统可能已经换了。** 规则表写死 "Internet Information Service Algorithm Filing System"。用户说网信办 11 月 9 日上线新系统、旧系统停用。我无法核实。属实的话，这里要改，并写过渡安排。
2. **漏了科技伦理审查。** 规则表没有《科技伦理审查办法（试行）》，也没有 2026 年十部门的人工智能伦理审查文件。后者的名称和条文我没有把握。
3. **"Level 3 assessment as default expectation for public-facing AI systems" 可能过严。** 没有写依据，定级应当看受侵害的客体和程度，不是看是否对外。
4. **境外开源模型在境内部署怎么算，没有写。** P0 只有 "Overseas or unfiled model API"。乙公司是境外开源权重、上海服务器，"Overseas" 算不算命中不清楚，我只按"没有备案证据"处理。
5. **"待核对"不分轻重。** 不联网时，个人信息保护法和真正拿不准的地方口径标的是同一个词，读者看不出该先核对哪一个。同一条规则又禁止写"必须"，像标识这种很明确的要求也只能写得含糊；这一条我没有完全照做，对产品经理直接写了"不行"。建议允许加一句"把握高低"或"优先核对"。
6. **数据出境豁免可能写漏了。** 三处重复了同一组人数门槛，但没有写履行合同、人力资源管理、紧急情况等不看人数的豁免。这次没有用到。
