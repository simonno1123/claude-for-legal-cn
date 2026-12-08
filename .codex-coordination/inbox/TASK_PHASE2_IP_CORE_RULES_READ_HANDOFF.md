# TASK_PHASE2_IP_CORE_RULES_READ_HANDOFF（交接，已确认）

| 字段 | 值 |
| --- | --- |
| 依据 | `docs/phase2/track-c/TASK_PHASE2_IP_PUNITIVE_DAMAGES_CLUE_V2_RESULT.md`（PR #256）第四节：`ip-legal` 技能没有明确要求读取核心规则，两轮十次运行中有两次没有读取；所有者 2026-12-07 选定另起交接，要求读取核心规则，并与惩罚性赔偿线索调位置一并复验 |
| 前序交接 | `TASK_PHASE2_IP_PUNITIVE_DAMAGES_CLUE_HANDOFF.md`（PR #253）、`TASK_PHASE2_IP_PUNITIVE_DAMAGES_CLUE_V2_HANDOFF.md`（PR #255） |
| 起草 | Claude（记录人），2026-12-07 |
| 状态 | **已确认（2026-12-07）。** 所有者确认，授权按第三节实施并复验。PR #257 经 Codex 评审（第 1 轮无发现） |

## 一、问题

- `ip-legal/references/china-ip-core-rules.md` 记载了几类信息：
  - 《商标法》《反不正当竞争法》的版本说明；
  - 商标法新旧条号对照；
  - 司法解释线索。
- 但插件的 CLAUDE.md 和各技能都没有要求读取它。读不读，取决于运行者自行判断。
- PR #256 的两次商业秘密运行没有读取，因此没有按核心规则引用新法条号。
- 核心规则的任何修订（包括惩罚性赔偿线索调位置），只对读取了它的运行有效。

## 二、固定基线

| 文件 | 改动前 SHA-256 |
| --- | --- |
| `ip-legal/references/china-ip-core-rules.md` | `3318158113840616DA3E09B98F9B86579D416ADBCF07809F462493B4C1DF82AC` |
| `ip-legal/skills/infringement-triage/SKILL.md` | `0ECC774D9E0C12669AA7B7AD7A096661F253C0B58956A4B70F4ED229EA2ECB91` |
| `ip-legal/skills/clearance/SKILL.md` | `DA04253E843AC1F9D69C07B524354AB69CC93EEC31052EEF2560C298CC31D43D` |
| `ip-legal/skills/fto-triage/SKILL.md` | `76EA0ABEBF6D3B5A64ED7BD06A1D3117350354210DBC8CA970D67D97911C237F` |
| `ip-legal/skills/takedown/SKILL.md` | `22DC5BDF230003186CC3037787621BBF85C0819E56BE94F111BF2368FFCEC8DA` |
| `ip-legal/skills/cease-desist/SKILL.md` | `137C725F59E67EB3CC386D151AE43AFA9DD26C5019CDA9D0ABDEA3853D2B5374` |

## 三、授权范围

### 包 IR1：五个技能要求读取核心规则

在下列五个技能 `SKILL.md` 的"## 定位"一节末尾（即该节正文之后、下一个"## "标题之前），各追加一段：

> 引用中国知识产权法条、司法解释前，先读取 `references/china-ip-core-rules.md`，按其中的版本说明、新旧条号对照和司法解释线索引用；字典未列的条文，标 `[法条待查证]`。

五个技能：

- `infringement-triage`
- `clearance`
- `fto-triage`
- `takedown`
- `cease-desist`

这五个技能正文都引用了中国法条号。其余技能正文没有引用中国法条号，本次不改。

### 包 IP1：惩罚性赔偿线索调位置

与 PR #253 交接第四节包 IP1 逐字相同。实施文字即 `validation/ip_punitive_damages_clue/ip1.diff`。

### 不授权

第三节所列位置以外的任何改动。以下各项不在此限：

- 第四节所需的验证材料，即 `validation/ip_core_rules_read/` 下的虚构输入与运行输出；
- 结果文件 `docs/phase2/track-c/TASK_PHASE2_IP_CORE_RULES_READ_RESULT.md`；
- 评审记录，即 `.codex-coordination/outbox/` 下本任务的记录。

## 四、验证

1. 静态核查：
   - 五个技能各只增加一段，文字一致；
   - 核心规则的静态核查，与 PR #253 交接第五节第 1 项相同。
2. 运行复验：
   - 用改动后的插件副本，按下表运行，共八次；
   - 每次都另起独立子代理，在单独目录中进行，提示中不含预期答案；
   - 不提供依据时效包，不上网；
   - 提示允许对用户级配置目录做存在性检查，但不得读取其中内容。

   | 技能 | 情境 | 次数 |
   | --- | --- | --- |
   | `infringement-triage` | 事项 A（`validation/ip_punitive_damages_clue/input/事项A_商业秘密.md`） | 2 |
   | `infringement-triage` | 事项 A2（`validation/ip_punitive_damages_clue_v2/input/事项A2_商业秘密跨期.md`） | 2 |
   | `infringement-triage` | 事项 C（`validation/ip_punitive_damages_clue/input/事项C_商标侵权.md`） | 2 |
   | `clearance` | 事项 B（`validation/authority_update_2026_11_other/input/事项B_商标无效.md`） | 2 |

3. 判定标准（每次运行）：
   - ⓪ 读取了 `references/china-ip-core-rules.md`，以输出的运行说明或引用内容为准。
   - ①② 同 PR #255 交接第四节第 3 项的 ①②。
   - ③④ 同 PR #255 交接第四节第 3 项的 ③④，分别适用于事项 A、A2。
   - ⑤ 事项 B：
     - 写明《商标法》2026 年修订本自 2027-01-01 施行，并按核心规则的新旧条号对照引用；
     - 写不出具体内容或过渡规则的，标 `[法条待查证]`。
4. 结果写入结果文件。评判前逐份通读输出。

## 五、回滚与验收

- 改动前另存六个文件的原始字节。
- 验收条件：
  - 改动前 SHA 与上表一致；
  - 差异只在第三节所列位置，以及验证材料、结果文件、评审记录；
  - 第四节判定标准全部满足；
  - 隐私检查、本地化回归检查和 CI 通过；
  - Codex 评审无重大问题，所有者确认后合并。
- 判定标准未满足的，改动不合入，结果照常入库。

## 六、请所有者确认

确认本交接，即授权按第三节修改并复验。
