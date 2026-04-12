# 中文内容 10 分验收与返工状态

## 当前总状态

**进行中，已完成逐章返工与多轮构建验证，当前处于最后一轮整体通读与一致性收口阶段。**

当前正在按 `PLAN.md` 的 10 分标准逐章返工，并在执行过程中持续维护可恢复状态。

当前已确认：

- `s13-s19` 的 annotation / scenario 正式消费路径已接通
- `s13` annotation 主轴已从 durable task 修回 runtime task / notification queue
- `s15-s19` annotation 的可见文本已完成一轮中文与 `ja` 残留问题收口
- `s13-s14` annotation 的显著中英夹杂与 `ja` 不顺表达已完成一轮补修
- 桥接层里最显眼的 `ja` 混搭摘要已完成一轮清理
- 当前版本仍未达到 10 分，原因是：
  - `s01-s19` 正文与前端中文已完成逐章返工和批量验证，但最后一轮全站整体通读与一致性收口还没结束
  - 支撑文档、stage checkpoint、导读层里仍有少量口语化表述正在继续收口
  - `ja` 文本虽然已清掉 annotation 与桥接摘要层里最显眼的残留问题，但最终抽查结论还没正式收口
  - 当前修改集中仍存在未跟踪文件，交付基线还不稳定

## 当前正在处理的章节批次

- 当前批次：全站最终通读确认
- 当前阶段：`审稿中`
- 当前焦点：
  - 全站中文是否已经达到 10 分通过线
  - `docs/zh` 支撑文档与导读层是否还残留会拉低收尾质量的口语化表达
  - `web/src/lib/stage-checkpoints.ts` / `web/src/lib/chapter-guides.ts` / `web/src/lib/bridge-docs.ts`
  - `docs/zh/s19-mcp-plugin.md`、`docs/zh/s19a-mcp-capability-layers.md`、`docs/zh/s16-team-protocols.md` 等收尾页的最终语气是否已经足够稳定
  - `s13-s19` annotation / scenario 与桥接层的最后一轮可见文本抽查是否还能挑出影响验收的残留问题
  - `ZH_CONTENT_REWRITE_STATUS.md` 本身是否仍然完全符合当前事实

## 各章节 / 批次状态

| 批次 | 状态 | 备注 |
|---|---|---|
| `s00` 系列与总览文档 | `通过` | 已完成整篇通读、首轮返工与 `extract/build` 验证，本轮重点问题已收口 |
| `s01-s06` | `通过` | `s01-s06` 已完成首轮修订，并已通过本轮 `extract/build` 验证 |
| `s07-s11` | `通过` | 已完成整篇通读、首轮返工，并在本轮 `extract/build` 中通过验证 |
| `s12-s14` | `通过` | `s12` 正文与资产层主轴一致；`s13` scenario、`s14` 正文 / annotation / scenario 已贴回真实实现，并通过本轮 `extract/build` 验证 |
| `s15-s19` 与桥接文档 | `通过` | 已完成整篇通读、首轮资产返工、桥接文档复核，并通过本轮 `extract/build` 验证 |

## 最新发现的问题

1. 全站正文和资产层已经完成逐章返工与批量验证，但最后一轮一致性收口还没做完
   - 当前已经完成到 `s19` 的整篇通读与首轮资产返工；`s19a` 和 `team-task-lane-model` 复核后暂未发现需要立刻返工的硬偏义。
   - 最新一轮里又补收了首页 / 导读 / 桥接页的一批高可见短文案，并重新通过 `extract/build`；当前正在继续压掉支撑文档、stage checkpoint、桥接层和章节收尾页里的残余口语。
2. 状态文件还需要继续跟着最后一轮收口同步
   - 现在的重点已经不再是章节主轴偏义，而是“哪些地方已经可以判 10 分、哪些地方还只是接近 10 分”必须写得更准确。
3. `ja` 残留风险已进一步缩小，但还没有完全关闭
   - 本轮已复核并清理 `s13-s19` annotation 中最明显的不自然表达，以及桥接摘要层里最显眼的混搭表述。
   - 下一步只需要在最后一轮整体验收里确认是否还能再挑出会影响可信度的残留问题。
4. 工作区仍存在关键未跟踪文件
   - `ZH_CONTENT_REWRITE_STATUS.md`
   - `web/src/data/annotations/s13.json` - `web/src/data/annotations/s19.json`
   - `web/src/data/scenarios/s13.json` - `web/src/data/scenarios/s19.json`
   - 这意味着当前结果虽然已写入工作区，但还不算稳定交付基线。

