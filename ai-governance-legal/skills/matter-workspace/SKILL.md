---
name: matter-workspace
description: >
  按 AI 系统、供应商、备案或者投诉事件建专项工作台，放材料、期限和进度；支持 new、list、switch、close、none，不同专项互不混用。
argument-hint: "<new | list | switch | close | none> [专项名称]"
---

# /matter-workspace

只管建档和切换；怎样判断用其他技能。目录：

`~/.claude/plugins/config/claude-for-legal/ai-governance-legal/matters/<slug>/`

当前专项记在画像的 `## Matter Workspaces` 里。

## 命令

- `new <slug>`：建 `matter.md`、`history.md`、`notes.md`、`outputs/`。先问：是什么事（上线评估、备案、采购、投诉、出事、新规整改）、哪个系统、谁负责、谁批、最近的期限、有哪些材料、谁不能看。
- `list`：列进行中的和归档的，带最近的期限。
- `switch <slug>`：切换。
- `close <slug>`：写明结果，移到 `_archived/<slug>`，不删文件。
- `none`：回到公司层面。

不跨专项读材料，除非画像允许并且用户明确要求。

## matter.md

```markdown
# AI 专项

- 专项、类型：
- 系统编号、供应商：
- 负责人、批准人：
- 状态、开始日期：

## 期限
| 事项 | 从哪天算 | 最晚 | 法定还是自定 | 状态 |
|---|---|---|---|---|

## 材料
| 材料 | 来源、日期 | 状态 |
|---|---|---|

## 要做的
| 做什么 | 谁 | 哪天前 | 凭据 |
|---|---|---|---|

## 谁可以看
```

## 输出

标题、页眉（按 `CLAUDE.md`）；做了什么、当前是哪个专项、最近的期限；备注放文末。
