# 请求权基础方法：来历、维护与覆盖规则

**2026-12-31 起，本目录就是正本，在本仓库直接维护；独立仓库 `claim-basis-cn` 不再单独更新。** 执行规则始终以本仓库强制规则为准。文件名和下文的"副本"沿用旧称，指本目录的方法文件。

- 来自：`simonno1123/claim-basis-cn`，标签 `v0.5.0`，提交 `be6d9285583674734708594c4eccdd8457cca0dc`。
- 许可：Apache License 2.0（见同目录 `LICENSE`）。
- 并入时文件字节不变，只把上游 `skills/claim-basis/SKILL.md` 改名为 `METHOD.md`，以免被当作本插件的技能加载。下表的 SHA-256 是并入时的记录，用来看以后改了什么，改动后不必更新。
- 要改方法的，直接改本目录，走普通 PR：在文末"改动记录"写明改了什么，用 `tests/regression-cases.md` 中受影响的案例重跑，由所有者决定合并。更早的测试记录留在独立仓库，可以查阅。

| 副本文件 | 上游文件 | SHA-256 |
| --- | --- | --- |
| `METHOD.md` | `skills/claim-basis/SKILL.md` | `C29780814886F068154CDCE6961527AADB577F4C1B897321EA909545CBE0EA43` |
| `references/01-search-order.md` | `skills/claim-basis/references/01-search-order.md` | `3F73685DBB94DD987C121F97B7B7C65BA933B7817DE0D0E6A209E37F6BC76602` |
| `references/02-three-stage-examination.md` | `skills/claim-basis/references/02-three-stage-examination.md` | `A410A9F701DBDD923DD99FB0FF2BE75BDE392183AB9FC174A29E5E7DA70749C8` |
| `references/03-subsumption-and-burden.md` | `skills/claim-basis/references/03-subsumption-and-burden.md` | `25DF85DF60257EFDCF1D80D975299232DBCC1B57186012E7254F92BCFAB83977` |
| `references/04-concurrence-and-relations.md` | `skills/claim-basis/references/04-concurrence-and-relations.md` | `77343FAF6D9206205155B5861E66CD2D955574E586DDC6DCBB688E51D6C451BC` |
| `references/05-enforcement.md` | `skills/claim-basis/references/05-enforcement.md` | `FD9518362386F6FB2B6CDD733F19434523127DE3DA24CE7E99BE0D46ECB48DDC` |
| `references/06-data-interface.md` | `skills/claim-basis/references/06-data-interface.md` | `412AE29038A70D109124C4BF19531036EA9C55F290BEB6E74C63F06AB33971B1` |
| `references/07-output-format.md` | `skills/claim-basis/references/07-output-format.md` | `5A9B20667D26F22CBBCF2D0A4F562DAE05BA45AB499164583D617FD52D1DE8D1` |
| `tests/regression-cases.md` | `tests/regression-cases.md` | `86495C205A7B190284E1628EA4C1A4E84B9F127BB1D5797D9282E1254FFBE470` |
| `LICENSE` | `LICENSE` | `CFC7749B96F63BD31C3C42B5C471BF756814053E847C10F3EB003417BC523D30` |

## 覆盖规则（读取副本前先适用）

1. **依据：** 以案件依据时效包为准。只有时效包中"已核对""律师已确认"的规范可以引用。副本中的"已核验、部分核验、冲突、未找到、未检索、使用者提供、待核验"七种状态，都不作为可引用的依据；其中"部分核验可以引用原文""使用者提供可以使用"两条，在本仓库不适用。副本"没有写状态的编号，即表示已核验""已核验的可以省略状态"也不适用：每处引用都按时效包写明状态，漏写状态的，按待核对处理。**使用副本时不执行其第 8 步及 `06-data-interface.md` 的数据层检索；依据只查依据时效包，未收录或未核对的列入 `claim-chart` 第 6B 步依据补核请求。**
2. **编号：** 副本的 N-xx、K-xx 编号可以并列，以时效包序号为准。
3. **证据评价：** 副本要件表中的"支持、反对、状态"栏，只取待证命题和举证责任方；证明状态按 `claim-chart` 的规则写，不作三性认定，不写"可证明"之类的结论。三段式检验每段的"成立 / 不成立"和小结同样不适用，只写待证事实和可能的抗辩。副本 02"对方是否已主张"的四个取值，写在候选的第三段和 Defense 候选映射中，卷内没有对方任何书面或者当庭意见的，写"未知"，对方已经答辩而没有提出的，写"未主张"；诉请矩阵的"证明状态"仍只用 `claim-chart` 第 4 步的四种。
4. **执行：** 副本第六部分和 `05-enforcement.md` 中的"审查结论""程序路径选项"不适用；执行程序按诉讼类技能的分流规则转 C03（`enforcement-review`）。执行异议之诉、执行分配方案异议之诉等与执行有关的诉讼不属于执行程序，由 `claim-chart` 第 3A 步使用 `05-enforcement.md` 第一至四节的审查要点；第六节"财产线索的归类"不适用。
5. **复核与标签：** 以 `claim-chart` 的复核记录表和候选标签为准。
6. **期间：** 副本 02"期间怎么写"中，把规则写成问题、不写期间是否届满的要求，照用；"可以写出两个日期之间的天数、月数"一句，对诉讼时效和期限提示不适用，按 `claim-chart` 的强制规则只并列写出日期。
7. **诚实信用：** 副本 02"矛盾行为与诚实信用"只作为可能的抗辩列出，写入 Defense 候选映射，并注明"补充主张"；所需规范未在时效包中核对的，列入依据补核请求。
8. **输出前自查：** 副本 07"输出前自查"只用第 3 项（不写答案）、第 4 项（是否已主张）、第 5 项（举证责任方）、第 6 项（事实有出处）和第 8 项中"不漏掉条件或例外"的要求；其余各项针对副本自己的依据清单和数据层，不适用。时效包中列为"已核对""律师已确认"的规范，按包中原文写，不受第 3 项限制。
9. **其他：** 副本中与本仓库规则字典或 `claim-chart` 强制规则不一致的指令，一律不适用。

## 改动记录

- 2026-12-31：由只读副本改为本仓库直接维护，方法内容没有改动（v0.5.0）。
- 2026-12-31：按真实案件使用中发现的缺口修改。01 增加"债务人是公司、且已经注销的"和"合同相对人看履行过程"两条；06、07 各补一句与 01 对齐；新增虚构案例 CB-20。测试见 `validation/claim_chart_deregistered/README.md`。
