# OpenRouter Update Playbook

这份文档现在分成两层：

1. 泛化方法：任何“拉取上游更新，但要保留本地适配层”的仓库都可以套用
2. 本仓库实例：把这个方法落到 `learn-claude-code + OpenRouter` 上

适用场景：

- 上游仓库有较大更新，需要 `pull`
- 本地对上游做了适配层、兼容层、替换层或 Provider 改造
- 仓库工作区本来就可能很脏，不能直接覆盖

最近一次按此流程执行的时间：

- 2026-04-08
- 更新后 HEAD: `5dfe67f`

## 泛化方法

### 核心原则

泛化后，这类更新问题都可以抽象成三层：

1. 上游基线层
2. 本地适配层
3. 验证层

对应的工作思路是：

1. 先把仓库更新到新的上游基线
2. 再把本地适配层重新挂到新的基线上
3. 最后用验证层确认适配没有丢

最重要的一句是：

“保留逻辑，不强保留旧文本。”

也就是说，不要执着于把旧文件原样合并回来，而是要识别：

- 哪些是必须存活的行为
- 哪些只是旧版本文件里的具体写法

### 统一抽象模板

以后处理类似问题时，先回答下面 4 个问题：

1. 上游真正要更新的是什么
2. 本地真正要保留的是什么
3. 这些保留项附着在哪些“接缝文件”上
4. 更新后怎么快速验证这些接缝没有断

这里的“接缝文件”通常是：

- 兼容层
- 配置层
- 初始化入口
- 依赖声明
- 文档示例

### 通用流程

#### Step A. 先识别“不可丢行为”

先不要急着 `pull`，先找出本地到底在保什么。

常见保留对象：

- 特定 Provider 适配
- 本地代理/网关适配
- 自定义 SDK 包装层
- 特定默认模型
- 环境变量命名约定
- 初始化入口改造

这一步的产物应该是：

- 一个“必须保留行为”清单
- 一个“这些行为对应哪些文件”的清单

#### Step B. 对当前工作区做快照

目标不是马上合并，而是保证可以回退。

推荐动作：

```bash
git status --short --branch
git stash push -u -m "pre-pull-YYYY-MM-DD-adapter-preserve"
```

#### Step C. 先拉上游，不带本地情绪

```bash
git fetch origin main
git pull --rebase origin main
```

这一阶段的目标只有一个：

- 先把仓库变成最新上游基线

#### Step D. 不直接依赖 `stash pop` 自动合并

如果上游改动很大，尤其有重命名、章节重排、目录迁移，直接 `stash pop` 往往会把仓库重新拖进大面积冲突。

更稳的方法是：

1. 把上游结构先接受下来
2. 再把本地适配逻辑手动补回新的接缝点

换句话说：

- 恢复的是“适配结构”
- 不是“旧文件全文”

#### Step E. 在新基线上重建适配层

这是整个方法最关键的一步。

你要在新版基线上重新确认：

- 入口文件是否还走兼容层
- 依赖是否还齐
- 环境变量是否还对
- 默认值是否还合理
- 异常类型或返回格式是否仍兼容

#### Step F. 用固定规则验证

验证最好模板化，而不是靠肉眼。

至少做三类检查：

1. 搜索规则检查
2. 语法/编译检查
3. `git status` 检查

### 通用判断规则

以后如果我帮你更新类似仓库，我会优先按下面规则判断：

1. 如果本地改动只是少量接缝逻辑，优先在新基线上重打补丁
2. 如果本地改动是完整功能分叉，先保留 stash，再分块迁移
3. 如果上游发生大规模重命名，不追旧路径，先找新接缝
4. 如果自动合并制造大面积冲突，优先恢复干净基线，再重新挂适配

### 通用命令模板

下面这组命令是通用模板，今后可复用：

```bash
git status --short --branch
git remote -v
git branch --show-current
rg -n "关键适配词1|关键适配词2|关键适配词3" .
git stash push -u -m "pre-pull-YYYY-MM-DD-adapter-preserve"
git fetch origin main
git pull --rebase origin main
```

更新后再跑：

```bash
rg -n "旧入口模式|旧环境变量模式|旧依赖模式" .
python3 -m py_compile path/to/critical/files.py
git status --short --branch
git stash list --max-count=3
```

## 本仓库实例

### 目标

每次更新时优先保证两件事：

1. 上游代码完整拉到本地
2. 本地 OpenRouter 兼容层继续可用

