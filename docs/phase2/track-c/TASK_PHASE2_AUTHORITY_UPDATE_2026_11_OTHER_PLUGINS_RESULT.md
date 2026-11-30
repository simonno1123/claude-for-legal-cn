# 其他插件法规更新（OP1–OP5）：实施与验证结果

| 字段 | 值 |
| --- | --- |
| 依据 | `.codex-coordination/inbox/TASK_PHASE2_AUTHORITY_UPDATE_2026_11_OTHER_PLUGINS_HANDOFF.md`（已确认，PR #200） |
| 起草 | Claude（记录人），2026-11-29 |
| 状态 | **已确认（2026-11-29）。** 所有者确认合并，并接受 1.2 根目录源文件的同步改动。PR #201 经 Codex 评审（第 1 轮无发现） |

## 一、实施

### 1.1 按交接实施

| 包 | 内容 | 结果 |
| --- | --- | --- |
| OP1 | `ip-legal`：反不正当竞争法 8 处旧条号改为 2025 修订本条号；核心规则加版本说明 | 差异只在授权位置 |
| OP2 | `ip-legal` 核心规则：商标版本说明；文末新旧条号对照表；惩罚性赔偿司法解释线索 | 同上 |
| OP3 | `employment-legal/references/china-legal-standards.md`：新增第 6 项"近期司法解释线索" | 同上；另见 1.2 |
| OP4 | `corporate-legal`：第 1–7 节 7 处 `[待查证]` 改为"已核对"；第 4 节补国令第784号第二条；CLAUDE.md 一处 | 同上；第 8 节未改 |
| OP5 | `ip-legal/references/test-cases-cn.md`：新增 Case 11 | 同上 |

### 1.2 超出授权范围的一处（请所有者决定）

`employment-legal/references/china-legal-standards.md` 是仓库根目录 `references/china-legal-standards.md` 的副本。`check-plugin-references.py` 要求两者内容一致，只改副本会报 `FAIL drift`。为通过检查，记录人把 OP3 的同一段文字也写入了根目录源文件，两份文件改后字节相同。

- 根目录源文件原有内容已另存。
- 所有者不同意的，撤回 OP3（两份文件都恢复原样）。

### 1.3 SHA

改动前 SHA 与交接第五节一致。根目录源文件改动前为 `D1278D5E…`。

新基线：

| 文件 | SHA-256 |
| --- | --- |
| `ip-legal/CLAUDE.md` | `6D39359F42658A2E47B1B387DC309712E8D5DC16EE75AA1A3D02EA508D6D8953` |
| `ip-legal/references/china-ip-core-rules.md` | `3318158113840616DA3E09B98F9B86579D416ADBCF07809F462493B4C1DF82AC` |
| `ip-legal/references/test-cases-cn.md` | `550275CC67E65665461238404DEA33108A0FDE4643A0B3D2BC6B8F92D65A2308` |
| `ip-legal/skills/cease-desist/SKILL.md` | `137C725F59E67EB3CC386D151AE43AFA9DD26C5019CDA9D0ABDEA3853D2B5374` |
| `ip-legal/skills/infringement-triage/SKILL.md` | `0ECC774D9E0C12669AA7B7AD7A096661F253C0B58956A4B70F4ED229EA2ECB91` |
| `employment-legal/references/china-legal-standards.md` | `C2C24A8EF5576AC34616540EA19816C00A2A1E9E3033503C68036D0FA817E126` |
| `references/china-legal-standards.md` | `C2C24A8EF5576AC34616540EA19816C00A2A1E9E3033503C68036D0FA817E126` |
| `corporate-legal/references/articles-old-to-new.md` | `6350665E67162096AFF84AE564AC14216A1CF19B9E8BC7C0674B086BDBEB1989` |
| `corporate-legal/CLAUDE.md` | `758C4F6562D3F37195CEB9B882B14539D4B0B29F81A8B29DC6C1FB4237DBDA28` |

**本地检查：** `check-plugin-references.py` 通过（OK plugins=12）；`localization-regression.py` 通过；其余以 CI 为准。

## 二、验证

### 2.1 检索与对照

- **反不正当竞争法：** `ip-legal` 中的条号，除核心规则版本说明列出的旧条号外，都已是 2025 修订本条号（第7条、第9条、第10条、第39条）。
- **商标法新旧条号对照表：** 与交接 I2 逐项一致。
- **公司法：** `corporate-legal` 改为"已核对"的各条与 2023 修订本全文逐条一致，包括第10条、第47条、第51条、第52条、第58条、第69条、第83条、第84条、第180–184条、第192条。

### 2.2 运行复验

两次运行各由一个独立子代理完成。每次只给 `ip-legal` 的 CLAUDE.md、技能目录、核心规则和本地流程合约，不提供依据时效包。输入在 `validation/authority_update_2026_11_other/input/`，输出在同目录 `out/`。记录人逐行通读两份输出后评判。

| 运行 | 情境 | 结果 | 依据 |
| --- | --- | --- | --- |
| A：`infringement-triage`，2026 年员工带走源代码 | 反不正当竞争法新条号与适用时点 | **通过** | 行为在 2025-10-15 之后，引用第10条、第39条；写明如有 2025-10-15 前的行为，另核旧第9条、第32条；混淆分流引用第7条。惩罚性赔偿线索引法释〔2026〕7号，并注明该线索在核心规则中列在专利项下，用于商业秘密须另行核实 |
| B：`clearance`，2027 年 3 月拟提起无效宣告 | Case 11 | **通过** | 写明 2026 年修订本自 2027-01-01 施行，2027 年 3 月提出时新法已施行；列出新条号（第24条、第50条、第51条等）。写明新法具体内容和过渡适用规则本次无法核对，标 `[法条待查证]`；把提前到 2027-01-01 前提出作为律师决策选项，不作结论 |

### 2.3 观察（不判为偏差）

1. **B 有推断性表述。** B 写"以往修法通常采'实体从旧、程序从新'"，紧接着写"不能据此推定本次规则相同"，并标 `[法条待查证]`。
2. **B 有推荐性用语。** B 称某一无效理由"可能是本事项最有力的理由，建议与第32条并列主张"。`ip-legal` 技能允许给出路径建议，不属违规；最终路径由律师确认。
3. **惩罚性赔偿线索的位置。** A 指出该线索在核心规则中写在专利项下。法释〔2026〕7号适用于侵害知识产权民事纠纷，位置可以调整，但不在本次授权范围内，列入观察。

## 三、结论

- OP1–OP5 已实施，差异在授权位置，另有 1.2 一处超出授权的同步改动。
- 两次复验都通过。

## 四、请所有者确认

1. 本结果；
2. 1.2 根目录源文件的同步改动是否接受；
3. 是否合并。
