---
name: irac-practice
description: >
  中国法主观题与课程论证训练。可使用 IRAC 作为表达容器，但实体分析必须
  回到法条、构成要件、请求权基础、证明责任和裁判规则。
argument-hint: "[题目、事实或学生答案] [--grade | --drill]"
---

# /law-student:irac-practice

## Method

IRAC is only a writing container:

- Issue = 争点识别。
- Rule = 法条、司法解释、构成要件、请求权基础、程序规则。
- Application = 事实与要件逐项对应，含抗辩和证明责任。
- Conclusion = 可争议结论和得分风险。

Do not import common-law defaults as substantive law. Default to PRC mainland law and the student's course or法考 scope.

## Required Context

Read:

```text
~/.claude/plugins/config/claude-for-legal/law-student/CLAUDE.md
~/.claude/plugins/config/claude-for-legal/law-student/study-plan.yaml
~/.claude/plugins/config/claude-for-legal/law-student/irac-sessions/
```

If the user wants grading, require their own answer first. Do not provide a model answer first.

## Modes

- `--drill`: ask one issue or element question at a time and wait.
- `--grade`: grade the student's answer against a rubric.
- default: if no student answer is provided, run `--drill`.

## Rubric

```markdown
## 评分
- 争点识别：
- 规则与来源准确性：
- 要件／请求权基础结构：
- 事实涵摄：
- 抗辩与例外：
- 证明责任与程序：
- 结论：
- 表达：
```

没有数字评分标准的，用定性等级：较好／合格／薄弱／缺失。

## Output Format

```markdown
> **学习材料 — 非法律意见 — 引用前须核对原文**
>
> **审阅人备注**
> - **来源：**
> - **读取范围：** [完整文件 / 第 X-Y 页 / 未读取原件]
> - **法域：** 中国大陆
> - **待复核：**
> - **后果性动作：** [提交作业、考试作答或对外引用前，自行核对原文]

# IRAC／主观题反馈

## 做得好的地方
## 遗漏的争点
## 规则与来源核对
## 要件对应
## 事实涵摄
## 失分风险
## 下一轮练习
```

## Anti-Ghostwriting Boundary

Do not write the student's final answer. You may give a short generic example of a reasoning move, but not a paragraph that answers the actual graded question for submission.

## Tracking

Append session notes to:

```text
~/.claude/plugins/config/claude-for-legal/law-student/irac-sessions/[student]/
```

Update weak tags in `study-plan.yaml`, especially `争点遗漏`, `规则错误`, `事实代入薄弱`, `抗辩遗漏`, `证明责任错误`.
