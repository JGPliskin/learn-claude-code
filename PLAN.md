# 中文内容重写 10 分标准执行与验收手册

## Summary
这是一份可以直接交给下一位 AI 或新手执行者的单份手册。它合并了：

- 原有 `ZH_CONTENT_REWRITE_WORKFLOW.md` 的执行流程
- 本轮严格验收报告里的关键发现
- 明确的返工顺序
- 可操作的验收标准
- `ZH_CONTENT_REWRITE_STATUS.md` 的更新规则

这份手册的目标不是“把中文润色一下”，而是按 10 分标准完成中文收尾：**语义正确、术语稳定、前端同步、正式消费路径已生效、状态文件说真话、验证通过。**

---

## 1. 任务目标

本任务用于修复本仓库 `docs/zh` 与 `web` 中文内容，要求同时满足：

- 保留原教学意图和章节边界
- 保留术语、字段名、类名、函数名、工具名、文件名
- 去掉明显 AI 腔、机械教学腔、广告腔
- 修复被改偏的中文
- 确保文档页、前端导读、annotations、simulator、生成数据互相不打架
- 确保状态文件只写已验证事实，不虚报“完成”

---

## 2. 什么叫 10 分完成

只有同时满足下面 6 条，才允许写“已完成”：

1. 中文语义正确
2. 术语稳定，没有乱译短标题和保护词
3. 对应前端中文层已同步
4. `annotations/scenarios` 等资产已经被正式消费，不只是文件存在
5. `npm run extract` 和 `npm run build` 通过
6. `ZH_CONTENT_REWRITE_STATUS.md` 与真实代码状态一致

### 质量评分标准

- `10/10`
  - 语义准确
  - 术语稳定
  - 文风统一
  - 前端同义同步
  - 正式消费路径已生效
  - 状态文件真实
  - 构建验证通过

- `8/10`
  - 基本正确且可上线
  - 偶有轻微表达不顺
  - 无章节偏义
  - 无接线缺失
  - 状态文件可信

- `6/10`
  - 能读懂
  - 但存在明显口语漂移、短文案失稳、局部表述粗糙
  - 或虽然文件写了，但还没完全同步相关前端层

- `不合格`
  - 章节边界错位
  - `annotation/scenario` 概念偏义
  - 文件存在但 UI 仍走 generic 分支
  - 状态文件虚报完成
  - 关键术语被擅自替换

### 硬规则

- 能 build 不等于完成
- 文件已创建不等于资产已生效
- 抽查良好不等于整批完成
- 状态文件不能先于事实完成

---

## 3. 适用范围

本任务覆盖三层内容：

### 文档正文
- `docs/zh/*.md`

### 前端人工维护中文
- `web/src/i18n/messages/zh.json`
- `web/src/lib/version-content.ts`
- `web/src/lib/chapter-guides.ts`
- `web/src/lib/stage-checkpoints.ts`
- `web/src/lib/bridge-docs.ts`
- `web/src/data/annotations/*.json`
- `web/src/data/scenarios/*.json`
- `web/src/data/architecture-blueprints.ts`
- `web` 中直接写死中文的 `*.ts` / `*.tsx`

### 派生文件
- `web/src/data/generated/docs.json`
- `web/src/data/generated/versions.json`

注意：
- 派生文件不手改，必须由命令生成
- 任何“章节完成”都默认包含正文、前端层、状态文件更新和验证

---

## 4. 术语保护规则

以下内容默认视为保护词，除非源码和上下文非常明确，否则不改：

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
- 不要为了“更像中文”把短标题改得失去教学锚点
- UI 层也要保持和正文、源码锚点一致

### 已知高风险术语错位

- `s13` 讲的是 `runtime task / execution slot`，不是 `s12` 的 `durable task board`
- `s15` 讲的是 persistent teammate，不是 `s04` 的 one-shot subagent
- `s18` 讲的是 worktree lane / execution isolation，不是 task system 本身
- `s19` 讲 capability routing，不只是“接外部工具”

---

## 5. 当前仓库已知阻断问题

接手时先默认下面这些问题存在，除非你亲自验证已经关闭：