## 已完成的本轮动作

- 已完成 `s00` 批次整篇通读：
  - `s00`
  - `s00a`
  - `s00b`
  - `s00c`
  - `s00d`
  - `s00e`
  - `s00f`
  - `teaching-scope`
  - `glossary`
  - `entity-map`
  - `data-structures`
- 已完成 `s00` 批次首轮返工：
  - 状态文件改成可恢复结构
  - `s00` 总览与参考图收掉明显口语漂移
  - 前端全局入口文案与章节标签完成首轮统一
  - 修复 `s15` annotation 的残余 `ja` 夹生表达
- 已完成当前批次验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
- 已开始 `s01` 逐章审稿：
  - 已通读 `docs/zh/s01-the-agent-loop.md`
  - 已对照 `docs/en/s01-the-agent-loop.md`
  - 已核对 `agents/s01_agent_loop.py`
  - 已核对 `web/src/data/annotations/s01.json`
  - 已核对 `web/src/data/scenarios/s01.json`
  - 已完成 `s01` 首轮修订与验证
- 已完成 `s02` 逐章审稿：
  - 已通读 `docs/zh/s02-tool-use.md`
  - 已对照 `docs/en/s02-tool-use.md`
  - 已核对 `agents/s02_tool_use.py`
  - 已核对 `web/src/data/annotations/s02.json`
  - 已核对 `web/src/data/scenarios/s02.json`
  - 已完成 `s02` 首轮修订与验证
- 已完成 `s03` 逐章审稿：
  - 已通读 `docs/zh/s03-todo-write.md`
  - 已对照 `docs/en/s03-todo-write.md`
  - 已核对 `agents/s03_todo_write.py`
  - 已核对 `web/src/data/annotations/s03.json`
  - 已核对 `web/src/data/scenarios/s03.json`
  - 已完成 `s03` 首轮修订
- 已完成 `s04` 逐章审稿：
  - 已通读 `docs/zh/s04-subagent.md`
  - 已对照 `docs/en/s04-subagent.md`
  - 已核对 `agents/s04_subagent.py`
  - 已核对 `web/src/data/annotations/s04.json`
  - 已核对 `web/src/data/scenarios/s04.json`
  - 已完成 `s04` 首轮修订
- 已完成 `s05` 逐章审稿：
  - 已通读 `docs/zh/s05-skill-loading.md`
  - 已对照 `docs/en/s05-skill-loading.md`
  - 已核对 `agents/s05_skill_loading.py`
  - 已核对 `web/src/data/annotations/s05.json`
  - 已核对 `web/src/data/scenarios/s05.json`
  - 已完成 annotation / scenario 首轮返工：
    - 改回“轻量目录 + `load_skill` 按需加载”的真实主轴
    - 去掉与当前教学实现不符的 prompt caching / `globs` 扩写
    - 场景改成显式 `load_skill` 工具调用，而非循环前自动注入
- 已完成 `s06` 逐章审稿：
  - 已通读 `docs/zh/s06-context-compact.md`
  - 已对照 `docs/en/s06-context-compact.md`
  - 已核对 `agents/s06_context_compact.py`
  - 已核对 `web/src/data/annotations/s06.json`
  - 已核对 `web/src/data/scenarios/s06.json`
  - 已完成 annotation / scenario 首轮返工：
    - 删除代码里不存在的 `MIN_SAVINGS = 20,000`、`148,231 / 150,000` 等阈值叙述
    - 改回 `persisted-output`、`micro_compact`、完整摘要压缩、`.transcripts/` 归档的真实机制
    - 场景改成“先落盘、再微压缩、超过限制后摘要续跑”的实际流程
- 已完成 `s07` 逐章审稿：
  - 已通读 `docs/zh/s07-permission-system.md`
  - 已对照 `docs/en/s07-permission-system.md`
  - 已核对 `agents/s07_permission_system.py`
  - 已核对 `web/src/data/annotations/s07.json`
  - 已核对 `web/src/data/scenarios/s07.json`
  - 已完成 annotation / scenario 首轮返工：
    - 删掉代码中不存在的 `restricted` 模式、`mode-gate` 结果和四态决策写法
    - 改回 `bash` 轻量安全校验 + `deny / mode / allow / ask` 的真实权限路径
    - 把串到任务系统的错误 scenario 改成“默认模式下询问、`always` 追加 allow 规则”的权限流
