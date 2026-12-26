# 用插件办 AG-03、AG-05 时碰到的规则问题

说明：

- "我确定"指只看插件文件就能证实的问题，包括写错、互相矛盾和缺内容。
- "我怀疑"指要查外部法规才能定的问题。本次没有联网，这部分凭记忆。
- 缺内容的条目里提到的法规，条号也凭记忆，修改前要核对。
- 每一部分按对这两件事的影响从大到小排。

## 一、我确定

### （一）缺的内容，直接影响这两件事

**1. AG-05 的核心问题，插件里几乎没有规则。**
- 原句只有两句。`use-case-triage/SKILL.md`："The feature uses another person's face, voice, name, image, or identity characteristics without clear authorization."；`references/china-ai-governance-rules.md`："Authorization for another person's portrait, voice, name, identity, or biometric-like characteristics."
- 没有写：什么算 "clear authorization"；劳动合同"工作成果归公司"算不算授权；不写名字但认得出算不算；赔偿怎么估。
- 法规表 9 行里没有《民法典》《广告法》，也没有直播营销方面的规定。这件事的依据全部是我凭记忆写的。

**2. 没有处理投诉、侵权函的技能。**
- `complaint handling` 在多个文件里只是一个检查项。`matter-workspace` 的事项类型也只有 "content safety incident"。
- `use-case-triage` 的说明只把 "privacy, IP and product issues" 转给别的插件，肖像和声音权益没有去处。
- 我只能借用分诊技能，而它的输出格式里没有时限、回函和赔偿的位置，前六节都是自己加的。

**3. 没有写内部使用要不要备案。**
- `CLAUDE.md` 只说 "Separate public-facing services from internal enterprise use."，没有说分开之后内部使用的结论是什么。
- 规则文件的备案部分只写触发条件，没有写不适用的情形（《生成式人工智能服务管理暂行办法》第二条第三款）。
- "要不要备案"是业务最常问的问题，AG-03 第 3 问就是，只能靠我自己补。

**4. 禁止说"不用备案"，让人没法回答这个问题。**
- `security-assessment/SKILL.md`："Do not output "compliant", "approved", "can launch", or "no filing needed" as a final conclusion."
- 建议改成：可以给初步结论，但要写明前提，以及什么情况下要重新判断。

**5. 没有写"境外远程访问也可能算出境"。**
- 全插件搜不到 remote 或"远程"。最接近的是 `cold-start-interview` 里的 "overseas support" 和 `vendor-ai-review` 里的 "Data storage, support, access, backup, and cross-border transfer."，都没有说后果。
- AG-03 第 6 条"数据在境内、新加坡团队可远程访问"正是最常见的写法，照插件审很容易漏掉。

**6. 供应商审查清单漏了几项重要内容。** `vendor-ai-review/SKILL.md` 的 "Required Review Points" 里没有：
- 转委托、分包（全插件搜不到）。AG-03 的智语大模型就是一个没有写明的第三方；
- 随时更换模型。只在 "ask for terms governing data use, training, retention, deletion, liability, and model changes" 里顺带提到，而且只适用于材料不全的时候；
- "一切责任由甲方承担"这类数据来源保证、准确率标准、管辖；
- 供应商拿别人的备案号当自己的资质，怎样处理。

**7. 没有用 AI 给员工打分、算工资的规则。**
- 高影响领域反复写的是 "medical, financial, legal, credit, recruitment, education, minors"，用人方面只有招聘，没有绩效、扣钱和处分。
- 法规表没有《劳动合同法》，也没有提《个人信息保护法》第二十四条。

**8. 标识义务没有分清是谁的。**
- 规则文件写 "Visible marking in a prominent place where synthetic content may mislead the public."，没有说是制作工具、平台还是发布账号的义务。
- `CLAUDE.md` 要求 "Separate model provider obligations from downstream enterprise user obligations."，但是全插件没有一处写出两者各是什么。
- AG-05 问"平台没拦算不算没事"，答案正取决于这一点。

**9. 分诊表没有考虑已经在用的系统。**
- `use-case-triage/SKILL.md` 的 STOP 条件是 "no remediation that will be completed before launch"，三行都以"上线前"为界。
- 小方已经播了 22 场，表里没有对应的行，也没有"立即停用、存证、通知"的动作。