这里的 OpenRouter 兼容层，核心不是简单改几个环境变量，而是保持下面这套结构继续成立：

- 所有教学 agent 入口统一走 [agents/llm_client.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/llm_client.py)
- `llm_client` 内部用 OpenAI SDK 对 OpenRouter 做 Anthropic 风格兼容
- agent 文件默认优先读 `OPENROUTER_BASE_URL` / `OPENROUTER_API_KEY`
- `MODEL_ID` 有一个 OpenRouter 友好的默认值

## 这次保留的关键改动

### 1. 兼容层文件

核心文件：

- [agents/llm_client.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/llm_client.py)

职责：

- 暴露 `Anthropic` 兼容类
- 暴露 `APIError`
- 内部实际用 `openai.OpenAI`
- 优先读取：
  - `OPENROUTER_BASE_URL`
  - `OPENROUTER_API_KEY`
- 向后兼容：
  - `ANTHROPIC_BASE_URL`
  - `ANTHROPIC_API_KEY`

### 2. agent 入口统一改造

以下文件都应继续满足这两个条件：

1. `from llm_client import Anthropic`
2. `client = Anthropic()`

并且：

- `MODEL = os.getenv("MODEL_ID", "nvidia/nemotron-3-super-120b-a12b:free")`

本次实际处理文件：

- [agents/s01_agent_loop.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s01_agent_loop.py)
- [agents/s02_tool_use.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s02_tool_use.py)
- [agents/s03_todo_write.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s03_todo_write.py)
- [agents/s04_subagent.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s04_subagent.py)
- [agents/s05_skill_loading.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s05_skill_loading.py)
- [agents/s06_context_compact.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s06_context_compact.py)
- [agents/s07_permission_system.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s07_permission_system.py)
- [agents/s08_hook_system.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s08_hook_system.py)
- [agents/s09_memory_system.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s09_memory_system.py)
- [agents/s10_system_prompt.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s10_system_prompt.py)
- [agents/s11_error_recovery.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s11_error_recovery.py)
- [agents/s12_task_system.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s12_task_system.py)
- [agents/s13_background_tasks.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s13_background_tasks.py)
- [agents/s14_cron_scheduler.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s14_cron_scheduler.py)
- [agents/s15_agent_teams.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s15_agent_teams.py)
- [agents/s16_team_protocols.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s16_team_protocols.py)
- [agents/s17_autonomous_agents.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s17_autonomous_agents.py)
- [agents/s18_worktree_task_isolation.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s18_worktree_task_isolation.py)
- [agents/s19_mcp_plugin.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s19_mcp_plugin.py)
- [agents/s_full.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/s_full.py)

### 3. 环境变量示例

文件：

- [\.env.example](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/.env.example)

需要保留：

- `OPENROUTER_API_KEY`
- `OPENROUTER_BASE_URL`
- OpenRouter 适配的 `MODEL_ID` 示例

### 4. 依赖

文件：

- [requirements.txt](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/requirements.txt)

需要确保包含：

- `openai>=1.0.0`

## 本仓库推荐更新流程

### Step 1. 先看本地状态

先确认：

- 当前分支
- 是否落后上游
- 工作区是否很脏
- 哪些文件里有 `OPENROUTER`

常用命令：

```bash
git status --short --branch
git remote -v
git branch --show-current
rg -n "OPENROUTER|OpenRouter|openrouter" .
```

### Step 2. 不要直接硬拉

如果工作区很脏，不要直接：

```bash
git pull
```

也不要直接做破坏性操作：

```bash
git reset --hard
git checkout -- .
```

推荐先完整备份当前工作区：

```bash
git stash push -u -m "pre-pull-YYYY-MM-DD-openrouter-preserve"
```

### Step 3. 先拉上游最新版

```bash
git fetch origin main
git pull --rebase origin main
```

### Step 4. 恢复本地改动时，不要迷信自动合并

如果直接：

```bash
git stash pop
```

在这种章节重排很大的仓库里，往往会产生大面积冲突。

处理原则：

1. 先保证仓库回到“可编辑、非冲突”状态
2. 文档、README、前端大冲突优先以最新上游为准
3. OpenRouter 适配不要从旧冲突里硬抠，直接在新版文件上重新补

也就是说，真正要保留的是“适配逻辑”，不是旧文件的整块文本。

## 本仓库里最稳的保留方式

