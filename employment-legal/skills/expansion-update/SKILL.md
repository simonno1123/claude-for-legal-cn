---
name: expansion-update
description: >
  Phase 2 暂缓模块：涉外用工/境外扩张事项状态更新提示。第一阶段仅提醒该能力未正式启用，不维护 EOR 或境外实体 tracker。
argument-hint: "[国家/地区名称]"
---

# /expansion-update

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

输出开头写明本次读取范围：执业层面，或当前事项的 slug。

## Phase 2 挂起声明

`expansion-update` 已从中国劳动法 Phase 1 主线中挂起。不得沿用原项目 EOR、境外实体、美国母公司或外国劳动法 tracker 逻辑。

## Instructions

1. 告知用户涉外用工扩张 tracker 不属于 Phase 1。
2. 如用户已有外部律师意见或项目清单，可帮助整理为“待核对事项清单”，但不得生成境外法律结论。
3. 对涉及中国员工外派、跨境数据、境外社保税务、签证和个税事项，统一标注“需目标法域当地律师/税务/移民顾问确认”。

## 输出格式

```markdown
# 涉外用工扩张状态

**状态：** Phase 2 暂缓
**可做：** 整理用户提供的项目事项、责任人和待核对问题
**不可做：** 输出境外劳动法/EOR/税务/移民结论
```
