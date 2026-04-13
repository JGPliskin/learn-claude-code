# s08: Hook System (Hook 系统)

`s00 > s01 > s02 > s03 > s04 > s05 > s06 > s07 > [ s08 ] > s09 > s10 > s11 > s12 > s13 > s14 > s15 > s16 > s17 > s18 > s19`

> *主循环不用跟着每个新需求一起膨胀；把固定时机留出来，让外部逻辑在旁边接上去。*

## 这一章要学什么

- 为什么“往主循环里继续塞 if / else”不是扩展系统的好办法
- 3 个固定生命周期事件：`SessionStart`、`PreToolUse`、`PostToolUse`
- hook 作为外部 shell 命令运行时，怎样靠退出码表达“继续 / 拦住 / 注入消息”
- 为什么 hook 可以观察、阻止、补充说明，但不能把主循环的控制权拿走

到了 `s07`，系统已经知道“工具调用不能直接执行，得先过权限闸门”。但权限系统解决的是“该不该做”，不是“想在旁边再挂点什么额外行为”。

真实环境里，你很快就会遇到这些需求：

- 每次 session 启动时记一条日志
- 每次 `bash` 执行前先跑一次额外扫描
- 每次写文件后补一条审计记录

如果这些需求都回头塞进主循环，循环很快就会被一堆特判压扁。你真正需要的是：

**在固定时机把主控逻辑打开一个口子，让外部逻辑自己接进来，但主循环本身仍然保持清楚。**

## 建议联读

- 如果你还在把 hook 想成“再往循环里塞一层 if / else”，建议先回 [`s02a-tool-control-plane.md`](./s02a-tool-control-plane.md)。
- 如果主循环、tool handler、hook 副作用开始混成一团，手边放一份 [`entity-map.md`](./entity-map.md) 会很有帮助。
- 接下来往 `s09`、`s10` 走时，这种“主循环 + 旁挂扩展”的模式还会继续出现，所以 [`s00e-reference-module-map.md`](./s00e-reference-module-map.md) 也值得顺手翻一眼。

## Hook 在这份教学代码里到底是什么

这份 harness 没把 hook 做成 Python 回调注册器，而是故意做得更朴素：

- hook 定义写在工作区根目录的 `.hooks.json`
- 每个 hook 本质上是一条外部 shell 命令
- 主循环到了固定时机，就启动一个子进程去跑这条命令
- hook 靠退出码和标准错误输出，把意见传回主系统

这很重要，因为它直接决定了这章真正的心智模型：

**Hook 不是主循环里的另一套逻辑树，而是主循环在固定路口向外发起的一次标准化调用。**

## 最小可用模型

教学版只保留 3 个最清楚的事件：

| 事件 | 什么时候触发 | 能不能拦住工具 |
|---|---|---|
| `SessionStart` | session 启动时 | 不能 |
| `PreToolUse` | 每次工具执行前 | 能 |
| `PostToolUse` | 每次工具执行后 | 不能回滚，能补注释 |

你可以把流程理解成：

```text
SessionStart
   |
   v
模型提议 tool_call
   |
   v
PreToolUse hooks
   |
   +-- 退出码 1 -> 拦住，不执行工具
   +-- 退出码 2 -> 注入一段提示，再继续
   +-- 退出码 0 -> 直接继续
   |
   v
执行工具
   |
   v
PostToolUse hooks
   |
   +-- 退出码 2 -> 给结果再补一段说明
   +-- 退出码 0 -> 正常结束
```

## `.hooks.json` 长什么样

当前实现把 hook 配置放在工作区根目录的 `.hooks.json` 里。最小结构就是：

```json
{
  "hooks": {
    "PreToolUse": [
      {"matcher": "bash", "command": "echo 'Checking bash command...' >&2; exit 0"}
    ],
    "PostToolUse": [
      {"command": "echo 'Tool finished' >&2; exit 2"}
    ],
    "SessionStart": [
      {"command": "echo 'Session started' >&2; exit 0"}
    ]
  }
}
```

这里有两个关键点：

1. `command`
   - 真正执行的外部 shell 命令
