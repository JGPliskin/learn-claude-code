# s09: Memory System (记忆系统)

`s00 > s01 > s02 > s03 > s04 > s05 > s06 > s07 > s08 > [ s09 ] > s10 > s11 > s12 > s13 > s14 > s15 > s16 > s17 > s18 > s19`

> *不是把见过的一切都存起来，而是只留下下次开新会话时仍然有用的那一小撮事实。*

## 这一章要学什么

- 哪 4 类信息值得跨会话保留：`user`、`feedback`、`project`、`reference`
- 为什么 memory 不是“更长的上下文”，也不是“当前任务进度备忘录”
- 怎样把一条 memory 写成带 frontmatter 的 Markdown 文件
- memory 是如何在新 session 启动时重新装配回系统输入的

到了 `s08`，你的 agent 已经能：

- 跑工具
- 过权限闸门
- 挂 hook
- 压缩长会话

但它还是会失忆。  
新开一轮对话时，它不会记得：

- 你更偏爱 `pnpm` 还是 `npm`
- 你已经反复强调过“别乱改测试快照”
- 某个老目录不能删，不是技术原因，而是部署链路还依赖它

这就是为什么要有 memory。  
不过这章真正难的，不是“怎么把东西存盘”，而是：

**什么该存，什么坚决别存。**

## 建议联读

- 如果你还在把 memory 跟“更大的上下文窗口”混在一起，建议先回 [`s06-context-compact.md`](./s06-context-compact.md)。
- 如果读代码时把 `messages[]`、摘要文本、memory store 搅成一团，手边放一份 [`data-structures.md`](./data-structures.md) 很有帮助。
- 打算继续往 `s10` 走的话，顺手看一眼 [`s10a-message-prompt-pipeline.md`](./s10a-message-prompt-pipeline.md)。memory 的价值，最终体现在它怎么重新进入下一轮输入。

## 核心边界：memory 不是垃圾桶

最容易出事的误解就是：

> 只要看起来有用，就先存下来。

如果你真这么做，很快就会遇到两个问题：

1. memory 越存越多，最后变成没人敢碰的垃圾堆
2. agent 开始盲信旧记录，不再核对当前工作区的真实状态

所以这章要先守住一个硬标准：

**只有那些跨会话仍然成立，而且不能从当前仓库轻易重新推出来的信息，才值得进 memory。**

## 先把 4 类 memory 记住

教学版只保留 4 种最常见、也最够用的类别：

### 1. `user`

稳定的用户偏好。

例如：

- 更喜欢 `pnpm`
- 希望回答短一点
- 不喜欢没有计划就直接大改

### 2. `feedback`

用户明确纠正过、以后希望继续遵守的事。

例如：

- “不要改测试快照，除非我明确要求”
- “修改生成文件前先问我”

### 3. `project`

代码表面看不出来，但项目里长期成立的事实。

例如：

- 某个老目录还不能删，因为部署链路依赖它
- 某项设计是合规要求，不是单纯的技术偏好

### 4. `reference`

外部资源的路标。

例如：

- 事故看板地址
- 监控面板位置
- 规范文档所在链接

代码里直接把它们收成：

```python
MEMORY_TYPES = ("user", "feedback", "project", "reference")
```

## 什么绝对别往 memory 里塞

这个名单比“该存什么”还重要。

| 别存什么 | 为什么 |
|---|---|
| 目录结构、函数签名、代码组织 | 这些都能重新读仓库得到 |
| 当前任务进度 | 这是 `task` / `plan` 的事，不是 memory |
| 临时分支名、当前 PR 编号 | 很快就会过时 |
| 工具输出和中间推理 | 不是 durable fact |
| 密钥、Token、凭证 | 最基本的安全红线 |

记住一句就够了：

**代码能重新读出来的，不该靠 memory 复制一份。**

## 存储长什么样

这份教学实现故意做得很直白：

- 一条 memory 一个 Markdown 文件
- 文件头用 frontmatter 存元数据
- `.memory/` 目录里再放一个 `MEMORY.md` 当索引

目录像这样：

```text
.memory/
  MEMORY.md
  prefer_pnpm.md
  ask_before_codegen.md
  incident_dashboard.md
```

