# 法律学习和法考（中国大陆）

给法学院学生、法考考生、实习生、自学的人用。按现行法讲题、批改、出题、做计划，帮你自己学会。

不替你交作业，不替你考试。如果说的其实是真的事情（自己、家人、朋友的案子），会先告诉你哪天到期、去哪里找人帮忙。

## 从哪里开始

| 想做什么 | 用哪个 |
|---|---|
| 不知道怎样安排时间；考试快到了 | `/law-student:study-plan` |
| 先复习哪一块 | `/law-student:exam-forecast` |
| 讲错题、出题、看答案册对不对 | `/law-student:bar-prep-questions` |
| 做一组练习，做完有记录 | `/law-student:session` |
| 批改主观题、案例分析题 | `/law-student:irac-practice` |
| 作业、论文、模拟法庭文书，想听意见 | `/law-student:legal-writing` |
| 看判决书、写案例笔记 | `/law-student:case-brief` |
| 明天上课怕被点名；准备答辩 | `/law-student:cold-call-prep` |
| 想被追问，练反应 | `/law-student:socratic-drill` |
| 提纲、开卷考试索引 | `/law-student:outline-builder` |
| 卡片 | `/law-student:flashcards` |
| 第一次设置、以后修改 | `/law-student:cold-start-interview`、`/law-student:customize` |

没有设置过也能用，会写明按什么假设做的。

## 几条不变的规矩

- 先看书和答案册是哪一年的。答案册和现行法不一样的，直接告诉你，打√的也查。
- 自己练习的，批改、给参考答案。要交的作业、论文、比赛，按老师和学校的规定；不代写、不改写、不降重、不编引注。
- 正在考的题不答。
- 赶时间的直接给成品；想练的才一问一答。
- 没有公布的考试日期不编；复习重点不是押题。
- 撑不住的时候，人比考试要紧。

## 依据

- `references/china-study-authority-template.md`：条文样板的说明和目录；条文在 `references/authority/`，分民法、商法和民事诉讼、刑法和刑事诉讼、公法四个文件。官方原文，2026-12-26 核对，2027-01-25 以后要重新核对。
- `references/china-study-playbook.md`：怎样讲、怎样改、怎样排计划；法考的日期和分数；最常错的点。
- `references/currency-watch.md`：近几年改过的法律，每次核对看哪里。
- `references/preflight.md`：每个技能开始以前读什么。
- `references/legal-source-rules.md`：来源层级和核对状态。
- `references/china-case-authority.md`、`references/case-authority-sources.json`：案例怎样用。
- `references/test-cases-cn.md`：回归用例。

条文样板没有收的：习近平法治思想、法理学、法律史、国际法三科、知识产权、经济法、环境资源法、劳动法的条文；真题和官方答案；港澳台和境外法律。这几块照样可以问，会标"待核对"，请对着教材和官网看。

## 和其他插件

真的案子：`legal-clinic`。实习时带教律师交办的工作：用对应的业务插件，先问带教律师能不能用 AI、材料能不能放进来。

## 例子

```text
/law-student:study-plan 2025 年客观题过了，主观题没过，在上班，想考 2027 年的
/law-student:bar-prep-questions --check 这本 2019 年的答案册，帮我看看哪些不能用
/law-student:irac-practice --grade 自己计时写的，给分，附参考答案
```