1. `ZH_CONTENT_REWRITE_STATUS.md` 曾虚报“已完成”
2. `s13` annotation 主轴曾写偏成 durable task
3. `s13-s19` 的 annotations/scenarios 曾只补文件，未接正式消费路径
4. `ja` 文本曾出现韩文混入和串语污染
5. 前端短文案曾过度口语化，不够像稳定教材/UI 文案

### 接手前必须承认的事实

如果你还没检查下面这些文件，就不能写“已完成”：

- `web/src/lib/session-assets.ts`
- `web/src/components/architecture/design-decisions.tsx`
- `web/src/components/simulator/agent-loop-simulator.tsx`
- `ZH_CONTENT_REWRITE_STATUS.md`

---

## 6. 严格执行流程

### 步骤 1：确定本批次范围

默认按“每批 1 个章节主题面”推进。

一个完整章节批次至少包括：

- 一个 `docs/zh/sXX*.md`
- `web/src/lib/version-content.ts` 对应条目
- `web/src/lib/chapter-guides.ts` 对应条目
- `web/src/data/annotations/sXX.json`
- `web/src/data/scenarios/sXX.json`
- 相关 `architecture-blueprints.ts` / `stage-checkpoints.ts` / `bridge-docs.ts` / `zh.json` 中文

禁止只改正文就宣布章节完成。

---

### 步骤 2：先核对语义，再动笔

对单个章节必须按下面顺序核对：

1. 阅读当前中文正文
2. 对照 `upstream/main:docs/zh/...`
3. 对照 `docs/en/...`
4. 对照 `agents/sXX_*.py`
5. 对照前端章节导读、annotation、scenario

核对后，必须先得出这 3 个判断：

- 哪些地方只是 AI 腔重
- 哪些地方已经偏义
- 哪些地方是资产错位，不是润色问题

如果还没做出这 3 个判断，不准开始改写。

---

### 步骤 3：改写正文

正文改写只做两类：

1. 去 AI 味
2. 修语义

允许做的事：

- 去套话
- 去空转连接词
- 去机械教学腔
- 去广告腔
- 把句子收短
- 把偏义拉回源码边界

不允许做的事：

- 擅自更换章节核心概念
- 擅自改短标题里的术语
- 引入正文没有的新概念
- 把一个章节写成另一个章节
- 把“润色”做成“另写一篇”

正文风格目标：

- 像人在带读代码
- 稳定
- 清楚
- 有教学感
- 但不口号化、不卖弄、不聊天腔过重

---

### 步骤 4：同步前端对应层

正文改完后，必须马上同步前端。

优先同步：

- `version-content.ts`
- `chapter-guides.ts`
- `annotations/sXX.json`
- `scenarios/sXX.json`
- `architecture-blueprints.ts`

视情况再同步：

- `zh.json`
- `stage-checkpoints.ts`
- `bridge-docs.ts`

同步原则：

- 前端导读层必须和正文同义
- annotation 要比正文更短
- scenario 要体现章节机制主轴
- 不能把后面章节内容提前挂到当前章节
- UI 短文案必须比正文更稳，不能更随便

---

### 步骤 5：检查正式消费路径

这是本手册新增的硬性步骤。

如果你改了或新建了 `annotations/*.json` 或 `scenarios/*.json`，必须继续检查它们有没有真正被页面消费。

必须检查的文件：

- `web/src/lib/session-assets.ts`
- `web/src/components/architecture/design-decisions.tsx`
- `web/src/components/simulator/agent-loop-simulator.tsx`

判定规则：

- 文件存在，但组件仍走 generic 分支 = 未完成
- 状态文件写完成，但 `session-assets.ts` 仍把该版本标成 generic = 未完成
- `design-decisions.tsx` 没 import 对应 JSON = annotation 未完成
- `agent-loop-simulator.tsx` 没把对应版本加入 `scenarioModules` = scenario 未完成

### 对 `annotations` 的检查方法

必须确认：

- 目标版本 JSON 已 import 到 `design-decisions.tsx`
- 已加入 `ANNOTATIONS` 映射
- `session-assets.ts` 不再把它归到 generic annotation 分支
- 页面访问该版本时，不再命中 `GENERIC_ANNOTATIONS`

### 对 `scenarios` 的检查方法

必须确认：

- 目标版本 JSON 已加入 `scenarioModules`
- `session-assets.ts` 不再把它归到 generic scenario 分支
- 模拟器访问该版本时，不再命中 `buildGenericScenario()`

