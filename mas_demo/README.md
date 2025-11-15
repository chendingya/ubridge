# UBML Multi-Agent System

一个基于 LangChain 和 MCP（Model Context Protocol）的低代码元模型多智能体系统，用于 UBML 组件 schema 的查询和编辑。

## ✨ 功能特性

- 🤖 **多智能体架构**：协同工作的需求分析智能体和 schema 编写智能体
- 🔍 **智能查询**：通过自然语言查询 UBML 组件的属性和结构
- 📝 **Schema 编辑**：自动读取、修改和写入 UBML JSON schema 文件
- 💬 **交互式命令行**：实时对话式交互界面
- 🔌 **MCP 集成**：通过 MCP 协议连接外部工具服务

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────┐
│           Main Agent (主智能体)                  │
│  - 协调其他智能体                                 │
│  - 处理用户输入                                   │
└────────────┬────────────────────────────────────┘
             │
        ┌────┴────┐
        │         │
        ▼         ▼
┌───────────┐  ┌────────────────┐
│ Requirement│  │ Schema Writing │
│   Agent    │  │     Agent      │
│  需求分析   │  │   Schema 编写  │
└─────┬─────┘  └────────┬───────┘
      │                 │
      │                 │
      ▼                 ▼
┌────────────┐    ┌──────────────┐
│ MCP Tools  │    │  JSON Tools  │
│ (UBML查询) │    │  (文件操作)  │
└────────────┘    └──────────────┘
```

## 📦 安装

### 前置要求

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) 包管理器
- OpenAI API 或兼容的 API 服务

### 安装步骤

1. 克隆仓库：

```bash
git clone <repository-url>
cd mas_demo
```

2. 安装依赖：

```bash
uv sync
```

3. 配置环境变量：

创建 `.env` 文件并配置以下变量：

```env
OPENAI_MODEL=gpt-4
OPENAI_API_KEY=your-api-key-here
OPENAI_API_BASE=https://api.openai.com/v1
```

4. 配置 MCP 服务器路径：

在 `main.py` 中修改 MCP 客户端配置：

```python
"cwd": "D:/inBuilder/mas/nl2dsl_mas"  # 修改为你的 UBML MCP 服务器路径
```

## 🚀 使用方法

### 启动系统

```bash
uv run main.py
```

### 交互示例

```
============================================================
UBML Multi-Agent System
============================================================
输入 '\exit' 退出程序

You: 请查看一下button有哪些属性？

Agent: button 组件具有以下属性：
- text: 按钮文本
- type: 按钮类型（primary, secondary, danger）
- disabled: 是否禁用
...

You: 帮我修改某个JSON文件中的属性

Agent: 好的，我可以帮你修改。请告诉我：
1. 文件路径
2. 要修改的内容
...

You: \exit

再见！
```

### 退出程序

- 输入 `\exit` 正常退出
- 按 `Ctrl+C` 强制退出

## 🛠️ 智能体说明

### 1. Requirement Agent (需求分析智能体)

**功能**：

- 理解用户的自然语言需求
- 查询 UBML 组件 schema 信息
- 提供组件属性、结构等详细信息

**可用工具**：

- MCP 工具集（通过 `ubml-mcp` 服务）

### 2. Schema Writing Agent (Schema 编写智能体)

**功能**：

- 读取、创建和修改 UBML JSON schema 文件
- 确保 schema 符合 UBML 标准
- 验证 JSON 格式正确性

**可用工具**：

- `read_json_file`: 读取 JSON 文件
- `write_json_file`: 写入 JSON 文件
- `replace_in_json_file`: 精确替换 JSON 内容

## 📋 工具详解

### JSON 文件操作工具

#### `read_json_file`

读取并返回 JSON 文件内容。

```python
# 示例
read_json_file("path/to/schema.json")
```

#### `write_json_file`

创建或覆盖 JSON 文件。

```python
# 示例
write_json_file("path/to/new_schema.json", '{"type": "button"}')
```

#### `replace_in_json_file`

使用 SEARCH/REPLACE 模式精确替换 JSON 内容。

```python
# 示例
replace_in_json_file(
    "path/to/schema.json",
    search_content='  "type": "button"',
    replace_content='  "type": "input"'
)
```

**注意事项**：

- 搜索内容必须**完全匹配**（包括空格、缩进）
- 仅替换第一个匹配项
- 自动验证替换后 JSON 格式的有效性

## 🔧 配置说明

### MCP 服务器配置

在 `main.py` 中配置 MCP 客户端：

```python
client = MultiServerMCPClient({
    "ubml": {
        "transport": "stdio",
        "command": "uv",
        "args": ["run", "ubml-mcp"],
        "cwd": "D:/inBuilder/mas/nl2dsl_mas"  # MCP 服务器路径
    }
})
```

### LLM 配置

通过环境变量配置：

```env
OPENAI_MODEL=gpt-4          # 或其他兼容模型
OPENAI_API_KEY=sk-xxx       # API 密钥
OPENAI_API_BASE=https://... # API 端点
```

## 📚 依赖项

- `langchain>=1.0.7` - LangChain 核心框架
- `langchain-mcp-adapters>=0.1.13` - MCP 协议适配器
- `langchain-openai>=1.0.3` - OpenAI 集成
- `python-dotenv` - 环境变量管理

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

[MIT License](LICENSE)

## 🔗 相关链接

- [LangChain Documentation](https://python.langchain.com/)
- [MCP Protocol](https://modelcontextprotocol.io/)
- [UBML Documentation](https://example.com/ubml)

## ⚠️ 注意事项

1. 确保 MCP 服务器（`ubml-mcp`）已正确安装和配置
2. 首次运行前请检查 `.env` 文件配置
3. 修改 JSON 文件时请备份重要数据
4. 建议在测试环境中先验证功能

## 📝 更新日志

### v0.1.0 (2025-11-15)

- ✨ 初始版本发布
- 🤖 实现多智能体架构
- 💬 添加交互式命令行界面
- 📝 集成 JSON 文件操作工具
- 🔌 支持 MCP 协议集成
