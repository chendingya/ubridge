# UBML MCP Server with GraphRAG - 快速开始指南

## 📦 项目概述

本项目是一个增强版的 UBML MCP Server，集成了 GraphRAG 知识图谱功能，支持：

1. **Schema 访问**：读取和验证 UBML Schema 文件
2. **参考文档**：访问组件参考文档
3. **智能搜索**：基于 GraphRAG 的向量检索和知识图谱查询

## 🚀 快速开始

### 1. 克隆仓库并安装依赖

```powershell
# 克隆仓库
git clone <your-repo-url>
cd nl2dsl_mas

# 安装依赖
uv sync
```

### 2. 配置 API Key

创建环境变量文件：

```powershell
# 复制示例配置
cp src/ubml_graphrag/.env.example src/ubml_graphrag/.env

# 编辑配置文件，填入阿里云百炼 API Key
notepad src/ubml_graphrag/.env
```

`.env` 文件内容：
```env
DASHSCOPE_API_KEY=sk-your-api-key-here
```

### 3. 构建知识库（首次运行）

```powershell
# 构建 GraphRAG 索引（需要 10-20 分钟）
python build_knowledge_graph.py
```

这会：
- 将 Schema 文件转换为 Markdown 文档
- 复制参考文档到输入目录
- 使用 GraphRAG 构建知识图谱和向量索引

### 4. 启动 MCP Server

```powershell
# 开发模式启动
uv run mcp dev src/nl2dsl_mas/ubml.py

# 或者使用 MCP Inspector
uv run mcp dev src/nl2dsl_mas/ubml.py --with-editable-installs
```

### 5. 测试功能

在 MCP Inspector 或支持 MCP 的客户端中，你可以使用以下工具：

#### GraphRAG 搜索工具

```json
// 向量检索（精确查找）
{
  "tool": "search_ubml_local",
  "arguments": {
    "query": "button 组件的 disabled 属性有什么作用？",
    "top_k": 5
  }
}

// 知识图谱查询（全局理解）
{
  "tool": "search_ubml_global",
  "arguments": {
    "query": "UBML 的核心组件有哪些类别？"
  }
}

// 获取知识库状态
{
  "tool": "get_knowledge_base_status",
  "arguments": {}
}
```

#### Schema 工具

```json
// 列出所有 Schema
{
  "tool": "list_schema_files",
  "arguments": {}
}

// 读取特定 Schema
{
  "tool": "read_schema_file",
  "arguments": {
    "filename": "button.schema.json"
  }
}

// 验证 JSON 实例
{
  "tool": "validate_json",
  "arguments": {
    "schema_name": "button",
    "instance": {
      "id": "btn1",
      "type": "button",
      "text": "提交"
    }
  }
}
```

## 📖 使用场景

### 场景 1：查询组件属性

**问题**："data-grid 组件有哪些必需属性？"

```json
{
  "tool": "search_ubml_local",
  "arguments": {
    "query": "data-grid 组件有哪些必需属性？"
  }
}
```

**返回**：基于向量相似度的精确答案，包含属性列表和说明。

### 场景 2：理解组件架构

**问题**："UBML 中数据展示类组件的总体架构是什么？"

```json
{
  "tool": "search_ubml_global",
  "arguments": {
    "query": "UBML 中数据展示类组件的总体架构是什么？"
  }
}
```

**返回**：基于知识图谱的全局理解，包含组件分类、关系和设计模式。

### 场景 3：Schema 验证

**问题**：验证一个组件配置是否符合 Schema

```json
{
  "tool": "validate_json",
  "arguments": {
    "schema_name": "button",
    "instance": {
      "id": "myButton",
      "type": "button",
      "text": "Click Me",
      "onClick": "handleClick"
    }
  }
}
```

## 🔧 配置说明

### GraphRAG 配置

位置：`src/ubml_graphrag/settings.yaml`

主要配置项：

```yaml
models:
  default_chat_model:
    model: qwen-max  # 阿里云百炼大模型
    api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
    
  default_embedding_model:
    model: text-embedding-v4  # 百炼向量模型

chunks:
  size: 1200  # 文档分块大小
  overlap: 100  # 分块重叠

vector_store:
  default_vector_store:
    type: lancedb
    db_uri: output\lancedb
```

### MCP Server 配置

位置：`src/nl2dsl_mas/config/config.json`

```json
{
  "schemas_directory": "schemas",
  "references_directory": "references",
  "prompts_directory": "prompts",
  "graphrag_enabled": true,
  "graphrag_root": "src/ubml_graphrag"
}
```

## 🗂️ 目录结构

```
nl2dsl_mas/
├── src/
│   ├── nl2dsl_mas/
│   │   ├── ubml.py                    # MCP Server 主文件
│   │   ├── graphrag_wrapper.py        # GraphRAG 包装模块
│   │   └── config/
│   │       └── config.json            # MCP 配置
│   └── ubml_graphrag/
│       ├── settings.yaml              # GraphRAG 配置
│       ├── prompts/                   # 提示词模板
│       ├── input/                     # 输入文档（自动生成）
│       ├── output/                    # 索引输出（自动生成）
│       └── cache/                     # 缓存（自动生成）
├── schemas/                           # UBML Schema 源文件
├── references/                        # 参考文档源文件
├── build_knowledge_graph.py           # 构建脚本
└── README_MCP_GRAPHRAG.md            # 本文档
```