### 方法核心

不是把旧文件强行合并回去，而是：

1. 先接受新版上游文件结构
2. 再把 OpenRouter 兼容层重新打到新版文件上

### 重点检查模式

更新后可以用下面的搜索快速发现哪里还没切回来：

```bash
rg -n '^from anthropic import|ANTHROPIC_BASE_URL|os\.environ\["MODEL_ID"\]' agents/*.py
```

目标是最终只允许兼容层内部保留少量 `ANTHROPIC_*` 兼容逻辑，不应再有 agent 入口直接硬连官方 `anthropic` 客户端。

## 本仓库这次遇到的上游重排

2026-04-08 这次更新不是普通增量，后半章节编号整体后移了。

典型变化：

- `s07_task_system.py` -> `s12_task_system.py`
- `s08_background_tasks.py` -> `s13_background_tasks.py`
- `s09_agent_teams.py` -> `s15_agent_teams.py`
- `s10_team_protocols.py` -> `s16_team_protocols.py`
- `s11_autonomous_agents.py` -> `s17_autonomous_agents.py`
- `s12_worktree_task_isolation.py` -> `s18_worktree_task_isolation.py`

并新增：

- `s07_permission_system.py`
- `s08_hook_system.py`
- `s09_memory_system.py`
- `s10_system_prompt.py`
- `s11_error_recovery.py`
- `s14_cron_scheduler.py`
- `s19_mcp_plugin.py`

所以以后更新时，不要只盯旧文件名。

## 更新后的验证

### 1. 语法检查

当前环境里优先用 `python3`：

```bash
python3 -m py_compile agents/llm_client.py agents/s01_agent_loop.py agents/s02_tool_use.py agents/s03_todo_write.py agents/s04_subagent.py agents/s05_skill_loading.py agents/s06_context_compact.py agents/s07_permission_system.py agents/s08_hook_system.py agents/s09_memory_system.py agents/s10_system_prompt.py agents/s11_error_recovery.py agents/s12_task_system.py agents/s13_background_tasks.py agents/s14_cron_scheduler.py agents/s15_agent_teams.py agents/s16_team_protocols.py agents/s17_autonomous_agents.py agents/s18_worktree_task_isolation.py agents/s19_mcp_plugin.py agents/s_full.py
```

### 2. 二次搜索确认

```bash
rg -n '^from anthropic import|ANTHROPIC_BASE_URL|os\.environ\["MODEL_ID"\]' agents/*.py
```

如果只剩 [agents/llm_client.py](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/agents/llm_client.py) 内部的兼容读取逻辑，说明入口层已经切干净了。

### 3. 看 git 状态

```bash
git status --short --branch
git stash list --max-count=3
```

建议保留更新前的 stash，直到你确认所有本地改动都已经正确回收。

## 补充经验：文档站里的 Markdown 内链不要直接信任 `.md` 相对路径

这次还额外踩到一个很典型的前端接缝问题：

- `docs/**/*.md` 里的链接写成了 `./glossary.md`、`./s12-task-system.md`
- 前端把 Markdown 渲染成 HTML 后直接输出 `<a href="./glossary.md">`
- 浏览器会按当前页面路径解析这个相对地址
- 最终跳到 `/zh/docs/s00-architecture-overview/glossary.md` 这类不存在的 URL

也就是说：

“文档内容里的相对 `.md` 链接” 和 “站点里的真实路由” 不是同一层概念。

### 遇到这种问题时，优先判断根因

先不要急着逐个改文档文件，先确认是不是渲染层没有做路由归一化。

这类站点的高频特征是：

- 文档源文件是 Markdown
- 页面路由不是直接暴露 `.md` 文件
- Markdown 被抽取到 JSON 或字符串后再渲染
- 渲染结果直接 `dangerouslySetInnerHTML` 或原样输出 HTML

本仓库里，真正的接缝点在：

- [web/src/components/docs/doc-renderer.tsx](/mnt/e/OneDrive/PY/ZYZ/project/learn-claude-code/web/src/components/docs/doc-renderer.tsx)

而不是 `docs/zh/*.md` 这些内容文件本身。

### 更稳的修法

优先在渲染层统一处理站内文档链接：

1. 从生成后的文档索引里拿到 `filename -> slug/version` 的映射
2. 识别 `href` 里指向 `.md` 的站内链接
3. 把它们改写成真实站点路由

