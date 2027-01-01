# 知识产权（中国大陆）

给企业法务、律师、品牌、电商、研发和行政人员用：名字能不能用，技术能不能申请专利，会不会撞上别人的权利，软件和开源组件，员工带走资料，平台投诉，发函，合同条款，续展和年费。

输出是内部初稿。发函、投诉、申请、放弃权利、公开源代码以前，要由法务、中国执业律师或者有资格的代理机构看过。

## 从哪里开始

| 手里有什么 | 用哪个 |
|---|---|
| 一个想用的名字、标志，准备印包装、上线 | `/ip-legal:clearance` |
| 一项新技术、新外观，想申请专利 | `/ip-legal:invention-intake` |
| 产品要上市，怕撞上别人的专利 | `/ip-legal:fto-triage` |
| 软件要登记软著、外包写的代码归谁 | `/ip-legal:software-copyright` |
| 组件清单、许可证，准备交付或者上架 | `/ip-legal:oss-review` |
| 员工离职带走图纸、源代码、客户名单；新招的人把老东家的东西带来了；想查保密做得够不够 | `/ip-legal:trade-secret` |
| 链接被投诉下架，或者要投诉别人 | `/ip-legal:takedown` |
| 收到律师函、要发警告函 | `/ip-legal:cease-desist` |
| 有人抄我们，不知道走哪条路 | `/ip-legal:infringement-triage` |
| 合同里的知识产权条款 | `/ip-legal:ip-clause-review` |
| 海关来通知，说扣到仿冒我们的货 | `/ip-legal:infringement-triage` |
| 商标、专利、海关备案的台账，到期和欠费；商标被人申请撤销；想拦住别人很像的商标 | `/ip-legal:portfolio` |
| 一个案子要单独建档 | `/ip-legal:matter-workspace` |
| 第一次用，或者情况变了 | `/ip-legal:cold-start-interview`、`/ip-legal:customize` |

没有做过 `cold-start-interview` 也能用，会按一般情况写，并说明假设。

## 依据

- `references/china-ip-authority-template.md`：条文样板，官方原文，2026-12-26 核对，2027-01-24 以后要重新核对。收了商标法两版（2019 年修正本、2027-01-01 施行的 2026 年修订本）、专利法和实施细则、著作权法、软件条例、反不正当竞争法、电子商务法、民法典、海关条例和实施办法、布图设计条例等法律法规，以及惩罚性赔偿、著作权（2026 修正）、商业秘密、专利、商标、行为保全、证据、管辖、刑事等司法解释中用得到的条文；另收商标指导性案例280—285号的裁判要点（2027-01-01）。
- `references/china-ip-playbook.md`：怎样判断。
- `references/currency-watch.md`：近两年的新规、没有公布的草案、每次核对看哪里。
- `references/legal-source-rules.md`：来源层级和核对状态。
- `references/china-case-authority.md`、`references/case-authority-sources.json`：案例怎样用、从哪里更新。
- `references/preflight.md`：每个技能开始以前读什么。
- `references/local-workflow-contract.md`：事项工作台的规则。
- `references/test-cases-cn.md`：回归用例。

没有收的：商标审查审理指南，专利审查指南的大部分（只摘了十几段），类似商品和服务区分表、各平台规则、开源许可证原文、植物新品种和地理标志的专门规定、境外法律。

## 提醒

- `agents/ip-renewal-watcher.md`：读台账，列出快到期和在补救期里的权利。只提醒，不缴费、不提交。
- 默认不带连接器（`.mcp.json` 为空）。有授权的法律数据库、专利检索库的，按 `references/legal-source-rules.md` 的顺序用。

## 和其他插件

AI 生成内容、训练数据：`ai-governance-legal`；广告、直播：`product-legal`；员工合同、竞业限制：`employment-legal`；合同其他条款：`commercial-legal`；诉讼：`litigation-legal`。

## 例子

```text
/ip-legal:clearance 新茶饮想叫"山雾里"，后天印瓶标
/ip-legal:takedown 我们的边几被投诉外观侵权，链接已经下架，年货节要恢复
/ip-legal:portfolio 接手了一份台账，帮我看哪些快到期
```
