---
name: launch-tracker
description: >
  维护中国大陆产品上线事项的本地 YAML 台账，并按人工指定窗口生成待法务审查队列；不读取外部产品系统或自动通知。
argument-hint: "<status | add | import | list | update | queue | close> [launch-id] [--days N]"
---

# /launch-tracker

## 事项预检

开始实质工作前执行，只读，不创建、启用或修改画像、事项或任何状态文件：

1. 读取执业画像 `~/.claude/plugins/config/claude-for-legal/product-legal/CLAUDE.md` 和同目录下的 `matters/index.yaml`（如有）。画像缺失的，按插件 `CLAUDE.md`“执业画像缺失时的统一处理”继续。
2. 索引不存在或未启用事项空间的，以执业层面（practice-level）继续，不创建事项。索引读取或解析失败，不当作索引不存在，暂停并说明。
3. 已启用但没有当前事项（`active_matter: null`）的，询问继续执业层面还是切换到已有事项，不代为选择。
4. 有当前事项的，只读取该事项的 `matter.yaml` 和本次获准的材料。默认不跨事项读取；`heightened`、`clean_team` 事项不得隐式跨读。
5. 生成的文件须经用户确认写入并实际写入成功后，才记入该事项的 `history.yaml`。

给法务、律师的，输出开头写明本次读取范围：执业层面，或当前事项的 slug；给业务的，并入文末备注，用白话写。

## 定位

这是 Phase 1.5 的本地、人工触发上线台账。输入只来自用户手工录入或当前会话上传的 PRD、排期表和需求清单。它不连接飞书、企微、钉钉、WPS、TAPD、Jira 或内部系统，也不决定是否上线。

## 数据位置

```text
~/.claude/plugins/config/claude-for-legal/product-legal/
├── launch-tracker.yaml
└── launch-tracker-history.yaml
```

## 台账 Schema

```yaml
version: 1
updated_at: "YYYY-MM-DDTHH:MM:SS+08:00"
entries:
  - launch_id: launch-20260731-example
    title: "产品/功能名称"
    owner: "产品负责人"
    legal_owner: "法务负责人或待指定"
    launch_date: "YYYY-MM-DD"
    review_deadline: "YYYY-MM-DD"
    status: planned
    source: manual
    matter_slug: null
    channels: []
    regions: [china-mainland]
    risk_tags: []
    materials: []
    legal_review:
      status: not_started
      reviewed_at: null
      output_path: null
      decision: null
    notes: []
```

`launch_id` 里的日期用上线日；改期以后编号不变，只改 `launch_date`。`legal_review.status` 只用 `not_started`、`in_progress`、`done`。

允许的 entry status：`planned`、`needs_review`、`in_review`、`conditional_go`、`blocked`、`cleared`、`launched`、`closed`。`cleared` 仅表示台账记录了人工复核结论，不代表本技能作出批准。

## 子命令

- `status`：只读显示台账是否存在、条目数和最近更新时间。
- `add`：采集单个条目，显示完整 YAML，经确认后写入。
- `import`：解析当前会话上传的表格/文本，先输出拟导入清单和重复项，经确认后批量写入。
- `list`：按状态、Owner 或日期只读列出条目。
- `update <launch-id>`：显示字段 diff，经确认后写入；不得自行把状态改成 `cleared`。
- `queue [--days N]`：生成未来 N 天内或已逾期的人工审查队列，默认 30 天；只读，不改变条目。
- `close <launch-id>`：经确认后设为 `closed`，保留全部历史，不删除。

## ID、去重与历史

- `launch_id` 必须匹配 `^launch-[0-9]{8}-[a-z0-9][a-z0-9-]{0,40}$`。
- 写入前按 `launch_id` 去重；标题规范化后与 launch date 相同的条目作为疑似重复，必须交用户选择 merge 或保留。
- 每次成功写入向 `launch-tracker-history.yaml` 追加唯一事件：`event_id`、时间、action、launch_id、before、after、actor: human-confirmed。
- 写前解析旧 YAML，写后验证 schema 和唯一性；失败时保留旧文件或 `.bak`，并提供待恢复片段。

## 审查队列

**窗口内的**（从今天到第 N 天，或者已经过了上线日还没有做完法务复核），`legal_review.status` 为 `not_started`、`in_progress` 的都进队列。

**窗口外的不进队列，但一个都不能漏。** 有下面情形的，另列一组"要提前准备的"，写明为什么现在就要问：备案、登记、认证、许可还没有办；面向孩子；用人脸、人声、生成式 AI；上线日落在长假里；七天以内就要进窗口的（写明哪天进）。其余的用一行列出项目和上线日。

**先后怎样排，分成两件事说：**

1. **先审哪个：** 按上线日由近到远；同一周的，会直接收用户的钱、伤到人、涉及孩子的排前面；只改颜色排版的，在同一周里放后面，写"看一眼就行"。
2. **今天先催什么：** 没有就不能上、又要等别人给的材料（3C 证书、许可、备案、监护人同意方案、供应商资质），不管上线日在哪一天，都今天催。

- 缺材料只列**和这个项目有关的**，不要每项都列全套。电器、儿童用品、充电类等可能在强制认证目录里、又没有给证书的，写"在目录里的话，没有证书不能上架、不能预售；先请负责人到国家认监委网站查"；明显不在目录里的（书、文具）不要求 3C。
- `review_deadline` 表里没有的，按上线日往前推给建议值，标明"建议，待确认"；已经不够时间的，写"建议跟负责人谈改期"。
- 可以附一段能直接转发给产品部的催材料消息，按人分开写。
- 只要求预览、还没有写入的，可以按预览内容排队列，写明"没有写入"。
- 给法务的，每一项给出 `/product-legal:launch-review` 的建议输入；给业务的，放在台账预览后面，写成"材料到齐以后怎样开始审"。不得自动运行完整审查。

## 与 Matter Workspace 联动

`matter_slug` 可引用已存在且未归档的 product matter。引用前校验 `matters/index.yaml`；找不到时保留 `null` 并提示。不得因 tracker 条目自动创建、切换或读取 matter。

## 人工确认门

`add/import/update/close` 必须先预览并取得明确确认。对外通知、上线放行、阻断、下架、召回、监管提交和状态变更到 `cleared` 需要独立法务/律师确认。

## 输出

标题、表头用中文；编号和 YAML 字段名照原样。

```markdown
# 上线审查队列（到 [日期]）

> [页眉]

## 先审哪个
[一两句：第一个是谁、为什么；今天先催什么]

| 先后 | 时间段 | 项目和编号 | 上线日 | 要看的问题 | 还缺的材料 | 负责人 |
|---|---|---|---|---|---|---|
[时间段按 已逾期、0—7 天、8—14 天、15—N 天]

## 要提前准备的（窗口外）

## 请您选
[重复的条目：合并还是保留；日期、负责人不清楚的]

## 台账预览（没有写入）

## 说明
[依据和备注；只用本地手工录入的数据；没有轮询、通知；没有替您决定能不能上线]
```

修改本技能后，用 `references/test-cases-cn.md` 的 Case 33、34、45 核对。
