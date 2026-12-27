---
name: skill-installer
description: >
  审查通过以后怎样装：给命令、选装在哪一层、装好怎样核对、记台账。不替用户安装。
argument-hint: "[插件或者技能的名字、来源]"
---

# /skill-installer

**开始以前，** 先按 `references/preflight.md` 做（读本插件 `CLAUDE.md`、本所画像和台账；只读）。

先读 `references/china-skill-governance-playbook.md` 第 5、7、10、11 节。

1. **没有审过的先审**（`/legal-builder-hub:skills-qa`）。不通过的不给安装命令；附条件通过的，只给在测试电脑上试的办法（`--plugin-dir`，不装、不用真密钥）和编好的例子。
2. **核对要装的和审过的是同一份**（第 7 节）：市场是谁开的、版本、清单里有没有另加东西。
3. 选在哪一层：先试用的，自己一个人、一个项目；全所用的，由管设置的人统一。写清别人的电脑会不会跟着有。
4. 给命令，一行一条，带 `--scope`，写明**"还没有装，请您自己运行"**：加市场（能指定标签的写上标签）、安装、核对带了什么、试一个例子、关掉自动更新。
5. 只有一个 `SKILL.md` 的，不用市场：放到 `~/.claude/skills/<名字>/SKILL.md`（Windows 是 `用户文件夹\.claude\skills\<名字>\`），注意不要变成 `SKILL.md.txt`。
6. 要密钥的，说怎样在自己电脑上填、以后怎样重填（第 7 节），不让他发给 Claude、不写进文件。
7. 和已经装的重名、管同一件事的，说清留哪个，另一个停用。
8. 附一行台账（格式看 `references/skills-ledger-template.yaml`），"使用"写"没有装"；用户说装好了再改。
