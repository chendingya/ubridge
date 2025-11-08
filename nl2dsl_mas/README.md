# nl2dsl_mas - UBML MCP Server

> 本模块是 UBridge（语桥）项目的核心组件，提供一个基于 Model Context Protocol (MCP) 的服务器，为 AI Agent 提供 UBML 领域知识和工具支持。

## 概述

`nl2dsl_mas` 是一个专为 UBML 低代码平台设计的 MCP Server，它通过标准化的协议为大语言模型（LLM）和 AI Agent 提供：

- **UBML Schema 访问**：获取所有 UBML 元模型的 JSON Schema 定义
- **文件读取**：读取指定的 Schema 文件内容
- **RAG 检索**：基于语义检索找到最相关的 Schema 和样本
- **知识库查询**：访问 UBML 领域知识库，包括元模型样本和约束规则

该服务器使得 AI Agent 能够理解 UBML 的结构约束与语义规则，从而准确生成符合规范的元模型 JSON。

## 为什么需要 MCP Server？

在 UBridge 多智能体协同系统中，MCP Server 扮演着关键角色：

1. **知识共享**：为需求解析、元模型生成、验证等多个智能体提供统一的知识访问接口
2. **标准化交互**：通过 MCP 协议标准化 AI Agent 与知识库的交互方式
3. **工具赋能**：将 RAG 检索、Schema 校验等能力封装为 LLM 可调用的工具
4. **上下文管理**：高效管理 UBML 领域知识，避免超长上下文问题

## 功能特性

### 1. Resources（资源）

提供对 UBML Schema 文件的访问：

- `schema://list` - 列出所有可用的 Schema 文件
- `schema://{filename}` - 读取指定 Schema 文件的完整内容
- `schema://stats` - 获取 Schema 库的统计信息

### 2. Tools（工具）

为 AI Agent 提供可执行的操作：

- `search_schemas` - 语义搜索相关的 Schema 定义
- `validate_json` - 根据 Schema 验证生成的 JSON 元模型
- `get_related_schemas` - 获取相关联的 Schema（基于元模型依赖关系）
- `extract_schema_examples` - 提取 Schema 中的示例和约束说明

### 3. Prompts（提示模板）

预定义的交互模板，帮助 AI Agent 高效使用服务器：

- `analyze_requirement` - 分析用户需求并识别所需的 UBML 组件
- `generate_model` - 根据 Schema 约束生成元模型
- `validate_and_fix` - 验证并修复不符合规范的元模型

## 安装和配置

### 环境要求

- Python >= 3.10, < 3.14
- 已安装 `uv` 包管理器（推荐）

### 安装依赖

```bash
cd nl2dsl_mas
uv sync
```

或使用 pip：

```bash
pip install -e .
```

### 开发模式运行

使用 MCP Inspector 进行开发和测试：

```bash
uv run mcp dev src/nl2dsl_mas/ubml.py
```

### 集成到 Claude Desktop

在 Claude Desktop 配置文件中添加：

```json
{
  "mcpServers": {
    "ubml": {
      "command": "uv",
      "args": ["run", "src/nl2dsl_mas/ubml.py"],
      "cwd": "/path/to/nl2dsl_mas"
    }
  }
}
```

## 架构设计

```
┌─────────────────────────────────────────┐
│        AI Agent / LLM Client            │
│  (需求解析、元模型生成、验证智能体)     │
└─────────────┬───────────────────────────┘
              │ MCP Protocol
              ▼
┌─────────────────────────────────────────┐
│      nl2dsl_mas MCP Server              │
│  ┌─────────────────────────────────┐   │
│  │  Resources (Schema 文件访问)    │   │
│  ├─────────────────────────────────┤   │
│  │  Tools (RAG 检索、验证)         │   │
│  ├─────────────────────────────────┤   │
│  │  Prompts (交互模板)             │   │
│  └─────────────────────────────────┘   │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│     UBML 知识库                         │
│  • schemas/ (JSON Schema 定义)         │
│  • 元模型样本库 (ChromaDB)              │
│  • 知识图谱 (元模型关联关系)            │
└─────────────────────────────────────────┘
```

