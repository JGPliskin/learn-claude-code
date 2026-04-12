# 中文内容校对与去 AI 味工作流

## 这份文档是干什么的

这份文档用于指导后续接手的人，继续完成本仓库 `docs/zh` 与 `web` 中文内容的校对、去 AI 味、语义修复和前端同步。

目标不是“润色得更像营销文案”，而是：

- 保留原义和教学边界
- 保留术语、代码标识符、结构和页面稳定性
- 修掉 AI 腔、机械教学腔和已被改偏的中文
- 确保文档页、前端导读、注释、模拟器和生成数据互相不打架

## 适用范围

本任务覆盖三层内容：

1. 文档正文
   - `docs/zh/*.md`

2. 前端人工维护中文
   - `web/src/i18n/messages/zh.json`
   - `web/src/lib/version-content.ts`
   - `web/src/lib/chapter-guides.ts`
   - `web/src/lib/stage-checkpoints.ts`
   - `web/src/lib/bridge-docs.ts`
   - `web/src/data/annotations/*.json`
   - `web/src/data/architecture-blueprints.ts`
   - `web` 中直接写死中文的 `*.ts` / `*.tsx`

3. 派生文件
   - `web/src/data/generated/docs.json`
   - `web/src/data/generated/versions.json`

注意：派生文件不是手工真源，必须通过生成命令同步。

## 核心原则

### 1. 中文原义优先，不拿英文硬压中文

- 中文正文是第一语义源。
- `upstream/main` 上的中文，用来判断“原教学意图”和“是否被改崩”。
- 英文只用来校对主轴，不用它来裁掉中文已有信息。
- 如果中文比英文讲得更完整，只要没偏义，就保留。

### 2. 术语保护，不自作聪明乱译

以下内容默认视为保护词：

- `agent`
- `prompt hook`
- `worktree`
- `tool_result`
- `TodoWrite`
- `TaskRecord`
- `blockedBy`
- `blocks`
- `ready`
- `runtime task`
- `durable task`
- 各种字段名、类名、函数名、工具名、文件名

规则：

- 保护词优先保留原样
- 标题里的术语默认不改
- 除非源码和上下文都很明确，否则不要替换短标题

### 3. 只改文案，不改结构

必须保留：

- Markdown 标题层级
- blockquote
- 编号列表和普通列表
- 表格
- 代码块
- ASCII 图
- JSON key
- TS/TSX 数据 shape

可以接受：

- 行数变化
- 句子重写
- 段内重组

不能出现：

- 表格散掉
- 列表编号断掉
- 代码块类型丢失
- 文档页面文本乱飞

### 4. 当前工作区未提交改动不默认可信

本仓库里已有大量未提交更改。处理中文时，不能默认当前文件就是对的。

遇到可疑内容时，语义判定顺序固定为：

1. 当前文件上下文
2. `upstream/main` 对应中文文件
3. 对应英文文件
4. 相关源码、类型、字段、工具定义

不要盲目回滚，也不要盲目沿用当前措辞。

## 标准执行流程

### 步骤 1：确定本批次范围

默认按“每批 1 个章节主题面”推进。

一个章节批次通常包括：

- 一个 `docs/zh/sXX*.md`
- `web/src/lib/version-content.ts` 对应条目
- `web/src/lib/chapter-guides.ts` 对应条目
- `web/src/data/annotations/sXX.json`
- `web/src/data/scenarios/sXX.json`
- 该章节相关的架构说明/可视化说明文案

不建议一次跨很多章节，否则长上下文很容易把中文改偏。

### 步骤 2：先核对语义，再动笔

对单个章节先做这几步：

1. 阅读当前中文正文
2. 对照 `upstream/main:docs/zh/...`
3. 对照 `docs/en/...`
4. 对照 `agents/sXX_*.py`
5. 对照前端章节导读和注释层

输出脑内结论：

- 哪些地方只是 AI 腔重
- 哪些地方已经偏义
- 哪些地方是章节资产错位，不是润色问题

### 步骤 3：改写正文

改写策略只做两类：

1. 去 AI 味
   - 去套话
   - 去空转连接词
   - 去机械式“这一点非常重要/你要牢牢记住”
   - 去广告腔和过度包装

2. 修语义
   - 恢复被改偏的意思
   - 修正前后章边界混淆
   - 修正把不同概念写成一回事的问题

推荐风格：

- 像人在带读代码
- 句子更短一点
- 少一点重复强调
- 保留教学感，但别像模板讲义

### 步骤 4：同步前端对应层

