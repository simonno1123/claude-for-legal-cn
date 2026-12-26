# AI 治理（中国大陆）

给企业法务、律师、产品和合规人员用：判断一个 AI 功能能不能上、要办哪些手续；审 AI 采购合同；写员工使用规定；处理数字人、仿声投诉和内容出错；管系统台账和新规。

输出是内部初稿。上线、备案、签约、向机关报告、对外答复以前，要由法务或者中国执业律师看过。

## 从哪里开始

| 手里有什么 | 用哪个 |
|---|---|
| 一个想上线的 AI 功能，或者已经上线、不知道缺什么 | `/ai-governance-legal:use-case-triage` |
| 投诉函、出错的截图、泄露、网信部门的通知 | `/ai-governance-legal:ai-incident-response` |
| 对公众的服务，要准备安全评估、备案或者登记 | `/ai-governance-legal:security-assessment` |
| AI 工具、模型接口的合同 | `/ai-governance-legal:vendor-ai-review` |
| 要一份员工使用 AI 的规定 | `/ai-governance-legal:policy-starter` |
| 一批新规定，对照现有系统 | `/ai-governance-legal:reg-gap-analysis` |
| 系统清单要建、要更新 | `/ai-governance-legal:ai-inventory` |
| 评估要和公司制度、台账对上，留一份记录 | `/ai-governance-legal:aia-generation` |
| 定期自查制度和实际做法 | `/ai-governance-legal:policy-monitor` |
| 一个专项要单独建档 | `/ai-governance-legal:matter-workspace` |
| 第一次用，或者情况变了 | `/ai-governance-legal:cold-start-interview`、`/ai-governance-legal:customize` |

没有做过 `cold-start-interview` 也能用，会按一般情况写，并说明假设。

## 依据

- `references/china-ai-authority-template.md`：条文样板，官方原文，2026-12-26 核对，2027-01-25 以后要重新核对。收了生成式人工智能、拟人化互动、标识、深度合成、算法推荐、安全评估、事件报告、伦理审查等规定，最高人民法院关于人工智能案件的意见，国家网信办的备案公告和系统通告，以及网络安全法、数据安全法、个人信息保护法、民法典等法律中用得到的条文。
- `references/china-ai-governance-playbook.md`：怎样判断。
- `references/currency-watch.md`：近两年的新规、没有公布的草案、每次核对看哪里。
- `references/legal-source-rules.md`：来源层级和核对状态。
- `references/china-case-authority.md`、`references/case-authority-sources.json`：案例怎样用、从哪里更新。
- `references/test-cases-cn.md`：回归用例。

没有收的：各省网信部门的材料清单，医疗、金融、教育、新闻等行业规定，境外法律。

## 状态文件

在 `~/.claude/plugins/config/claude-for-legal/ai-governance-legal/`：`CLAUDE.md`（画像）、`ai-systems.yaml`、`use-case-registry.yaml`、`vendor-ai-playbook.yaml`、`policy-sweep-log.yaml`、`matters/`。

## 和其他插件

个人信息、出境：`privacy-legal`；著作权、开源：`ip-legal`；广告、直播、消费者：`product-legal`；用工：`employment-legal`；检查和处罚：`regulatory-legal`；诉讼：`litigation-legal`。

## 例子

```text
/ai-governance-legal:use-case-triage 我们想在 App 里加一个 AI 问答，用的是别人的模型接口
/ai-governance-legal:vendor-ai-review 这份客服质检软件合同能不能签
/ai-governance-legal:ai-incident-response 离职主播说我们的数字人用了她的声音
```
