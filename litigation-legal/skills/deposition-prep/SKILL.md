---
name: deposition-prep
description: >
  中国庭审与证人/当事人陈述准备。保留命令名以兼容路由，但语义改为 hearing-witness-prep，不再生成美式 deposition outline。
argument-hint: "[当事人/证人/鉴定人/专家辅助人姓名或材料]"
---

# /deposition-prep

> 兼容命令：本命令已由 `/litigation-legal:witness-trial-prep` 取代，仅为旧命令名保留路由。

先完整读取本插件 `skills/witness-trial-prep/SKILL.md`，按其强制规则、工作流和输出格式执行庭审和证人准备。本文件不另设规则，避免新旧两份规则不一致。

- 不生成美式 deposition outline。