单条 memory 文件长这样：

```md
---
name: prefer_pnpm
description: User prefers pnpm over npm
type: user
---
The user explicitly prefers pnpm for package management commands.
```

frontmatter 负责告诉系统：

- 这条 memory 叫什么
- 属于哪一类
- 一句话概括是什么

正文部分才是真正要回忆的内容。

## `MEMORY.md` 是干什么的

教学版还会维护一个总索引：

```md
# Memory Index

- prefer_pnpm: User prefers pnpm over npm [user]
- ask_before_codegen: Ask before modifying generated files [feedback]
```

这个索引不是为了把所有细节再抄一遍。  
它更像一张总目录，告诉系统：

> 这里已经存了哪些长期事实。

## `save_memory` 工具怎么接进系统

这一章不是做一个“任务结束后统一抽取”的后台流程。当前 harness 的做法更直接：

- 把 `save_memory` 做成普通工具
- agent 在会话里需要时就能调用它
- 一旦写入，索引会立刻重建

最小接口就是：

- `name`
- `description`
- `type`
- `content`

代码里对应的是：

```python
def save_memory(name, description, mem_type, content):
    path = memory_dir / f"{slugify(name)}.md"
    path.write_text(render_frontmatter(...) + content)
    rebuild_index()
```

这意味着一条新 memory 不是“等任务做完再统一落地”，而是：

**在当前会话里，只要 agent 识别出一条 durable fact，就可以当场写进去。**

## memory 怎么重新进入下一轮输入

这才是这章真正有意思的地方。

`MemoryManager.load_all()` 会在 session 启动时把 `.memory/` 里的条目读进来，而 `build_system_prompt()` 会把 memory section 拼回系统输入。

更重要的是，这个教学 harness 不是只在开头拼一次 prompt。它每轮都会重建：

```python
def build_system_prompt() -> str:
    parts = [...]
    memory_section = memory_mgr.load_memory_prompt()
    if memory_section:
        parts.append(memory_section)
    parts.append(MEMORY_GUIDANCE)
    return "\n\n".join(parts)
```

也就是说：

- 旧 memory 会在 session 开始时装进来
- 当前会话里新写下的 memory，在下一轮模型调用时也能立刻看见

这和“只在任务结束后统一提取”是两回事。

## 和邻居概念怎么分

这里最容易串的是 4 个词：memory、task、plan、`CLAUDE.md`。

| 概念 | 负责什么 | 生命周期 |
|---|---|---|
| `memory` | 跨会话仍然有价值的事实 | 持久 |
| `task` | 当前正在推进的工作目标 | 单个任务 |
| `plan` | 这一轮或这一会话准备怎么做 | 单个会话 |
| `CLAUDE.md` | 长期稳定的项目级指令或规则 | 持久 |

一个很实用的判断法：

- 只对当前任务有用，干完就作废：`task / plan`
- 下次开新会话也仍然该记得：`memory`
- 这是长期站立规则：`CLAUDE.md`

## 这章最容易犯的错

### 1. 把 memory 当仓库镜像

“注册接口在 `src/users.py`” 这种信息根本不该存。  
下次需要时重新读代码就够了。

### 2. 把临时进度塞进去

“我现在改到第六个组件了”不是 memory。  
这是当下进度，不是 durable fact。

### 3. 把 memory 当绝对真理

这点尤其危险。  
更稳的规则应该是：

**memory 提供方向，当前观察提供真相。**

如果 memory 说“这个接口叫 `fetchUserInfo`”，你也还是该去看一眼仓库里现在是不是还叫这个名字。

### 4. 过早把它讲成完整知识库平台

当前教学实现已经足够讲清：

- 该存什么
- 不该存什么
- 怎么存
- 怎么重新装回 prompt

像更复杂的 consolidation、去重、裁剪，在代码里确实以 `DreamConsolidator` 的形式露了个头，但它不是这章最先该抓住的主轴。

## 一句话记住

**Memory 的核心，不是“多存一点”，而是“只存那些下次开新会话时仍然有价值、又不能轻易从当前仓库重新推出来的事实”。**