---

### 步骤 6：语言质量复查

改完后必须再做一轮语言层复查。

检查分 3 层：

#### 正文
要求：
- 稳定
- 清楚
- 教学型
- 不要太像聊天记录

#### UI / 导读 / checkpoint / bridge-docs
要求：
- 更短
- 更稳
- 更像长期可用的站点文案
- 不要抖机灵

#### annotation / scenario
要求：
- 更短
- 机制主轴更清楚
- 不得偷换概念

### 默认高风险口语化表达

下面这些词默认视为高风险表达，除非上下文极其自然，否则优先回退成更稳的中文：

- `乱点`
- `打架`
- `几坨`
- `还值钱`
- `干脆结束`
- `真要`
- `放行了谁`
- `插进`

说明：
- 这些词不是绝对不能出现
- 但出现在教材正文、UI 导读、annotation 时，通常会拉低质量分

---

### 步骤 7：多语言污染检查

虽然本任务主目标是中文，但只要你动了 `annotations/*.json` 或 `scenarios/*.json`，就必须扫一遍 `ja` 是否损坏。

最低要求：

- 不混韩文
- 不混中文整句
- 不留明显乱码
- 不留一眼假的夹生直译

最低标准不是“完美日文”，而是“不能让用户一眼看出坏掉了”。

高风险例子：

- 韩文字符混入
- 中文句子直接留在 `ja`
- 像“教养系统”“検査容易”这种明显夹生表达

---

### 步骤 8：同步派生文件

必须运行：

```bash
cd web
npm run extract
```

说明：

- 只改源文件
- 不手改 `generated/docs.json`
- 不手改 `generated/versions.json`
- 必须看生成 diff 是否与源改动一致

---

### 步骤 9：验证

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

说明：

- `build` 通过是必要条件，不是充分条件
- 如果 smoke 整站性 `navigation-failed`，记录为环境问题
- 不要把环境性 smoke 失败直接写成文案失败
- 也不要把 `build` 通过直接写成“全部完成”

---

### 步骤 10：最后更新状态文件

状态文件必须最后写。

只有同时满足下面 4 条，才允许在 `ZH_CONTENT_REWRITE_STATUS.md` 顶部写“已完成”：

1. `s13` 这类已知偏义问题已修正
2. `s13-s19` annotations 已正式接线
3. `s13-s19` scenarios 已正式接线
4. `extract/build` 复验通过

否则只能写：

- `进行中`
- `部分完成`
- `待继续`

禁止写的句子：

- `全部任务已完成`
- `质量检查完成`
- `整体质量良好`
- `已全部收尾`

除非你已经逐项验证并关闭所有阻断项。

---

## 7. 严格验收清单

执行者提交前，必须逐项确认：

- 我核对了 `upstream/main` 中文
- 我核对了英文页
- 我核对了对应源码
- 我同步了前端导读层
- 我同步了 `annotations`
- 我同步了 `scenarios`
- 我检查了正式消费路径，不再走 generic
- 我运行了 `npm run extract`
- 我运行了 `npm run build`
- 我更新了 `ZH_CONTENT_REWRITE_STATUS.md`
- 我没有在状态文件里写超出事实的完成结论

规则：

- 任一项为否，该批次不得标记为完成

---

## 8. 已踩过的坑

### 坑 1：`s12` 章节资产发生过错位
- `s12` 正文讲任务系统
- 但 `annotations/scenarios` 曾被写成 worktree / lane / closeout

经验：
- 不要只改正文
- annotation/scenario 也必须一起审
- 看到 `s12` 在讲 `worktree`，先怀疑资产错位

### 坑 2：`web` 里的中文不只在 `zh.json`
中文还散落在：

- `chapter-guides.ts`
- `version-content.ts`
- `stage-checkpoints.ts`
- `bridge-docs.ts`
- `annotations/*.json`
- `scenarios/*.json`
- `architecture-blueprints.ts`
- 架构组件、可视化组件、模拟器内置文案

### 坑 3：生成文件会覆盖展示结果
经验：

- 先改源
- 再 `npm run extract`
- 最后看生成 diff

### 坑 4：browser smoke 在当前环境里不可靠
经验：

- 整站性 `navigation-failed` 更像环境问题
- 先看是否局部页面失败

