---
name: legal-hold
description: >
  中国证据留存通知、证据保全准备和内部数据冻结。保留命令名以兼容路由，但不再按美国 legal hold 制度处理。
argument-hint: "[案件/事项] [--issue | --refresh | --release | --status]"
---

# /legal-hold

> 兼容命令：本命令已由 `/litigation-legal:evidence-preservation` 取代，仅为旧命令名保留路由。

先完整读取本插件 `skills/evidence-preservation/SKILL.md`，按其强制规则、工作流和输出格式执行证据留存和保全准备。本文件不另设规则，避免新旧两份规则不一致。

- 不按美国 legal hold 制度处理。