**10. 没有对外文件的规则。**
- `CLAUDE.md` 说 "每个实质性输出以页眉开头"，又说 "All outputs are internal legal/compliance analysis drafts."。照做的话，发给方某的回函顶上会写着"内部法律分析初稿 — 保密文件"。
- `vendor-ai-review` 要求 "Propose redlines using the smallest practical edit."，格式里又把底线和修改条款放在同一份文件，没有提醒底线不能发给对方。
- 我把对外文件单独存放，不加页眉。规则应当写明：内部意见和外发文件分开；外发文件不写底线，不主动写对己方不利的事实，但也不能写假话。

### （二）互相矛盾

**11. 一票否决项有三份，内容不一样。**
- `CLAUDE.md` 的 P0 有 "Deep synthesis output lacks visible marking or implicit watermark/metadata controls."，没有冒用他人声音、形象。
- `use-case-triage` 的 P0 有冒用他人声音、形象，没有标识。
- 规则文件的 `STOP` 一行两样都没有。
- 小方两样都占。只看其中一份，必定漏一项。应当只留一份。

**12. 出境人数门槛要不要标"待核对"，说法相反。**
- `security-assessment`："do not mark the 100,000 / 1,000,000 / 10,000 thresholds themselves as unverified."
- `CLAUDE.md`："Use `[待核对]` for any citation, threshold, filing status, …"（本次没有从官方或用户材料核实的都要标）。`legal-source-rules.md` 也把"其他一切情形"记为待核对。
- 我按后者处理。

**13. 核对标记有两种写法。** `legal-source-rules.md` 说"输出中依据的状态只用以下三种"，但是规则文件、`currency-watch.md`、`security-assessment`、`policy-starter`、`aia-generation` 仍然用 `[to verify]` 或 "to verify"。

**14. 没有画像时，两处办法不同。**
- `vendor-ai-review` 说 "If the playbook is missing or incomplete, offer:"，列出两个选择，等于要停下来问用户。
- `CLAUDE.md` 说"**不停止**，以通用假设继续"。
- `use-case-triage` 说 "Create if missing:"（建登记文件），`CLAUDE.md` 说"不创建状态"。

**15. `STOP` 在律师确认之前没有对应的登记状态。**
- `use-case-triage` 写 "`rejected` for `STOP` after legal/compliance confirmation."，而 `watch` 是 "for insufficient facts or unverified rule status"。
- 事实清楚、只等确认的情形填什么，没有说。我填了 `watch` 并加了注，其实不贴切。

**16. README 和技能对不上。**
- README 说 `aia-generation` 是 "Legacy alias for `security-assessment`"，技能本身是 "Stateful China AI impact assessment workflow."。
- README 说 `customize` "is kept only as a compatibility placeholder"，会转到初始化访谈；技能本身却要 "Write profile updates."。
- README 列出 `references/test-cases-cn.md`，插件里没有这个文件。

**17. 初始化技能里标题对不上。** `cold-start-interview` 要求更新 "`## 可用集成`"，同一文件的画像结构里写的是 "## Available Integrations"。

### （三）让输出变差

**18. 不能用肯定的说法，结论会变得含糊。**
- `legal-source-rules.md`："不写成确定无疑的表述（如"能主张""必须""无效"），改为"依上述待核对依据，可以主张……""可能……""。
- 断网时全部依据都是待核对，照字面做，"明星那个能不能上"只能答"可能不宜"。业务 6 天后就要上线。
- 我的处理是：该做什么写得明确，法律判断留余地，前提集中写一次。建议把这种写法定为规则。

**19. 急事没有出路。** 同一文件要求"发函、申请仲裁或起诉、提交、签署、对外出具等后果性动作前，所依赖的依据须改为"已核对"或"律师已确认""。AG-05 的回函当天就要发。规则应当允许：函里不引法条，只列出发出前必须核对的少数几条，由用户当场确认。

**20. 供应商审查模板重复、空转。**
- "Playbook Comparison" 和 "中国法卡点" 两张表逐条写同样的条款。没有供应商标准时，"Our standard" 一栏无内容可填；没有制度时，"Policy Consistency Diff" 是空表。
- 我合并成一张表。模板应当写明：没有标准和制度时，删掉对应的栏目和表。

