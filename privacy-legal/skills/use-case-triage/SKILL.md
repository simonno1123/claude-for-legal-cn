---
name: use-case-triage
description: >
  中国个人信息处理活动初筛。判断新功能、营销活动、SDK 接入、AI 训练、员工数据处理或跨境共享是否可推进、需 PIPIA、需专项复核或应暂停。
argument-hint: "[处理活动说明/产品需求/数据流/SDK 或供应商说明]"
---

# /use-case-triage

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/privacy-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## 强制规则

- 调用 `references/china-privacy-data-playbook.md`。
- 输出分类只能使用：`PROCEED`、`PIPIA REQUIRED`、`SPECIAL REVIEW`、`STOP`。
- 不得输出 GDPR DPIA、CCPA、US sectoral law 作为默认判断。

## 判断路径

1. 明确处理者身份、数据主体、个人信息类型、处理目的、处理方式、保存期限。
2. 检查是否涉及敏感个人信息、未成年人、自动化决策、委托处理、共同处理、对外提供、公开、跨境提供。
3. 检查告知同意、单独同意、最小必要、拒绝授权后可用性、撤回同意机制。
4. 检查是否与隐私政策、SDK 清单、App 权限、合同承诺不一致。
5. 如涉及重要数据、CII、境外传输、监管高压行业，标注专项复核。

## 输出格式

```markdown
# 个人信息处理活动初筛

> **内部法律分析初稿 — 保密文件 — 需中国执业律师/企业法务复核**
>
> **审阅人备注**
> - **来源：** [官方来源（注明层级）/ 商业数据库（注明服务名）/ 用户提供 / 模型知识 - 待核对]
> - **读取范围：** [完整文件 / 数据清单 / 第 X-Y 页 / 未读取原件]
> - **法域：** 中国大陆 / [跨境传输或境外法因素]
> - **待复核：** [法条版本与条号、监管口径、申报门槛、期限、待补材料]
> - **后果性动作：** [对外发送、监管提交、用户回复、删除数据、跨境传输前须人工确认]

## 结论
**CLASSIFICATION:** [PROCEED / PIPIA REQUIRED / SPECIAL REVIEW / STOP]

## 触发依据
| 触发项 | 是否命中 | 事实 | 处理要求 |
|---|---|---|---|

## 条件清单
- [ ] 告知/同意
- [ ] 单独同意
- [ ] PIPIA
- [ ] 第三方协议
- [ ] 隐私政策/SDK 清单更新
- [ ] 跨境专项复核

## 建议下一步
1. `/privacy-legal:pia-generation`
2. `/privacy-legal:dpa-review`
3. `/privacy-legal:policy-monitor`
```