- 已完成 `s08` 逐章审稿：
  - 已通读 `docs/zh/s08-hook-system.md`
  - 已对照 `docs/en/s08-hook-system.md`
  - 已核对 `agents/s08_hook_system.py`
  - 已核对 `web/src/data/annotations/s08.json`
  - 已核对 `web/src/data/scenarios/s08.json`
  - 已完成首轮返工：
    - 把正文从抽象的 `HookEvent / HookRunner` 讲法收回到当前实现的 `.hooks.json`、外部 shell hook、环境变量和 0/1/2 退出码协议
    - 保留“主循环掌控控制流，hook 只观察 / 拦截 / 注入”的主轴
    - 确认当前 annotation / scenario 与代码主轴基本一致，无需额外重写
- 已完成 `s09` 逐章审稿：
  - 已通读 `docs/zh/s09-memory-system.md`
  - 已对照 `docs/en/s09-memory-system.md`
  - 已核对 `agents/s09_memory_system.py`
  - 已核对 `web/src/data/annotations/s09.json`
  - 已核对 `web/src/data/scenarios/s09.json`
  - 已完成首轮返工：
    - 把正文后半段收回到当前教学 harness 真实实现，重点保留 `save_memory`、frontmatter 单文件、`MEMORY.md` 索引和 prompt 重建
    - 修正 annotation 中“任务完成后统一写 memory”的错误说法，改回会话内即时写入、下一轮 prompt 即可生效
    - 确认 scenario 主轴仍然成立，无需额外重写
- 已完成 `s10` 逐章审稿：
  - 已通读 `docs/zh/s10-system-prompt.md`
  - 已对照 `docs/en/s10-system-prompt.md`
  - 已核对 `agents/s10_system_prompt.py`
  - 已核对 `web/src/data/annotations/s10.json`
  - 已核对 `web/src/data/scenarios/s10.json`
  - 已完成首轮返工：
    - 把正文中的 section 顺序、动态字段和 CLAUDE.md 分层说法收回到当前 `SystemPromptBuilder` 实现
    - 修正 annotation 中错误的组装顺序和额外的 `mode` 动态字段
    - 把串章到团队协议的 scenario 改回真正的 prompt 组装与 `system-reminder` 流程
 - 已完成 `s11` 逐章审稿：
  - 已通读 `docs/zh/s11-error-recovery.md`
  - 已对照 `docs/en/s11-error-recovery.md`
  - 已核对 `agents/s11_error_recovery.py`
  - 已核对 `web/src/data/annotations/s11.json`
  - 已核对 `web/src/data/scenarios/s11.json`
  - 已完成首轮返工：
    - 保留正文里“截断续写 / 上下文压缩 / transport backoff”三条恢复主线
    - 修正 annotation 中过度扩写的错误分类与状态说法，改回当前 harness 真正实现的三条路径和预算边界
    - 把串章到 autonomous agents 的 scenario 改回错误恢复流程
- 已完成 `s12` 逐章审稿：
  - 已通读 `docs/zh/s12-task-system.md`
  - 已对照 `docs/en/s12-task-system.md`
  - 已核对 `agents/s12_task_system.py`
  - 已核对 `web/src/data/annotations/s12.json`
  - 已核对 `web/src/data/scenarios/s12.json`
  - 当前结论：正文、annotation、scenario 与源码主轴一致，无需额外返工
- 已完成 `s13` 逐章审稿：
  - 已通读 `docs/zh/s13-background-tasks.md`
  - 已对照 `docs/en/s13-background-tasks.md`
  - 已核对 `agents/s13_background_tasks.py`
  - 已核对 `web/src/data/annotations/s13.json`
  - 已核对 `web/src/data/scenarios/s13.json`
  - 已完成首轮返工：
    - 把 scenario 修回真实工具名 `background_run`
    - 把“后台线程直接写消息”改回“主循环在模型调用前 drain 通知队列并注入 `<background-results>`”
    - 把“完整日志直接回灌 prompt”改回“通知只带 preview，全文保留在 `.runtime-tasks/*.log`”
- 已完成 `s14` 逐章审稿：
  - 已通读 `docs/zh/s14-cron-scheduler.md`
  - 已对照 `docs/en/s14-cron-scheduler.md`
  - 已核对 `agents/s14_cron_scheduler.py`
  - 已核对 `web/src/data/annotations/s14.json`
  - 已核对 `web/src/data/scenarios/s14.json`
  - 已完成首轮返工：
    - 把正文里的 `schedule_create`、`created_at`、`last_fired_at` 等旧说法改回当前实现的 `cron_create`、`createdAt`、`last_fired`
    - 把 annotation 从“命令与 next_run 计算”改回“future intent / durable vs session-only / 触发后重新回到主循环”
    - 把 scenario 改回真实工具 `cron_create`、durable record、scheduled prompt 注入路径