### 坑 5：不要把“润色”做成“意译重写”
经验：

- 优先修句子，不优先换结构
- 优先压缩空话，不优先新增观点
- 没有源码依据时，不要擅自替换短标题和术语

### 坑 6：文件创建了，但 UI 仍走 generic 分支
这是本轮最重要的新坑。

经验：

- `annotations/scenarios` 新建文件不等于完成
- 必须继续检查 `session-assets.ts`
- 必须继续检查 `design-decisions.tsx`
- 必须继续检查 `agent-loop-simulator.tsx`

### 坑 7：状态文件最容易先于事实完成
经验：

- 状态文件必须最后写
- 只能写已验证事实
- 不允许先写“已完成”再补代码

### 坑 8：相邻章节边界最容易串
高风险边界：

- `s12 durable task` vs `s13 runtime task`
- `s04 one-shot subagent` vs `s15 persistent teammate`
- `s18 worktree lane` vs `s12 task board`

### 坑 9：短文案比正文更容易失稳
经验：

- `zh.json`
- `chapter-guides.ts`
- `stage-checkpoints.ts`
- `bridge-docs.ts`

这些地方必须比正文更稳，不要写成聊天口吻。

---

## 9. 推荐命令清单

### 看当前变更

```bash
git status --short
git diff --stat -- docs/zh web/src
```

### 看当前中文

```bash
sed -n '1,240p' docs/zh/s12-task-system.md
```

### 看远端中文

```bash
git show upstream/main:docs/zh/s12-task-system.md | sed -n '1,240p'
```

### 看英文对照

```bash
sed -n '1,220p' docs/en/s12-task-system.md
```

### 搜章节相关前端内容

```bash
rg -n 's12|task system|TaskRecord|blockedBy|blocks' web/src -g '!web/src/data/generated/**'
```

### 检查正式消费路径

```bash
rg -n 'isGenericAnnotationVersion|GENERIC_ANNOTATION_VERSIONS' web/src
rg -n 'isGenericScenarioVersion|GENERIC_SCENARIO_VERSIONS' web/src
rg -n 'scenarioModules' web/src/components/simulator/agent-loop-simulator.tsx
rg -n 'import s1[3-9]Annotations|import s1[3-9].*annotations' web/src/components/architecture/design-decisions.tsx
```

### 检查高风险口语词

```bash
rg -n '乱点|打架|几坨|还值钱|干脆结束|插进|真要|放行了谁' docs/zh web/src -g '!web/src/data/generated/**'
```

### 检查多语言污染

```bash
rg -n '[가-힣]' web/src/data/annotations web/src/data/scenarios
```

### 同步派生文件

```bash
cd web
npm run extract
```

### 构建验证

```bash
cd web
npm run build
```

---

## 10. 状态文件写法规范

`ZH_CONTENT_REWRITE_STATUS.md` 固定包含 5 块：

1. 当前状态
2. 已验证完成
3. 已发现问题
4. 未完成
5. 最新批次记录

禁止：

- 把“已写文件”写成“已生效”
- 把“build 通过”写成“全部完成”
- 把“抽查良好”写成“整体质量良好”

接手人第一步：

- 先看状态文件前 20 行
- 再对照当前代码状态
- 如果不一致，先修状态文件，再继续改内容

---

## 11. 当前返工优先顺序

按下面顺序做，不要自己改顺序：

1. 先修 `ZH_CONTENT_REWRITE_STATUS.md`，让它说真话
2. 修 `s13` annotation 主轴
3. 把 `s13-s19` annotations 接进正式消费路径
4. 把 `s13-s19` scenarios 接进正式消费路径
5. 校对新建 scenarios 的章节主轴
6. 二次清理 `ja` 残余夹生表达
7. 重新 `extract/build`
8. 最后再把状态文件改成“已完成”或“部分完成”

---

## 12. 交接要求

接手人开始前，必须同时查看：

- 本文件：`ZH_CONTENT_REWRITE_WORKFLOW.md`
- 状态文件：`ZH_CONTENT_REWRITE_STATUS.md`

接手人交付前，必须保证：

- 代码状态和状态文件一致
- 章节正文和前端文案一致
- 资产文件和正式消费路径一致
- 验证结果和状态结论一致

任何一项不一致，都不准写“完成”。

