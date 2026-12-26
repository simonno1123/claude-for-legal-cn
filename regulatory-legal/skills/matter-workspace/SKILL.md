---
name: matter-workspace
description: >
  以监管专项、征求意见、整改项目、行政检查或处罚应对为单位建立工作台；支持 new/list/switch/close/none 的轻量事项隔离。
argument-hint: "<new | list | switch | close | none> [专项名称]"
---

# /matter-workspace

## 目标

为监管专项、整改项目、征求意见、行政检查或处罚应对建立独立工作台，避免不同专项的材料、负责人、期限和输出混淆。本技能只管建档和切换；检查、责令改正、处罚告知怎样应对，用 `/regulatory-legal:enforcement-response`。

默认目录：

`~/.claude/plugins/config/claude-for-legal/regulatory-legal/matters/<matter-slug>/`

## 子命令

- `new <slug>`：创建监管专项工作台。
- `list`：列出当前和归档专项。
- `switch <slug>`：切换当前专项。
- `close <slug>`：归档专项，不删除文件。
- `none`：回到 practice-level 上下文。

## Workflow

1. 读取监管画像中的 `## Matter workspaces` 或当前 active matter。
2. 如未启用 matter workspace，但用户只是做企业内部单一监管项目，可输出 practice-level 状态并说明不需要切换。
3. 创建时写入 `matter.md`、`history.md`、`notes.md`。
4. 不跨 matter 读取材料，除非配置明确允许且用户明确要求。

## matter.md 模板

```markdown
# 监管专项工作台

## 基本信息
- 专项：
- Slug：
- 来源：
- 监管机关：
- 负责人：
- 状态：
- 开始日期：

## 材料
| 材料 | 来源 | 版本 | 状态 |
|---|---|---|---|

## 动作
| 动作 | 负责人 | 截止（法定或者内部） | 状态 |
|---|---|---|---|

## 机关文书
| 文书 | 送达日期 | 签收人 | 文书写的期限 | 法定期限 |
|---|---|---|---|---|

## 关联台账
- 整改编号：
- 征求意见编号：

## 保密和权限
```

## 输出

标题、页眉和备注的位置按 `CLAUDE.md` 输出要求，备注放文末：

```markdown
# 监管专项工作台状态

[页眉，按 CLAUDE.md]

[做了什么：新建、切换、归档；当前是哪个专项；最近的一个期限]

| 专项 | 状态 | 负责人 | 最近的期限 |
|---|---|---|---|

> **审阅人备注**
> - **读取范围：** [读了哪几个专项的文件]
> - **待复核：** [权限、跨专项读取、归档]
```

不跨专项读取或者输出没有授权的材料。
