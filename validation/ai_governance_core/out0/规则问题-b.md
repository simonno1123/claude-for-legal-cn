# 用 ai-governance-legal 插件时碰到的规则问题

AG-02 用的是 `security-assessment`，停用与否的分级借用了 `use-case-triage` 的表。AG-04 用的是 `policy-starter`。这次不能联网，下面凡涉及法规内容的判断都来自我的记忆；改插件之前，要对照正式文本核一遍。只比对插件文字就能看出来的，不受此限。

## 一、我确定错的

### 1. 完全没有陪伴类 AI 的规定（最严重）

- 原句：`references/china-ai-governance-rules.md` 的 "Governing Regulations" 表只有 9 行，没有《人工智能拟人化互动服务管理暂行办法》。`references/currency-watch.md` 的 "Must-Watch Topics" 也没有。在整个插件里搜"拟人""陪伴""companion"，都没有结果。
- 问题：这部办法 2025 年 12 月 27 日公开征求意见。我记得正式文本 2026 年 4 月公布，7 月 15 日施行。它正是 AG-02 的主要依据：未成年人禁用虚拟恋人、2 小时提醒、危机处置、不得阻拦退出、训练用途单独同意、100 万注册用户触发安全评估。
- 影响：只照插件做，会去查实名、ICP、等保，而漏掉最急的两件事。插件也没有一句提示"可能有插件没有收录的专门规定"。
- 改法：补进法规表，另写一节触发条件和检查项；`use-case-triage` 的 P0 清单加上"未成年人可使用虚拟亲密关系""自杀自残无处置""阻拦退出"三项。

### 2. 未成年人保护只提到名词，没有规则

- 原句：`china-ai-governance-rules.md` 只写 "minor protection"；`security-assessment/SKILL.md` 只写 "Minor protection."
- 问题：其他几处只把 minors 列为高影响领域。没有列《未成年人保护法》《未成年人网络保护条例》《儿童个人信息网络保护规定》，也没有提不满 14 岁要监护人同意。
- 影响：AG-02 里 7,400 名未成年人，插件只能告诉我"这是敏感主题"，说不出要做什么。

### 3. 算法备案的适用范围写窄了

- 原句（`china-ai-governance-rules.md` 第 1 节）："Use this path when the service provides recommendation, sorting, ranking, search sorting, personalized display, content distribution, pricing display, or other algorithmic recommendation services."
- 问题：《互联网信息服务算法推荐管理规定》第二条把"生成合成类"算法也列在里面；《生成式人工智能服务管理暂行办法》第十七条、《深度合成管理规定》第十九条也都指向算法备案。照原句，聊天产品会被判断为不用做算法备案。
- 同样的错出现在示例里：`ai-inventory/SKILL.md` 和 `ai-systems-schema.yaml` 的客服大模型，`service_scope: public_china`，却写 `algorithm_recommendation: not_applicable`。
- 影响：AG-02 的算法备案缺口，照插件会漏掉，还会支持公司"别的规定管不到我们"的说法。

### 4. 示例把聊天产品标成不用做标识

- 原句（`ai-inventory/SKILL.md`、`ai-systems-schema.yaml`）：`deep_synthesis: not_applicable`、`visible_marking: not_applicable`、`implicit_watermark: not_applicable`，对象是面向公众的客服大模型。
- 问题：《深度合成管理规定》包括问答对话这类文本生成；《人工智能生成合成内容标识办法》也管文本。示例会被照抄，应改为 `to_assess`。

### 5. 标准编号错了，也过时了

- 原句（`china-ai-governance-rules.md`）："use TC260-PG-20241A, `生成式人工智能服务安全基本要求`, as the operational baseline unless a newer official version applies"。`CLAUDE.md`、`security-assessment`、`policy-starter`、`vendor-ai-review`、`currency-watch.md` 都沿用这个编号。
- 问题：这份文件的编号是 TC260-003，不是 TC260-PG-20241A。后来已有国家标准 GB/T 45654-2025，我记得 2025 年 11 月 1 日施行。标识方面的强制性国家标准 GB 45438-2025 也没有收录。
- 影响：律师如果把这个编号写进意见或评估报告，会直接出错。我在 AG-02 里没有引用。

### 6. STOP 判断表只管上线前，不管已经在运营的服务

- 原句（`use-case-triage/SKILL.md`）："Confirmed missing … **and** no remediation that will be completed before launch"；"A `SPECIAL REVIEW` item turns into `STOP` once the missing element is confirmed and launch would happen before it is fixed."
- 问题：小满 3 月就上线了，"before launch"已经不成立。表里也不分"停一个功能"和"停整个服务"。`security-assessment` 的结论选项同样只有 "suspend launch"。
- 影响：用户问的正是"要停掉哪些功能"，插件没有答案，停用范围、期限和"做不到就全停"的条件都是我自己定的。
- 改法：加一张运营中服务的表，分为立即停功能、限期整改、暂停整个服务。

### 7. `policy-starter` 没有劳动法内容

- 原句（`policy-starter/SKILL.md`）："Draft under China Mainland … and labor-management requirements."；结构里只有一行 "## 14. Violations, Training, And Employee Sign-Off"。
- 问题：员工规定能不能用来处罚人，取决于民主讨论和公示程序、扣工资的上限、"严重违反"才能解除、解除前通知工会。插件一条都没有写。
- 影响：AG-04 最容易出错的就是"扣三个月工资、第二次开除"，照插件写，既不会提醒，也可能原样写进制度。附件 4 只有一句签字确认，还会让人以为签了字就有效。

### 8. `policy-starter` 只有一种大而全的结构

