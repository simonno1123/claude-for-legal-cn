---
name: dsar-response
description: >
  兼容旧命令，已由 /privacy-legal:pi-rights-request 取代：中国个人信息主体权利请求响应。
argument-hint: "[用户请求/客服工单/账号信息/处理记录]"
---

# /dsar-response

> 兼容命令：本命令已由 `/privacy-legal:pi-rights-request` 取代。收到查阅、复制、更正、补充、删除、撤回同意、注销账号或自动化决策说明请求时，按 `skills/pi-rights-request/SKILL.md` 的全部规则、时限与例外和输出格式处理；本文件仅保留路由兼容。

## 强制规则

- 本技能在中国法语境下等同 `pi-rights-request`，不另设规则。
- 不得默认适用 GDPR/CCPA 的时限或例外。
- 对外回复、删除数据前必须人工确认。