正文改完后，马上同步对应前端层，不要留到最后。

优先同步：

- `version-content.ts`
- `chapter-guides.ts`
- `annotations/sXX.json`
- `scenarios/sXX.json`
- `architecture-blueprints.ts`
- 如有必要，再补 `zh.json`

原则：

- 前端导读层要和正文同义
- 注释层要比正文更短
- 不能引入正文没有的新概念
- 不能把后面章节的内容提前挂到当前章节

### 步骤 5：同步派生文件

必须运行：

```bash
cd web
npm run extract
```

这会更新：

- `web/src/data/generated/docs.json`
- `web/src/data/generated/versions.json`

不要手工维护这两个文件。

### 步骤 6：验证

最少要跑：

```bash
cd web
npm run build
```

如果环境允许，再跑：

```bash
cd web
npm run test:browser:smoke
```

## 已踩过的坑

### 坑 1：`s12` 章节资产发生了错位

已经确认过一次真实错位：

- `docs/zh/s12-task-system.md` 讲的是任务系统
- 但 `web/src/data/annotations/s12.json` 和 `web/src/data/scenarios/s12.json` 曾经写成了 worktree / lane / closeout 相关内容

这不是“文风不统一”，而是“章节内容挂错了”。

经验：

- 不要只改正文
- 前端的 `annotations/scenarios/overview` 也必须一起审
- 如果看到 `s12` 在讲 `worktree`，先怀疑资产错位

### 坑 2：`web` 里的中文不只在 `zh.json`

一开始容易误以为前端中文只在：

- `web/src/i18n/messages/zh.json`

实际上中文还散落在：

- `chapter-guides.ts`
- `version-content.ts`
- `stage-checkpoints.ts`
- `bridge-docs.ts`
- `annotations/*.json`
- `architecture-blueprints.ts`
- 架构组件、可视化组件、模拟器内置文案

经验：

- 任何章节改写都要同时搜索 `web/src` 里的中文和章节号
- 不能只盯一个 JSON

### 坑 3：生成文件会覆盖展示结果

`web/src/data/generated/docs.json` 和 `versions.json` 会被 `npm run extract` 重建。

经验：

- 先改源
- 再运行 `npm run extract`
- 最后看生成 diff

### 坑 4：browser smoke 在当前环境里不可靠

已遇到问题：

- `npm run build` 通过
- `npm run test:browser:smoke` 报了大量 `navigation-failed`
- 输出里出现了 WSL / localhost 相关异常

经验：

- 当前环境下，smoke 失败不能直接推断为文案改坏
- 先看它是否是整站性失败
- 如果整站都 `navigation-failed`，更像测试环境问题

### 坑 5：不要把“润色”做成“意译重写”

中文去 AI 味很容易走偏成“写得更像另一个人”，结果把原教学边界冲掉。

经验：

- 优先修句子，不优先换结构
- 优先压缩空话，不优先新增观点
- 没有源码依据时，不要擅自替换短标题和术语

## 推荐命令清单

查看当前变更：

```bash
git status --short
git diff --stat -- docs/zh web/src
```

看某页当前中文：

```bash
sed -n '1,240p' docs/zh/s12-task-system.md
```

看远端中文原文：

```bash
git show upstream/main:docs/zh/s12-task-system.md | sed -n '1,240p'
```

看英文对照：

```bash
sed -n '1,220p' docs/en/s12-task-system.md
```

按章节搜索前端关联内容：

```bash
rg -n 's12|task system|TaskRecord|blockedBy|blocks' web/src -g '!web/src/data/generated/**'
```

同步派生文件：

```bash
cd web
npm run extract
```

构建验证：

```bash
cd web
npm run build
```

## 后续建议推进顺序

建议继续按这个顺序推进：

1. `s12` 已完成，可作为样板
2. `s01` 已完成，可作为基础章节样板
3. 继续做 `s02 -> s19`
4. 主线章节完成后，再补：
   - `glossary`
   - `data-structures`
   - `entity-map`
   - `s00*`
   - `teaching-scope`
   - `team-task-lane-model`

如果时间有限，优先做：

1. 正文主线章节
2. 对应前端章节导读层
3. `zh.json`
4. 其余桥接文档

## 交接要求

接手人继续工作时，必须同时查看：

- 本文件：`ZH_CONTENT_REWRITE_WORKFLOW.md`
- 状态文件：`ZH_CONTENT_REWRITE_STATUS.md`

工作时请把“已完成/未完成/下一步”同步更新到状态文件，不要只留在聊天记录里。
