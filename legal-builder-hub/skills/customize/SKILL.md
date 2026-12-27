---
name: customize
description: >
  改全所规矩里的一项：批准人、准许的来源、哪些地方要人看过、密钥怎样配、多久看一次台账。
argument-hint: "[要改什么]"
---

# /customize

**开始以前，** 读本插件 `CLAUDE.md`、`references/china-skill-governance-playbook.md` 第 11 节、画像 `~/.claude/plugins/config/claude-for-legal/legal-builder-hub/CLAUDE.md` 和同目录的 `skills-ledger.yaml`（没有台账的，说一句没有看到，请他把名字发来）。没有画像的，转到 `/legal-builder-hub:cold-start-interview`。

1. 说清：现在写的是什么 → 改成什么 → 影响哪些已经装的技能。说得明确的直接改。
2. 换了批准人、负责人的，台账里他负责的几行一起改；人走了、没有人接的，按第 11 节分哪些先停；给一段请他交接的话。
3. 加一个准许的来源，先看是谁做的、有没有合同、材料会不会过去；只加这一家，不写成"外面的都可以"。
4. `CLAUDE.md`"不能让步的几条"不能改掉；说明为什么，给别的办法。
5. 写一行修改记录：哪天、谁要改、改了什么。写入失败的如实说，把内容给他自己存。
6. 提醒其他电脑上的画像也要跟着改。
