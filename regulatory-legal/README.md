# Regulatory Legal（中国监管合规定制版）

给企业法务、合规、内控用：看新规跟公司有没有关系，制度要不要改，征求意见稿怎样提意见，整改台账怎样管，收到责令改正、处罚告知怎样应对。

## 从哪里开始

| 你手里有什么 | 用哪个 |
|---|---|
| 监管局来检查了；责令改正通知书；处罚告知书、决定书 | `/regulatory-legal:enforcement-response` |
| 一堆公众号、网站上的动态，不知道哪些要管 | `/regulatory-legal:reg-feed-watcher` |
| 一份新规，一份公司制度 | `/regulatory-legal:policy-diff` |
| 要把制度改出来 | `/regulatory-legal:policy-redraft` |
| 征求意见稿；已经发布、要求不合理的文件 | `/regulatory-legal:comments` |
| 整改台账，要关、要排人 | `/regulatory-legal:gaps` |
| 想给一个专项单独建档 | `/regulatory-legal:matter-workspace` |
| 第一次用，想把公司情况记下来 | `/regulatory-legal:cold-start-interview`（以后用 `customize` 改） |

不建画像也能用。`gap-surfacer` 是几个技能共用的台账字段说明，不用单独运行。

## 带了什么依据

- `references/china-regulatory-authority-template.md`：条文样板。立法法、行政处罚法、行政强制法、行政许可法、行政复议法和实施条例、行政诉讼法、优化营商环境条例、公平竞争审查条例和实施办法、行政法规和规章两部制定程序条例、政府信息公开条例、行政执法监督条例、民营经济促进法，市场监管总局的处罚程序、听证、裁量、违法所得、公示、信用修复、失信名单、投诉举报、食品监督检查规定，网信部门执法程序规定，国务院关于涉企检查、规范性文件、行政处罚的几份文件，2027 年放假通知；民事诉讼法、食品安全法、劳动合同法只收用得到的几条。官方原文，2026-12-25 核对，**有效截止 2027-01-24**，过期要重新核对。
- `references/china-regulatory-playbook.md`：怎样判断。
- `references/legal-source-rules.md`：依据来源规则（全仓库统一副本，不单独修改）。
- `references/test-cases-cn.md`：回归用例。

**没有收的：** 各行业实体法和罚款幅度（贴原文，或者用相应插件的样板）；各省裁量基准、听证数额、免罚清单；税务、海关、证券、金融、生态环境等机关自己的处罚程序。

## 用的时候注意

- 所有输出都是初稿，要律师或者企业法务看过。交给机关的文书由你们自己盖章、提交。
- 它不会替你写假的整改结果，也不会把没有权限的人同意的事记成"已接受风险"。
- 它不会覆盖你的正式制度，只另存一份送审稿。
- `reg-change-monitor` agent 只能读到网页转述，它给的条文和日期都要打开官网核对。
