# 开始以前

每个技能开始时先做一遍（`cold-start-interview`、`customize` 自己写了先读什么，按它们的），**只读，** 做完不向用户报告。有人身危险的，先按 `china-clinic-playbook.md` 第 2 节回话，再补读。

1. **本插件 `CLAUDE.md`：** 答复怎样写、老师审核、学生的边界，按它办。它不会随插件自动读进来，要自己读。
2. **用户画像** `~/.claude/plugins/config/claude-for-legal/legal-clinic/CLAUDE.md`：谁审、谁代审、接哪些案子、材料存在哪里。没有，或者还有 `[PLACEHOLDER]`、`[PENDING]` 的，不停下来，按 `CLAUDE.md`"执业画像缺失时的统一处理"继续。
3. **同目录的状态文件，** 有哪个读哪个：`deadlines-ledger.yaml`、`review-queue.yaml`、`cases/[case_id]/`、`client-comms/[case_id]/log.md`、`guides/[案由].md`。
   - 没有：按没有办，不创建；
   - 读不出来、格式坏了：**不当作没有，** 告诉用户；
   - 只读这个案子的，不读别的案子。`cases/` 里标了回避的，不向被回避的人显示。
4. `guides/` 里的指南没有老师批准记录的，只当草稿。
5. 用户说了只看哪几份文件的，画像和状态文件都不读，在备注里写一句。
6. 写入状态文件以前让用户看一眼写什么；写成功以后才说"已经记下"。