- 已完成本轮批量验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成 `s15` 逐章审稿：
  - 已通读 `docs/zh/s15-agent-teams.md`
  - 已对照 `docs/en/s15-agent-teams.md`
  - 已核对 `agents/s15_agent_teams.py`
  - 已核对 `web/src/data/annotations/s15.json`
  - 已核对 `web/src/data/scenarios/s15.json`
  - 已完成首轮返工：
    - 把 annotation 从“单次 prompt 外的抽象持久化”收回到真实的 teammate 身份、working / idle 生命周期和 `.team/config.json`
    - 把 scenario 的旧工具名 / 旧目录名改回 `spawn_teammate`、`send_message`、`.team/inbox/*.jsonl`
    - 把 lead inbox 注入路径和“队友不会因一次工作就消失”的主轴补齐
- 已完成 `s16` 逐章审稿：
  - 已通读 `docs/zh/s16-team-protocols.md`
  - 已对照 `docs/en/s16-team-protocols.md`
  - 已核对 `agents/s16_team_protocols.py`
  - 已核对 `web/src/data/annotations/s16.json`
  - 已核对 `web/src/data/scenarios/s16.json`
  - 已完成首轮返工：
    - 把 annotation 里的协议层描述收回到真实的 `request_id + RequestStore + inbox envelope` 结构
    - 把 scenario 的旧 `protocol_bus / .protocols` 命名改回当前实现的 `shutdown_request`、`shutdown_response`、`plan_approval`、`.team/requests/*.json`
    - 把“普通消息”和“协议请求”分层重新讲清
- 已完成 `s17` 逐章审稿：
  - 已通读 `docs/zh/s17-autonomous-agents.md`
  - 已对照 `docs/en/s17-autonomous-agents.md`
  - 已核对 `agents/s17_autonomous_agents.py`
  - 已核对 `web/src/data/annotations/s17.json`
  - 已核对 `web/src/data/scenarios/s17.json`
  - 已完成首轮返工：
    - 把 annotation 里的“compare-and-swap / 阈值触发身份重注入”改回当前实现的“共享锁 claim + 恢复前插入身份块”
    - 把 scenario 的旧 `task_claim / teammate_shutdown` 命名改回 `claim_task` 与 idle 超时后的内部状态切换
    - 把自治主轴收回到“邮箱 + claimable task 轮询、auto/manual claim source、idle timeout shutdown”
- 已完成 `s18` 逐章审稿：
  - 已通读 `docs/zh/s18-worktree-task-isolation.md`
  - 已对照 `docs/en/s18-worktree-task-isolation.md`
  - 已核对 `agents/s18_worktree_task_isolation.py`
  - 已核对 `web/src/data/annotations/s18.json`
  - 已核对 `web/src/data/scenarios/s18.json`
  - 已完成首轮返工：
    - 把 scenario 的旧 `worktree_manager / task_update(worktree=...)` 叙事改回当前实现的 `worktree_create`、自动绑定、`worktree_enter`、统一 `worktree_closeout`
    - 把“任务记录”和“车道记录”双向回写的路径重新讲清
- 已完成 `s19` 逐章审稿：
  - 已通读 `docs/zh/s19-mcp-plugin.md`
  - 已对照 `docs/en/s19-mcp-plugin.md`
  - 已核对 `agents/s19_mcp_plugin.py`
  - 已核对 `web/src/data/annotations/s19.json`
  - 已核对 `web/src/data/scenarios/s19.json`
  - 已完成首轮返工：
    - 把 annotation 的第三条主轴改回“外部能力也必须经过同一条 permission gate”
    - 把 scenario 的旧 `plugin_install / mcp_server_start` 叙事改回当前实现的“启动时 plugin scan、连接 MCPClient、统一 tool pool、permission gate、标准化 tool_result”
- 已复核桥接文档：
  - `docs/zh/s19a-mcp-capability-layers.md`
  - `docs/zh/team-task-lane-model.md`
  - 当前判断：主轴和章节边界基本成立，暂未发现需要立刻返工的硬错
