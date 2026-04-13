# s02: Tool Use (工具使用)

`s00 > s01 > [ s02 ] > s03 > s04 > s05 > s06 > s07 > s08 > s09 > s10 > s11 > s12 > s13 > s14 > s15 > s16 > s17 > s18 > s19`

> *加一个工具，本质上就是多一条稳定路由；主循环本身不需要改。*

## 这一章要解决什么问题

到了 `s01`，agent 已经能跑起来了。

但它还只有一个 `bash` 工具，这会很快暴露出几个问题：

- 所有文件操作都要绕到 shell
- 引号、转义和特殊字符很容易让命令变脆
- 读写路径没有明确边界
- 新增工具时，容易把分发逻辑直接塞回主循环

所以这一章要补的，不是“更多动作”，而是：

**把工具能力从单个 `bash` 扩成一组专用工具，同时保持主循环不变。**

## 先解释几个名词

### 什么是 tool schema

`tool schema` 是给模型看的输入说明。

它告诉模型：

- 这个工具叫什么
- 接收什么参数
- 参数是什么类型

它不是执行函数本身。

### 什么是 handler

`handler` 就是代码里真正执行动作的函数。

例如：

- `run_bash()`
- `run_read()`
- `run_write()`
- `run_edit()`

### 什么是 dispatch map

`dispatch map` 就是一张映射表：

```python
{
    "bash": run_bash,
    "read_file": run_read,
    "write_file": run_write,
    "edit_file": run_edit,
}
```

它解决的是：

> 模型给出一个工具名以后，代码应该把它交给谁去执行。

### 什么是路径沙箱

路径沙箱的意思是：

> 工具虽然能读写文件，但只能在当前工作区里读写。

这样模型就不能随手跳出仓库边界。

## 最小心智模型

这一章最重要的图不是“工具变多了”，而是：

```text
模型产生 tool_use
   |
   v
dispatch map 按名字找 handler
   |
   v
handler 执行真实动作
   |
   v
tool_result 写回消息历史
   |
   v
下一轮继续
```

也就是说：

- `s01` 解决“循环怎样成立”
- `s02` 解决“工具怎样稳定接进循环”

主循环仍然是原来的主循环，变化的是工具入口从单个 `bash` 变成了统一的分发路由。

## 关键数据结构

### 1. `safe_path()`

先守住文件边界：

```python
def safe_path(p: str) -> Path:
    path = (WORKDIR / p).resolve()
    if not path.is_relative_to(WORKDIR):
        raise ValueError(f"Path escapes workspace: {p}")
    return path
```

这一层的意义不是“更优雅”，而是：

**所有文件工具都先经过同一条工作区边界检查。**

### 2. 专用 handler

```python
def run_read(path: str, limit: int = None) -> str:
    text = safe_path(path).read_text()
    lines = text.splitlines()
    if limit and limit < len(lines):
        lines = lines[:limit]
    return "\n".join(lines)[:50000]
```

这里先看三点：

- `read_file` 读取文件，不再依赖 shell
- `limit` 允许只返回前几行
- 最终输出仍然有上限，避免把上下文一下塞满

### 3. `TOOL_HANDLERS`

```python
TOOL_HANDLERS = {
    "bash":       lambda **kw: run_bash(kw["command"]),
    "read_file":  lambda **kw: run_read(kw["path"], kw.get("limit")),
    "write_file": lambda **kw: run_write(kw["path"], kw["content"]),
    "edit_file":  lambda **kw: run_edit(kw["path"], kw["old_text"],
                                        kw["new_text"]),
}
```

这一章最重要的结构就是它。

因为它把“工具名”和“执行函数”之间的关系固定下来了。

### 4. `normalize_messages()`

到了 `s02`，教学版还补了一个很重要的边界：

**系统内部保存的 `messages`，和真正发给 API 的消息，不一定是同一个版本。**

发送前要做一次规范化，至少处理三件事：

- 去掉 API 不认识的内部字段
- 补齐缺失的 `tool_result`
- 合并连续同角色消息，满足 API 协议要求

这一层的价值是：

> 内部状态可以为系统服务，但发给模型之前，必须先整理成 API 能接受的形状。

## 最小实现

### 第一步：给每个工具定义 schema 和 handler

这一章新增的是：

- `read_file`
- `write_file`
- `edit_file`

再加上 `s01` 的 `bash`，就形成了一组最小但足够实用的工具集。

### 第二步：在循环里按名字查 handler

```python
for block in response.content:
    if block.type == "tool_use":
        handler = TOOL_HANDLERS.get(block.name)
        output = handler(**block.input) if handler \
            else f"Unknown tool: {block.name}"
        results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": output,
        })
```

关键点是：

- 主循环没有改形状
- 工具分发变成了一次查表
- 未知工具也有清楚的失败结果

### 第三步：发送给 API 之前先规范化消息

```python
response = client.messages.create(
    model=MODEL,
    system=system,
    messages=normalize_messages(messages),
    tools=TOOLS,
    max_tokens=8000,
)
```

这一步说明：

**`messages` 是系统内部状态，API 看到的是整理后的副本。**

## 相对 `s01` 到底多了什么

| 组件 | `s01` | `s02` |
|---|---|---|
| 工具数量 | 只有 `bash` | `bash + read_file + write_file + edit_file` |
| 工具分发 | 直接写死 `run_bash()` | 统一走 `TOOL_HANDLERS` |
| 文件边界 | 没有统一路径约束 | 统一先过 `safe_path()` |
| 消息发送 | 所见即所发 | 发送前先 `normalize_messages()` |
| 主循环 | 最小闭环 | 不变 |

这张表里最重要的一格是最后一行：

**主循环不变。**

## 试一试

```sh
cd learn-claude-code
python agents/s02_tool_use.py
```

试试这些 prompt：

1. `Read the file requirements.txt`
2. `Create a file called greet.py with a greet(name) function`
3. `Edit greet.py to add a docstring to the function`
4. `Read greet.py to verify the edit worked`

## 初学者最容易混的点

### 1. 把 schema 和 handler 当成一回事

不是。

- schema 是给模型看的
- handler 是给代码执行的

### 2. 以为“加工具”就等于“改主循环”

这一章最重要的教学边界就是：

> 加工具，不该把主循环越改越乱。

### 3. 以为 `read_file` 只是 `cat` 的换皮

也不是。

专用工具的价值在于：

- 输入更结构化
- 边界更清楚
- 行为更稳定

### 4. 忽略 API 边界

内部 `messages` 能存什么，和 API 真能收什么，不一定一样。

所以发送前规范化不是附属细节，而是工具系统开始长大后的必要边界。

## 教学边界

这一章最重要的是先站住 4 件事：

1. 工具要有 schema
2. 工具要有 handler
3. 工具分发要走 dispatch map
4. 主循环不需要因为工具变多就重写

权限、Hook、并发、MCP、任务系统当然都会继续影响工具层，但那是后面章节要补的内容。

如果读者已经能自己解释清楚：

- `tool schema` 是什么
- `handler` 是什么
- `dispatch map` 为什么能让循环不变
- `normalize_messages()` 为什么存在

那这一章就达标了。

## 一句话记住

**工具层真正要扩展的，不是主循环，而是“从工具名到执行函数”的稳定分发路由。**