本仓库这次采用的映射规则是：

- bridge doc: `/${locale}/docs/${slug}`
- chapter doc: `/${locale}/${version}`

这种修法比批量手改 Markdown 更稳，因为：

- 一次修复就能覆盖所有历史文档
- 后续新增文档仍然自动生效
- 不会把内容层和路由层耦死

### 以后遇到文档 404 的排查顺序

推荐固定按下面顺序查：

1. 先 `rg -n '\]\((\./|\.\./)?[^)]+\.md' docs -S` 看内容层是否大量使用 `.md` 互链
2. 再看渲染器是否只是把 Markdown 转 HTML，没有做站内链接重写
3. 再确认真实路由是什么，是 `/docs/${slug}`、`/${version}`，还是别的结构
4. 最后才决定是否需要批量改内容文件

### 这类问题的验证方式

不要只点一两个页面，最好做两层验证：

#### 1. 构建验证

```bash
cd web
npm run build
```

#### 2. 产物搜索验证

确认构建产物里不再残留原始 `.md` 链接：

```bash
rg -n 'href="\./[^"]+\.md|href="[^"]+\.md"' .next -S
```

如果没有结果，通常说明渲染层已经把站内 `.md` 链接改写干净。

### 可以沉淀成的通用规则

以后只要上游更新碰到“文档能渲染，但点击内链 404”，优先记住这一句：

“先修渲染接缝，再考虑改内容文件。”

## 补充经验：中文文案优化要按“源头 -> 首屏 -> 生成产物”来做

这次除了代码和路由接缝，还顺手做了一轮中文文案整理。这里更适合沉淀方法，不适合记流水账。

这类工作最容易踩的坑，是把它当成“全文重写”或者“逐字润色”。更稳的做法是：

1. 先确认文案源头在哪里
2. 再按用户可见优先级处理
3. 最后把生成产物和构建验证补齐

### 先找真正的文案源，不要只改渲染结果

本仓库里，中文内容大致分成四层：

1. 页面直出文案，例如 `web/src/i18n/messages/zh.json`
2. 章节导读、桥接说明、阶段提示这类“讲解型数据源”，例如 `web/src/lib/*.ts`
3. 深度注释卡片，例如 `web/src/data/annotations/*.json`
4. 长文档正文，例如 `docs/zh/*.md`

此外还有一层不能漏：

- 生成产物，例如 `web/src/data/generated/docs.json`

经验是：

- 如果只改页面渲染结果，不改内容源，后续重新提取或构建时很容易被覆盖
- 如果只改 `docs/zh/*.md`，但忘了更新生成产物，网页看到的内容仍然可能是旧文案

### 优先顺序不要平均用力

文案优化最怕“每个地方都改一点，但用户第一眼看到的地方没变好”。

更稳的顺序是：

1. 先改首页、导航、入口页、首屏说明
2. 再改章节摘要、桥接资料、导读和提示语
3. 最后再扫长文档正文

原因很简单：

- 第一眼看到的页面最影响整体观感
- 摘要、导读和提示语决定用户是否愿意继续读
- 正文篇幅最长，适合放在后面统一收口

### 文案改写时，保原意，不保原句

这类改写和适配层更新很像，核心都是一句话：

“保留信息结构，不强保留旧句子。”

实际落地时，优先保住下面这些东西：

- 原来的事实和结论
- 原来的标题层级
- 原来的段落职责
- 原来的列表、表格、代码块和交叉引用
- 原来的术语边界

可以主动改掉的，主要是这些问题：

- 直译句式
- 宣传腔
- 机器总结腔，例如反复出现“这意味着”“本质上”“需要注意的是”
- 一句话里塞太多并列概念

这轮实践里比较稳定的写法是：

- 句子短一点
- 转折直接一点
- 少下定义，多把事情讲清楚
- 保留 `Agent`、`task`、`worktree`、`hook`、`MCP` 这类已在文中站稳的术语，不强行全中文化

### 长文档不要从头到尾平均抛光

处理 `docs/zh/*.md` 时，最划算的不是逐句磨，而是优先看三个位置：

1. 开头导语
2. 每节开头的解释段
3. 承上启下的总结句

因为这些位置最容易暴露“翻译腔”和“AI 总结腔”，也是读者最容易建立第一印象的地方。

如果这三类位置写顺了，整篇文章的自然度通常会明显提升；后面的定义、表格、代码说明反而应该少动，避免把原本稳定的信息结构改散。

