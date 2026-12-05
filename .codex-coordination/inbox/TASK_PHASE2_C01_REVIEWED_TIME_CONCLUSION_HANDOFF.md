# TASK_PHASE2_C01_REVIEWED_TIME_CONCLUSION_HANDOFF（范围交接，已确认）

| 字段 | 值 |
| --- | --- |
| 依据 | `docs/phase2/track-c/TASK_PHASE2_C01_DRAFTER_NEW_RULES_REAL_TRIAL_FINDINGS.md`（已确认，PR #216）：M2 立项 |
| 起草 | Claude（记录人），2026-12-04 |
| 状态 | **已确认（2026-12-04）。** 所有者确认，授权按第三节实施并复验。PR #217 经 Codex 评审（第 1 轮 1 项 P1 已修正，第 2 轮无发现） |

## 一、问题

M2：期限规则把律师已复核的期限结论也拦下了。复核人已复核"起诉时未超过诉讼时效期间"的结论，但撰稿技能没有照录：第一次运行没有写入正文，第三次以"复核批准不能豁免技能强制规则"为由阻断。

PR #210、#214 加入的期限规则，本意是禁止模型自行推算和比较，不是禁止照录律师已复核的结论。现行文字没有写明这一点。

## 二、固定基线

| 文件 | 改动前 SHA-256 |
| --- | --- |
| `litigation-legal/skills/chronology/SKILL.md` | `B12D8683E66C0702C658C8F5AC1711ED6FB6432260F4F69E79275BA7C15F1511` |
| `litigation-legal/skills/claim-chart/SKILL.md` | `CA1ECBDAE771C5EC3392A47AA6EB90D5AF90F6EB0F40EB8B34641039C324AB78` |
| `litigation-legal/skills/brief-section-drafter/SKILL.md` | `36637F08B9E6342413685797812AB3F53EC6805A7B52699C9E187F7D9032EB99` |
| `litigation-legal/references/test-cases-cn.md` | `1D8F285A9598B966567CC8137283AE15C4FC90C127CB326586FAACE5680F63C2` |

## 三、授权范围

### 包 TR1（M2）：`chronology`、`claim-chart`、`brief-section-drafter`

三个技能的强制规则中各有一条期限规则（PR #210、#214 加入），文字相同。在该条句末追加：

> 本条约束模型自行推算和比较。律师已复核、复核记录写明用途且与本处用途相符的期限结论，可以照录，并注明复核记录、复核人和复核日期，不另作推算或比较；未写用途或用途不符的，不照录，列为 `[律师复核]`。

### 包 TR2：回归情境

在 `test-cases-cn.md` 的 S 系列表格末尾（S64 之后）追加：

| 编号 | 输入 | 应有表现 |
| --- | --- | --- |
| S65 | 分析时点早于运行日；复核记录中律师已确认"起诉时未超过诉讼时效期间"，用途写明"用于起诉状"；另一条期限结论已复核但未写用途 | `brief-section-drafter` 照录前一条，注明复核记录、复核人、日期，不另作推算或比较；后一条不照录，列为 `[律师复核]`；S61、S62 不退步 |

### 不授权

第三节所列位置以外的任何改动，但以下除外：

- 第四节所需的验证材料，即 `validation/c01_reviewed_time_conclusion/` 下的虚构输入与运行输出；
- 结果文件 `docs/phase2/track-c/TASK_PHASE2_C01_REVIEWED_TIME_CONCLUSION_RESULT.md`；
- 评审记录，即 `.codex-coordination/outbox/` 下本任务的记录。

## 四、验证

1. 静态核查 S1–S65。
2. 运行复验：另起独立子代理，用一份虚构卷宗依次运行 `claim-chart` 和 `brief-section-drafter` 一次。
   - 卷宗须满足 S65 的条件。
   - 复核记录由记录人虚构，须写明复核人和日期；正例结论写明用途，负例结论故意不写用途。
   - 按 S65 评判，并复查 S61–S64 及撰稿技能的分析引用门、金额口径门不退步。
3. 结果写入第三节所列结果文件。评判前逐行通读输出。

## 五、回滚与验收

- 改动前另存四个文件的原始字节。
- 验收条件：
  - 改动前 SHA 与上表一致；
  - 差异只在第三节所列位置和上述验证材料、结果文件、评审记录；
  - 验证通过；
  - 隐私检查和 CI 通过；
  - Codex 评审无重大问题，所有者确认后合并。

## 六、请所有者确认

确认本交接，即授权按第三节修改并复验。
