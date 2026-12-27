# 动态清单

状态截至 2026-12-26。Claude Code 改得很快，**给命令以前，版本对不上、命令报错的，请用户运行 `claude plugin --help` 看一眼。** 法律部分过了 2027-01-25 重新核对。

## Claude Code 官方文档（playbook 第 2、3、7、13 节的来源）

| 内容 | 网页 |
|---|---|
| 插件能做什么、装以前怎样看、不信任了怎样移除 | code.claude.com/docs/en/plugins/security.md |
| 安装、停用、更新、市场 | code.claude.com/docs/en/plugins/install.md |
| 命令和参数、卸载删什么 | code.claude.com/docs/en/plugins/cli-reference.md |
| 文件放在哪里、版本怎样算、几层设置谁优先、自动更新 | code.claude.com/docs/en/plugins/loading.md |
| 插件里可以有什么 | code.claude.com/docs/en/plugins/components.md；manifest-reference.md |
| 技能的开头、`allowed-tools`、打开就运行的命令 | code.claude.com/docs/en/skills.md |
| 单位统一限制 | code.claude.com/docs/en/plugins/org.md |

每次核对先看这几处有没有变：版本号怎样算；禁用以后后台程序停不停；卸载删不删数据；第三方市场默认自动更新没有；`allowed-tools` 是放行还是限制；写全名字安装还有没有确认页。

claude.ai 账号里开的插件会同步到用同一个账号登录的电脑上（编号 `名字@synced`），钩子也一起；电脑上装的不会反过来同步。带 `bin/` 的插件，网页和 Cowork 那边装不了。

## 法律

| 文件 | 施行 | 影响 |
|---|---|---|
| 国家网络安全事件报告管理办法 | 2025-11-01 | 较大以上的事件，一般单位四小时内报省级网信部门 |
| 网络安全法（2025 修正） | 2026-01-01 | 条号、罚款有变 |
| 仲裁法（2025 修订） | 2026-03-01 | 撤销裁决从六个月变成三个月；以前收到裁决的怎样衔接，到 2026-12-26 没有查到规定 |
| 律师法（2026 修正） | 2026-09-01 | 保密从第38条变成第41条 |
| 促进和规范数据跨境流动规定 | 2024-03-22 | 哪些出境不用申报、不用订标准合同 |

技能里的业务法律看各业务插件自己的 `currency-watch.md`。