### 验证不要只靠肉眼

内容类修改也应该有固定验证闭环。

这次比较可靠的检查顺序是：

1. 先看 diff，确认基本都只是字符串变化，没有误碰结构和交互
2. `cd web && npm run extract`，把 `docs/zh/*.md` 同步进生成数据
3. `cd web && npm run build`，确认 Markdown、JSON、TS 渲染链路没有被文案改坏
4. 抽样检查首页、时间线页、阶段页、对比页，以及若干章节页和 bridge doc

还有两个容易漏的点：

- `npm run build` 之前如果有 `prebuild`，可能会连带刷新其他 generated 文件
- `git diff --check` 很适合补一刀，能顺手抓掉 Markdown 里不必要的尾随空格和格式问题

### 可以沉淀成的通用规则

以后只要做“只改文案、不改结构”的内容优化，优先记住这三句：

1. 先找内容源头，不要只改渲染结果
2. 先改用户第一眼看到的地方，再改深层正文
3. 改完一定要同步生成产物并重新构建

这样做，既能把文案写得更像人，也不容易把内容层、渲染层和生成链路改乱。

## 以后让我执行时，可以直接这样说

可以直接用下面这种表述：

```text
按 OPENROUTER_UPDATE_PLAYBOOK.md 的泛化方法更新上游，并保留 OpenRouter 适配。
```

或者更具体一点：

```text
先 pull 最新 main，再按 OPENROUTER_UPDATE_PLAYBOOK.md 的接缝检查规则，确认所有 agent 入口是否还在走 llm_client。
```

## 这份文档的使用原则

如果以后上游结构再次大改，优先遵循下面这条：

“保留适配逻辑，不强保留旧文件文本。”

这样最稳，也最不容易把仓库重新拉回一堆历史冲突里。

## 补充经验：全仓术语一致性审计深水区（以“XX面”纠偏为例）

在进行系统性的中文术语替换或消除“AI 生成感”时（例如将生硬直译的“控制面”、“路由面”替换为更自然的“控制层”、“主要控制逻辑”），必须注意到现代前后端分离全栈应用在文本存在形式上的复杂性。如果你发现“明明已经全局替换了，但浏览器里还是旧版本”，那么绝大部分是因为踏入了以下三大漏网雷区：

### 1. Markdown 不是唯一的文本源头

仅仅针对 `docs/zh/*.md` 进行正则表达式审计是不够的！大型项目中，有相当一部分 UI 文案、导航摘要和关卡提示，实际上是硬编码写在 TypeScript 字典或局部 JSON 文件里的。

你必须把审计范围扩大到前端代码侧。典型的隐蔽文本源包括：
- 阶段提示语与版本概要：`web/src/lib/version-content.ts`、`web/src/lib/stage-checkpoints.ts`
- 国际化文件：`web/src/i18n/messages/zh.json`
- 架构图映射：`web/src/data/architecture-blueprints.ts`

### 2. 不要手动改生成产物，必须重跑编译脚手架

比如你发现网站里的文本并没有变更，去源文件里搜发现还有一个庞大的 `docs.json` 包含了这些词。**千万不要**去手动做巨型 JSON 文件的 String Replace。

这些位于 `web/src/data/generated/*` 的大对象其实是对 Markdown 源数据的编排抽取产物。如果你已经修改了 `docs/zh/*`，那么唯一的正解是主动执行更新动作：
```bash
cd web
npm run extract
```
通过重塑生成缓存，能保证数据源与产物永远同步，避免下次跑流水线被覆盖掉。

### 3. 高效且安全的全仓文本替换方式

对于 `web/src/**/*.ts/tsx/json` 里的零散术语，如果直接 `grep` 或 `sed`，很容易因为正则表达式写飞而破坏 TSX 的大括号结构或属性名。推荐建立一个结构化的 Python 脚本专门做精准术语对齐：

```python
import os

d = 'your/frontend/src'
replacements = {
    '控制面': '主控逻辑',
    '路由面': '路由发现层'
}

# 遍历排查时，务必 exclude `generated` 或 `build` 等生成缓存目录
# 只针对安全扩展名: ('.ts', '.tsx', '.json') 进行 replace()
```
用高确定的 key-value map 集中清扫源码常量，然后配合 `npm run extract` 更新内容态的产物。这才是全仓更新特定翻译的 “王道” 流程。