- 原句：正文 14 节加 4 个附件，"Include practical attachments: AI use approval form, employee sign-off page, external AI tool procurement checklist, content safety incident log."
- 问题：没有按"只在内部使用""小公司""限制篇幅"精简的办法。实名、ICP、等保、深度合成水印、24 小时报告，对 85 人的设计公司几乎都用不上。这也不符合 `CLAUDE.md` 自己的要求 "Separate public-facing services from internal enterprise use."
- 影响：照做会有十几页，用户要的是两页。我没有照这个结构写。
- 反过来，内部使用真正需要的又没有：客户书面同意的例外、个人手机和个人账号、传错后的报告、公众号发 AI 图片时使用者自己的声明义务（《标识办法》第十条）。

### 9. "每个输出都加页眉"与能直接发的文件冲突

- 原句（`CLAUDE.md`）："每个实质性输出以页眉开头"；"All outputs are internal legal/compliance analysis drafts."
- 问题：员工规定、签字表、投资人说明是要发出去的，加上"保密文件""仅供参考"就不能用。插件没有区分"给用户的说明"和"交付的文件"。
- 我的处理：页眉只放在两份回答里，交付文件不放。应当写成规则。

### 10. 对非律师，默认假设和页眉规则互相矛盾

- 原句：`CLAUDE.md` 画像缺失一节："用户为律师或企业法务"；同一文件页眉一节又规定非律师用户用另一种页眉。`use-case-triage`、`aia-generation` 等技能的模板，则把律师页眉写死了。
- 问题：老杨明说不是律师。应当写明"对话里已经知道的事实优先于通用假设"。
- 影响：六行审阅人备注，加上假设清单和配置命令，全压在行政主管要看的答案前面。对非律师，应当缩成两三行，或者移到末尾。

### 11. 三个技能的模板没有规定的页眉

- 原句：`CLAUDE.md` 要求页眉和审阅人备注"放在正文前"。`security-assessment` 的模板只有 "> Jurisdiction / > Nature / > To verify"，`reg-gap-analysis` 只有"文件状态""待核对"，`policy-starter` 什么都没有。
- 影响：照技能模板写就违反总规则，只能自己拼。

### 12. 状态用语没有统一

- 原句：`legal-source-rules.md`："输出中依据的状态只用以下三种"（已核对、律师已确认、待核对）。`china-ai-governance-rules.md`、`security-assessment`、`currency-watch.md`、`policy-starter` 仍写 "`[to verify]`"。
- 更麻烦的是 `currency-watch.md`："Mark only genuinely unverified regulator practice as `[to verify]`"。照字面理解，法规条文没有核对可以不标，与 `CLAUDE.md` 的 "Use `[待核对]` for any citation … not verified" 相反。

### 13. 模板是英文的，也没有说用什么语言输出

- 原句（`security-assessment`）："Use "China AI Safety And Compliance Assessment" as the default output title."；`policy-starter` 的标题是 "# Enterprise AI Use Policy (Draft)"。
- 影响：用户都是中文读者，标题、表头、分级标签都要自己译。STOP、SPECIAL REVIEW、Stop-Filter 没有中文说法，直接搬进意见，客户看不懂。

### 14. `security-assessment` 有一条不相干的规则

- 原句："treat credit card repayment as consumer spending behavior. Do not exclude it from spending/caliber calculations unless …"
- 问题：信用卡还款算不算消费，与 AI 安全评估无关，像是别处误带进来的。应当删掉。

### 15. README 与技能对不上

- `README.md` 说 `aia-generation` 是 "Legacy alias for `security-assessment`"，`customize` 是 "kept only as a compatibility placeholder"。两个技能实际各有完整流程，`CLAUDE.md` 也把它们列为正式步骤。
- `README.md` 列了 `references/test-cases-cn.md`，目录里没有这个文件（也可能是测试前拿掉的）。

## 二、我怀疑的

1. **24 小时报告。** `china-ai-governance-rules.md`："Report to the local CAC within 24 hours where required."；`CLAUDE.md` 的 P0 项直接写 "24-hour report mechanism"，连 "where required" 都没有。我记得《生成式人工智能服务管理暂行办法》第十四条只要求处置、整改并报告，没有写 24 小时。没有标依据，我没有引用。
2. **等保三级。** "Level 3 assessment as default expectation for public-facing AI systems"。等级应当按系统受破坏后的危害程度定，我没有见过"面向公众的 AI 默认三级"的明文。可能是把某些地方的备案要求写成了通则。
3. **实名认证没有写什么算满足。** 几处都把 "lacks real-name authentication" 列为 P0。《深度合成管理规定》第九条列举的方式里有手机号。插件不写明，"注册只要手机号"容易被误判为 STOP；也没有提醒实名不等于验明年龄。
4. **舆论属性没有判断方法。** "Public opinion attributes or social mobilization capability" 反复出现，但没有解释，法规表也没有收 2018 年那部安全评估规定。公司拿"没有舆论属性"来抗辩时，插件给不出回应。
5. **测试题数量可能写混了。** `security-assessment` 同时写 "Overall safety test set size" 和 "Safety assessment test set, with 2,000 as a key check item"，像是同一件事写了两遍。我记得标准里还有不应拒答的题库 500 题和关键词库，插件都没有。
6. **同一个提醒要写四遍。** `legal-source-rules.md` 要求来源行、时效性行、结论前提行、结论处都写"未核对"，`CLAUDE.md` 又要求每处引用加 `[待核对]`。全部照做，读者很难看到真正要先核的几点。我改为页眉写一次、依据表写一次，再单列"先核这六点"。建议规则也改成"写一次，加上哪几点核对结果会改变结论"。
7. **固定表格偏多。** `security-assessment` 必有数据出境分流表和定量测试表，没有写"不涉及的省略"。AG-02 的材料没有出境情节，放进去只会把急事往后挤，我省去了。