## 🔄 更新知识库

当你修改了 `schemas/` 或 `references/` 后：

```powershell
# 重新构建索引
python build_knowledge_graph.py
```

构建过程会：
1. 清理旧的输入文档
2. 转换新的 Schema 到 Markdown
3. 复制新的参考文档
4. 重建 GraphRAG 索引（利用缓存加速）

## 📊 MCP 工具完整列表

### GraphRAG 工具

| 工具名称 | 说明 | 参数 |
|---------|------|------|
| `search_ubml_local` | 向量检索搜索 | query, top_k |
| `search_ubml_global` | 知识图谱查询 | query |
| `get_knowledge_base_status` | 获取索引状态 | - |
| `build_knowledge_base` | 重建索引 | - |

### Schema 工具

| 工具名称 | 说明 | 参数 |
|---------|------|------|
| `list_schema_files` | 列出 Schema 文件 | pattern |
| `read_schema_file` | 读取 Schema | filename |
| `validate_json` | 验证 JSON | schema_name, instance |
| `search_schemas` | 搜索 Schema | query, top_k |

### 参考文档工具

| 工具名称 | 说明 | 参数 |
|---------|------|------|
| `list_references` | 列出参考文档 | pattern |
| `read_reference` | 读取参考文档 | path |

### 提示词工具

| 工具名称 | 说明 | 参数 |
|---------|------|------|
| `list_prompts` | 列出提示词 | - |
| `read_prompt` | 读取提示词 | filename |

## 🐛 故障排查

### 问题 1：GraphRAG 索引不存在

**错误**：`GraphRAG index not found`

**解决**：
```powershell
python build_knowledge_graph.py
```

### 问题 2：API Key 无效

**错误**：`Invalid API key`

**解决**：
```powershell
# 检查配置
cat src/ubml_graphrag/.env
# 访问 https://bailian.console.aliyun.com/ 获取新的 API Key
```

### 问题 3：查询超时

**错误**：`Query timeout`

**解决**：
1. 检查网络连接
2. 降低并发数（编辑 `settings.yaml`）：
```yaml
concurrent_requests: 5  # 从 10 降到 5
```

### 问题 4：GraphRAG CLI 未找到

**错误**：`GraphRAG CLI not found`

**解决**：
```powershell
# 安装 GraphRAG
pip install graphrag

# 或使用 uv
uv pip install graphrag
```

## 📚 相关文档

- [README.md](../README.md) - 项目主文档
- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - 架构说明
- [DEPLOYMENT.md](docs/DEPLOYMENT.md) - 部署指南
- [QUICK_REFERENCE.md](docs/QUICK_REFERENCE.md) - 快速参考

## 🔗 外部资源

- [MCP 文档](https://modelcontextprotocol.io/)
- [GraphRAG 文档](https://microsoft.github.io/graphrag/)
- [阿里云百炼](https://bailian.console.aliyun.com/)

## 🎯 最佳实践

### 1. 查询优化

- **精确查询**：使用 Local Search + 具体组件名
  ```
  "button 组件的 disabled 属性"
  ```

- **概念查询**：使用 Global Search + 抽象问题
  ```
  "UBML 的表单组件架构"
  ```

### 2. 性能优化

- 首次构建后，增量更新只需 5-10 分钟
- Local Search 响应时间 < 2 秒
- Global Search 响应时间 5-15 秒

### 3. 版本控制

**应该提交**：
- `schemas/`
- `references/`
- `prompts/`
- `settings.yaml`
- `build_knowledge_graph.py`

**不应提交**（已在 .gitignore）：
- `src/ubml_graphrag/output/`
- `src/ubml_graphrag/cache/`
- `src/ubml_graphrag/input/`
- `src/ubml_graphrag/.env`

## 🚀 进阶用法

### Claude Desktop 集成

编辑 Claude Desktop 配置文件：

**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "ubml": {
      "command": "uv",
      "args": [
        "--directory",
        "I:\\path\\to\\nl2dsl_mas",
        "run",
        "mcp",
        "run",
        "src/nl2dsl_mas/ubml.py"
      ]
    }
  }
}
```

### 自定义提示词

编辑 `src/ubml_graphrag/prompts/` 下的文件：

- `extract_graph.txt` - 实体提取
- `local_search_system_prompt.txt` - Local Search 提示
- `global_search_map_system_prompt.txt` - Global Search Map 提示

修改后需要重建索引：
```powershell
python build_knowledge_graph.py
```

## 💡 提示

- 首次运行需要构建索引（10-20 分钟）
- 后续克隆仓库的用户也需要构建索引
- 索引文件不在版本控制中，每个环境独立构建
- 确保 `DASHSCOPE_API_KEY` 环境变量已设置

## ⚡ 一键启动脚本

创建 `start_mcp.ps1`：

```powershell
# 检查索引
if (-not (Test-Path "src\ubml_graphrag\output\create_final_nodes.parquet")) {
    Write-Host "索引不存在，开始构建..." -ForegroundColor Yellow
    python build_knowledge_graph.py
}

# 启动 MCP Server
Write-Host "启动 MCP Server..." -ForegroundColor Green
uv run mcp dev src\nl2dsl_mas\ubml.py
```

使用：
```powershell
.\start_mcp.ps1
```

---

**享受使用 UBML MCP Server with GraphRAG！** 🎉