- 已完成 `s15-s19` 本轮批量验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成全站一致性收口首轮：
  - 调整 `web/src/i18n/messages/zh.json` 中首页与入口导读的高频口语化表述
  - 调整 `web/src/lib/version-content.ts`、`web/src/lib/bridge-docs.ts` 中仍偏口语的高可见短文案
  - 调整 `docs/zh/s00-architecture-overview.md`、`docs/zh/s00c-query-transition-model.md`、`docs/zh/s00d-chapter-order-rationale.md`、`docs/zh/s00f-code-reading-order.md` 的残余口语化表达
  - 当前开始第二轮收口：继续通读支撑文档、导读层和状态文件本身，确认是否还能继续压缩语气漂移
  - 调整 `web/src/lib/version-content.ts` 中 `s02` / `s08` 的章节洞察文案
  - 调整 `web/src/lib/bridge-docs.ts` 中总览与代码阅读引导的短文案
  - 调整 `docs/zh/s00-architecture-overview.md`
  - 调整 `docs/zh/s00f-code-reading-order.md`
  - 调整 `docs/zh/s00d-chapter-order-rationale.md`
  - 调整 `docs/zh/s00c-query-transition-model.md`
- 已完成最新一轮验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成第二轮一致性收口中的本轮修订：
  - 调整 `web/src/lib/stage-checkpoints.ts`
  - 调整 `web/src/lib/chapter-guides.ts`
  - 调整 `web/src/lib/bridge-docs.ts`
  - 调整 `web/src/lib/version-content.ts`
  - 调整 `docs/zh/s13a-runtime-task-model.md`
  - 调整 `docs/zh/s16-team-protocols.md`
  - 调整 `docs/zh/s19-mcp-plugin.md`
  - 调整 `docs/zh/s00d-chapter-order-rationale.md`
  - 调整 `docs/zh/s00e-reference-module-map.md`
  - 同步修正状态文件中过时的焦点与问题描述
- 已完成第二轮一致性收口后的再次验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成本轮 annotation 可见文本收口：
  - 调整 `web/src/data/annotations/s15.json`
  - 调整 `web/src/data/annotations/s16.json`
  - 调整 `web/src/data/annotations/s17.json`
  - 调整 `web/src/data/annotations/s18.json`
  - 调整 `web/src/data/annotations/s19.json`
  - 修正内容包括：
    - 中文短文案里仍然偏口语的句子
    - `ja` 中仍明显不自然、会影响验收可信度的表述
- 已完成本轮 annotation 收口后的再次验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成 `s13-s14` annotation 可见文本补修：
  - 调整 `web/src/data/annotations/s13.json`
  - 调整 `web/src/data/annotations/s14.json`
  - 修正内容包括：
    - 中文里仍夹着英文术语、会拉低收尾质感的短句
    - `ja` 里仍明显不顺的标题与描述
- 已完成 `s13-s14` annotation 补修后的再次验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过
- 已完成桥接摘要层的本轮补修：
  - 调整 `web/src/lib/bridge-docs.ts`
  - 调整 `docs/zh/s19a-mcp-capability-layers.md`
  - 修正内容包括：
    - 中文摘要里仍不够顺的收尾表达
    - `ja` 里最显眼的混搭式摘要表述
- 已完成桥接摘要层补修后的再次验证：
  - `cd web && npm run extract`
  - `cd web && npm run build`
  - 结果：通过

## 下一步动作

1. 继续做最后一轮整体通读确认，重点检查高可见收尾页、桥接页和状态文件本身是否还存在会拉低 10 分结论的残余问题
2. 如果最后一轮整体通读没有再发现高优先级问题，再决定是否把当前总状态改成“达到 10 分标准”

## 最新验证结果

- 当前这轮验证：
  - `cd web && npm run extract`：通过
  - `cd web && npm run build`：通过
- 当前结论：
  - 正式消费路径修复已确认存在
  - `s00` 批次已完成首轮 10 分返工与验证
  - `s01-s19` 已完成首轮逐章审稿
  - `s01-s19` 已通过当前节奏下的批量 `extract/build` 验证
  - 全站高可见入口文案已完成一轮一致性收口，并重新通过 `extract/build`
  - 第二轮一致性收口中的最新改动也已重新通过 `extract/build`
  - `s15-s19` annotation 可见文本的最新收口也已重新通过 `extract/build`
  - `s13-s14` annotation 的最新补修也已重新通过 `extract/build`
  - 桥接摘要层的最新补修也已重新通过 `extract/build`
  - 全站中文 10 分验收尚未通过
  - 当前状态文件已具备中断后恢复能力，后续每次阶段推进都要继续更新