## 使用示例

### 示例 1：列出所有 Schema

```python
# AI Agent 通过 MCP 调用
resource = await client.read_resource("schema://list")
# 返回：schemas 目录下所有 .schema.json 文件列表
```

### 示例 2：读取特定 Schema

```python
# 读取按钮组件的 Schema
resource = await client.read_resource("schema://button.schema.json")
# 返回：button.schema.json 的完整内容
```

### 示例 3：语义搜索 Schema

```python
# 使用工具进行语义搜索
result = await client.call_tool(
    "search_schemas",
    {"query": "数据表格相关的组件", "top_k": 3}
)
# 返回：data-grid.schema.json, tree-grid.schema.json 等相关 Schema
```

### 示例 4：验证生成的 JSON

```python
# 验证生成的元模型是否符合 Schema
result = await client.call_tool(
    "validate_json",
    {
        "schema_name": "button.schema.json",
        "json_data": {"type": "button", "text": "提交"}
    }
)
# 返回：验证结果和错误信息（如果有）
```

## 目录结构

```
nl2dsl_mas/
├── schemas/              # UBML JSON Schema 定义（60+ 组件）
│   ├── button.schema.json
│   ├── data-grid.schema.json
│   ├── form-group.schema.json
│   └── ...
├── src/
│   └── nl2dsl_mas/
│       ├── __init__.py
│       └── ubml.py       # MCP Server 主实现
├── tests/                # 单元测试
├── pyproject.toml        # 项目配置
└── README.md            # 本文档
```

## 与 UBridge 系统的集成

在 UBridge 多智能体协同架构中，本 MCP Server 为以下智能体提供支持：

### 1. 需求解析智能体

- 调用 `analyze_requirement` 提示模板
- 使用 `search_schemas` 工具识别所需的 UBML 组件类型

### 2. 元模型生成智能体

- 读取相关 Schema 资源（如 `schema://data-grid.schema.json`）
- 使用 `generate_model` 提示模板，在约束下生成 JSON
- 调用 `get_related_schemas` 获取关联组件信息

### 3. 验证智能体

- 使用 `validate_json` 工具进行 Schema 校验
- 通过 `validate_and_fix` 提示模板修复不符合规范的元模型

## RAG 检索实现

本服务器集成 RAG（Retrieval-Augmented Generation）能力：

1. **向量化存储**：所有 Schema 和样本向量化后存储在 ChromaDB
2. **语义检索**：根据自然语言查询返回最相关的 Schema 片段
3. **上下文增强**：检索结果作为 LLM 生成的上下文提示
4. **知识图谱**：保留元模型间的关联关系（如依赖、组合等）

## 开发计划

- [x] 基础 MCP Server 框架搭建
- [ ] 实现 Resources：Schema 文件访问
- [ ] 实现 Tools：语义搜索和验证
- [ ] 集成 ChromaDB 向量数据库
- [ ] 添加 Prompts：交互模板
- [ ] 构建知识图谱：元模型关联关系
- [ ] 单元测试和集成测试
- [ ] 性能优化和文档完善

## 技术栈

- **MCP SDK**：`mcp[cli]>=1.20.0` - Model Context Protocol Python 实现
- **FastMCP**：简化的 MCP Server 框架
- **ChromaDB**：向量数据库（用于 RAG 检索）
- **Pydantic**：数据验证和 Schema 处理
- **jsonschema**：JSON Schema 验证库

## 贡献指南

欢迎为 UBridge 项目贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支（`git checkout -b feature/AmazingFeature`）
3. 提交更改（`git commit -m 'Add some AmazingFeature'`）
4. 推送到分支（`git push origin feature/AmazingFeature`）
5. 开启 Pull Request

## 许可证

本项目遵循 **Apache License 2.0** 协议，详见外层项目 LICENSE 文件。

## 联系方式

- 作者：SummCoder
- 邮箱：2404174187@qq.com
- 项目主页：[UBridge - 语桥](../README.md)

---

> 💡 **提示**：本 MCP Server 是 UBridge 多智能体系统的知识中枢，为实现"自然语言 → UBML DSL"的自动转换提供核心支持。
