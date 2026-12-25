---
name: nda-review
description: >
  中国保密协议、商业秘密保护协议和技术交流 NDA 审查。区分一般保密信息与商业秘密，识别竞业/不招揽/IP转让/数据处理等夹带条款。
argument-hint: "[NDA、保密协议、商业秘密协议、技术交流协议]"
---

# /nda-review

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/commercial-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## 强制规则

- 调用 `references/china-nda-playbook.md` 和 `references/china-nda-triage-rules.yaml`；审查意见的写法和文本自查按 `references/china-commercial-contract-playbook.md` 对应两节；法律依据先查 `references/china-contract-authority-template.md`。
- 不得把 non-compete、fee-shifting、prevailing party、route to signature 作为默认美国式检查项。
- 红黄绿仅代表内部流转建议，不代表可以直接签署。

## 分流标准

逐项核对 `references/china-nda-triage-rules.yaml`，先看 Red，再看 Yellow，都没有命中并且满足全部 Green 条件的，为 Green。

- **Green：** 可进入签署前复核。
- **Yellow：** 写作"Yellow：法务确认【事项】以后，可进入签署前复核"；有"必须改"的，另按通用审查框架写结论。
- **Red：** 必须升级。

只差我方内部事实（如会不会交付样品）的，按现有材料分流，写明事实不同时会变成哪一档。

## 输出格式

审阅人备注的栏目以插件 `CLAUDE.md` 的模板为准，下列只写各自的内容。没有"必须改"的，按通用审查框架"审查意见的写法"第 10 点写短。

```markdown
# 保密协议审查初稿

> **内部法律分析初稿 — 保密文件 — 需中国执业律师/企业法务复核**
>
> **审阅人备注**
> - **来源：** [协议版本]
> - **读取范围：** [条款]
> - **法域：** 中国大陆 / [涉外因素]
> - **待复核：** [商业秘密/个人信息/竞业/违约金]
> - **后果性动作：** [发送、签署、提交、付款等须人工确认]

## 分流结论
[Green / Yellow / Red]，[通用审查框架第 2 点的结论]

## 风险矩阵

| 等级（必须改 / 争取改 / 提示） | 条款及原文 | 问题 | 依据 | 改法 |
|---|---|---|---|---|

## 修改文本
[Yellow、Red 的，写可以直接替换的条款文字；使用人要直接发给对方的，另存对外修改稿，本节只写文件名和需要我方填写的地方]

## 可以让步的条款
| 条款 | 先提 | 可以退到 | 不能再退 |
|---|---|---|---|

## 对我方有利、保留
- [条款及理由]

## 待补材料和事实
- **向我方内部确认：**
- **向对方索要：**

## 依据清单
| 依据 | 用于哪一条意见 | 状态 |
|---|---|---|

## 签署前待办
- [ ] 保密信息定义
- [ ] 使用目的
- [ ] 例外
- [ ] 返还/销毁
- [ ] 违约责任
```

## 回归测试（维护插件时用，审查时不执行）

用 `references/test-cases-cn.md` 的 Case 5、Case 19、Case 20 做人工回归。