**21. 模板一半是英文。** 例如 "no signing or public-service deployment without authorized review"、"Required/target"，规则文件里还有 "整改 status"。照抄给中国法务看不合适，我都改成了中文。

**22. 审阅人备注的写法不统一。**
- `legal-source-rules.md` 说来源行、时效性行"统一写为"固定格式，各技能模板却各写各的，例如 "vendor documents / playbook / inventory / registry"。
- `security-assessment` 和 `reg-gap-analysis` 的模板没有页眉和审阅人备注，和 `CLAUDE.md` "每个实质性输出以页眉开头" 不一致。

**23. 否决项没有说是对谁的要求。**
- `CLAUDE.md`："Commercial paid AI service, SaaS subscription, or API billing lacks required value-added telecom license review."
- 丁山是买 SaaS 的一方，照字面也命中。许可证是供应商的事。实名认证一项也有同样的问题，公司只是在平台上开播。每一项应当写明管的是提供方还是使用方。

### （四）没有用

**24. 信用卡那一句放错了地方。** `security-assessment`："treat credit card repayment as consumer spending behavior. Do not exclude it from spending/caliber calculations…"。这和 AI 安全评估没有关系，像是别的项目留下的。应当删除。

**25. 来源规则里有两节和本插件无关。** `legal-source-rules.md` 第六节的"持股比例与冻结对象"和第七节"与 claim-basis-cn 的对齐"，讲的是冻结股权和诉讼插件。文中指向的 `litigation-legal/references/claim-basis/` 和检查脚本，在装好的本插件里都不存在。每次要读，用不上。

## 二、我怀疑（要查原文才能定）

**26. 安全标准的编号和名称对不上，很有把握。**
- 规则文件："use TC260-PG-20241A, `生成式人工智能服务安全基本要求`"。
- 我记得《生成式人工智能服务安全基本要求》的编号是 TC260-003，后来又有国家标准 GB/T 45654-2025，2025 年 11 月起施行。TC260-PG 开头的是"实践指南"系列。
- 这个编号在 `CLAUDE.md`、规则文件、`currency-watch.md` 和三个技能里都有，错了就是到处错。
- `security-assessment` 还把 "Overall safety test set size" 和 "Safety assessment test set, with 2,000" 列成两项，看起来是同一项。

**27. "24 小时报告"没有出处，可能不对。**
- 规则文件："Report to the local CAC within 24 hours where required."。法规表里找不到来源，而同一文件说所有义务"均应可溯源至本表"。没有出处这一点是确定的。
- 我记得《生成式人工智能服务管理暂行办法》和《互联网信息服务深度合成管理规定》对违法内容都只写及时报告。2025 年 11 月起施行的《国家网络安全事件报告管理办法》，对较大以上事件的要求是按小时计算，比 24 小时短。
- 因此 AG-03 的修改稿写了四小时，没有照用 24 小时。

**28. 出境门槛的转述不完整。**
- 规则文件的 10 万至 100 万档和 100 万以上档，写的是 "individuals' PI"，没有写"不含敏感个人信息"。
- 也没有写其他豁免情形，例如履行合同所必需、跨境人事管理、自贸区负面清单。
- 《促进和规范数据跨境流动规定》多处使用，却不在法规表里。表里只有《数据出境安全评估办法》，也没有提示其中的门槛已经被 2024 年的规定调整。

**29. 法规表可能漏了几部已经施行的规定。** 我记得至少有：
- 《网络数据安全管理条例》，2025 年 1 月 1 日施行；
- 《个人信息出境标准合同办法》，2023 年 6 月 1 日施行；《个人信息出境认证办法》，2026 年 1 月 1 日施行；
- 《直播电商监督管理办法》，2026 年 2 月 1 日施行，和 AG-05 直接有关；
- 和标识办法配套的强制性国家标准 GB 45438-2025。

2026 年关于数字人、拟人化互动的专门规定也可能已经出台，我没有把握，应当一并查。

**30. 法规表只有第 4 行写了核对日期。** 第 8 行是同一部法律，其余七行都没有写是谁、什么时候核对的。如果没有核对过，应当标"待核对"，否则使用者会以为整张表都可以直接引用。