2. `matcher`
   - 可选
   - 常用在 `PreToolUse` / `PostToolUse`
   - 用来按工具名过滤，比如只对 `bash` 或 `write_file` 生效

这也解释了为什么这一章的重点不是“写一个漂亮的 Python Hook 类”，而是：

**怎样给主循环定义一组稳定的外部扩展口。**

## 退出码协议

这章最关键的协议非常简单：

| 退出码 | 代表什么 | 主循环怎么处理 |
|---|---|---|
| `0` | 正常继续 | 什么也不拦 |
| `1` | 拦住 | 不执行工具，把 stderr 当阻止原因 |
| `2` | 注入消息 | 把 stderr 当提示文字带回对话或结果里 |

这套协议的好处就在于它足够低门槛：

- 你可以用 bash 写 hook
- 也可以用 Python / Ruby / Node 写
- 只要能退出并返回状态码，就能接进这套系统

不需要先学一整套复杂 schema，先把“继续 / 阻止 / 注入”这三种最常见动作讲明白，读者就已经能自己搭出第一版系统了。

## hook 是怎么拿到上下文的

既然 hook 是外部命令，它当然不知道主循环内部变量长什么样。当前实现的办法很直接：通过环境变量把上下文传出去。

例如：

```text
HOOK_EVENT=PreToolUse
HOOK_TOOL_NAME=bash
HOOK_TOOL_INPUT={"command": "npm test"}
HOOK_TOOL_OUTPUT=...   # 只在 PostToolUse 里出现
```

这样外部脚本虽然不在 Python 主循环内部，也能知道：

- 现在是什么事件
- 当前调用的是哪个工具
- 工具输入是什么
- 如果是后置 hook，工具输出又是什么

这就是这章真正的“扩展接口”。

## 主循环里怎么接进去

重点不是把 hook 逻辑写进主循环，而是在固定位置调用统一的 `HookManager`。

```python
# PreToolUse
pre_result = hooks.run_hooks("PreToolUse", ctx)
if pre_result["blocked"]:
    output = f"Tool blocked by PreToolUse hook: {pre_result['block_reason']}"
    continue

# 执行工具
output = handler(**tool_input)

# PostToolUse
post_result = hooks.run_hooks("PostToolUse", ctx)
for msg in post_result["messages"]:
    output += f"\n[Hook note]: {msg}"
```

这里最该盯住的一点是：

**主循环一直保留对控制流的最终决定权。**

hook 可以：

- 观察
- 拦住
- 注入提示

但 hook 不该：

- 直接取代工具本身
- 重新安排整个循环的控制流
- 把主循环写成“真正发生了什么要去 hook 里找”

## 工作区信任为什么会出现

这一版代码还加了一层小门槛：只有工作区被标成 trusted，hook 才会真正执行。

教学版用了一个很直接的标记文件：

```text
.claude/.claude_trusted
```

如果没有这个信任标记，`run_hooks()` 会直接返回空结果。这个设计的重点不是“做出完整信任系统”，而是让读者先看到：

**外部命令型扩展不是理所当然就该运行，它本身也需要信任边界。**

## 这一章最容易跑偏的地方

### 1. 把 hook 讲成“任意时刻都能乱插”

不是。  
这章真正想教的是：**固定时机的扩展点**。

### 2. 把 hook 讲成“另一套主循环”

也不是。  
hook 只能在约定好的接口里观察、阻止、补充，不是来篡位的。

### 3. 过早追求工程级事件大全

成熟系统当然会有更多事件，也会有更复杂的返回协议。  
但教学版先守住 `SessionStart / PreToolUse / PostToolUse`，已经足够把核心模式讲透。

### 4. 忘了它是“外部命令”这件事

如果读完之后只记住了 `HookEvent` 这种抽象词，却没记住：

- 配在 `.hooks.json`
- 作为 shell 子进程跑
- 靠退出码和环境变量通信

那这一章就还没真正落地。

## 一句话记住

**Hook 系统的核心，不是“多加一点逻辑”，而是“在固定生命周期时机，把外部命令安全地接进来，同时仍让主循环掌握控制流”。**
