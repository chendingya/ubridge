# UBML MCP Server with GraphRAG - 使用指南

## 📦 项目概述

UBML MCP Server 是一个集成了 Microsoft GraphRAG 知识图谱的 Model Context Protocol (MCP) 服务器，为 VSCode、Copilot 和其他 MCP 客户端提供 UBML 组件知识库访问能力。

### 核心功能

1. **智能搜索**：
   - **Local Search**：基于向量相似度的精确检索
   - **Global Search**：基于知识图谱的全局理解
   
2. **Schema 管理**：
   - 读取和验证 UBML JSON Schema
   - 搜索 Schema 文件
   - 验证组件配置

3. **文档访问**：
   - 浏览参考文档
   - 读取组件说明
   - 查询 API 文档

### 技术架构

```
VSCode/Copilot
     ↓ (MCP stdio)
ubml.py (MCP Server)
     ↓ (subprocess)
graphrag.exe (CLI)
     ↓ (API)
阿里云百炼 (qwen-max + text-embedding-v4)
     ↓ (查询)
LanceDB (向量数据库)
```

## 🚀 快速开始

### 前置要求

- **Python**: 3.10 或更高版本
- **操作系统**: Windows 10/11（其他系统需调整路径）
- **VSCode**: 最新版本
- **API Key**: 阿里云百炼 API Key（[获取地址](https://help.aliyun.com/zh/model-studio/)）

### 步骤 1: 安装依赖

```powershell
# 1. 克隆仓库
git clone <your-repo-url>
cd nl2dsl_mas

# 2. 创建虚拟环境
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. 安装依赖
pip install -r requirements.txt
```

### 步骤 2: 配置 API Key

```powershell
# 创建 .env 文件
"DASHSCOPE_API_KEY=sk-your-api-key-here" | Out-File .env -Encoding UTF8

# 验证配置
Get-Content .env
```

**获取 API Key**:
1. 访问 [阿里云百炼](https://dashscope.console.aliyun.com/)
2. 创建 API Key
3. 确保开通了 `qwen-max` 和 `text-embedding-v4` 模型

### 步骤 3: 构建知识图谱

```powershell
# 构建 GraphRAG 索引（首次运行需要 10-20 分钟）
python build_knowledge_graph.py
```

**构建过程**:
1. 📄 读取 `references/` 下的 55 个 Markdown 文档
2. 🔍 使用 qwen-max 提取实体和关系
3. 🏘️  构建 103 个社区（知识图谱聚类）
4. 🧮 使用 text-embedding-v4 生成 1536 维向量
5. 💾 存储到 LanceDB 向量数据库

**输出示例**:
```
✅ GraphRAG index built successfully!

⚡ Statistics:
   📊 Documents: 55
   🔷 Entities: 597
   🔗 Relationships: 1122
   🏘️  Communities: 103

📁 Output directory: src/ubml_graphrag/output/<timestamp>/artifacts/
   - entities.parquet (597 rows)
   - relationships.parquet (1122 rows)
   - documents.parquet (55 rows)
   - communities.parquet (103 rows)
```

### 步骤 4: 配置 VSCode MCP

```powershell
# 1. 创建 .vscode 目录
New-Item -ItemType Directory -Path .vscode -Force

# 2. 创建 MCP 配置文件
@"
{
	"servers": {
		"ubml-mcp": {
			"type": "stdio",
			"command": "I:\\code\\langchao\\code\\654d3b06a240c31b8e8cddb5903121db\\nl2dsl_mas\\.venv\\Scripts\\python.exe",
			"args": [
				"src/nl2dsl_mas/ubml.py"
			],
			"cwd": "I:\\code\\langchao\\code\\654d3b06a240c31b8e8cddb5903121db\\nl2dsl_mas"
		}
	},
	"inputs": []
}
"@ | Out-File .vscode\mcp.json -Encoding UTF8

# 3. 验证配置
Get-Content .vscode\mcp.json
```

**配置说明**:
- `type: stdio`: 使用标准输入输出通信（MCP 协议要求）
- `command`: 虚拟环境中的 Python 完整路径
- `args`: MCP Server 入口文件 `src/nl2dsl_mas/ubml.py`
- `cwd`: 项目根目录（确保能找到 `.env` 文件）

### 步骤 5: 启动并验证

```powershell
# 1. 在 VSCode 中按 Ctrl+Shift+P
# 2. 输入 "Reload Window" 并回车
# 3. 等待 VSCode 重新加载
```

**验证 MCP Server 启动**:
1. 打开 VSCode Output 面板（Ctrl+Shift+U）
2. 切换到 "GitHub Copilot Chat" 输出通道
3. 查看日志：
   ```
   [2025-01-17 10:00:00] INFO nl2dsl_mas.ubml: UBML MCP Server starting...
   [2025-01-17 10:00:01] INFO nl2dsl_mas.ubml: Loaded 10 tools
   [2025-01-17 10:00:01] INFO nl2dsl_mas.ubml: MCP Server ready
   ```

**测试查询**:
在 VSCode Copilot 中询问：
```
"使用 search_ubml_local 查询 button-edit 组件的属性"
```

预期响应示例：
```json
{
  "result": "button-edit 组件具有以下属性：\n\n1. disabled: boolean - 禁用状态\n2. text: string - 按钮文本\n3. onClick: function - 点击事件处理器\n..."
}
```

## 📖 使用场景

### 场景 1：查询组件属性（Local Search）

**用户问题**：
> "button-edit 组件的 disabled 属性是什么类型？有什么作用？"

**在 Copilot 中操作**:
```
在 VSCode Copilot 中直接询问：
"button-edit 组件的 disabled 属性是什么类型？"
```

**MCP Tool 调用**（Copilot 自动选择）:
```json
{
  "tool": "search_ubml_local",
  "arguments": {
    "query": "button-edit disabled 属性类型和作用",
    "top_k": 5
  }
}
```

**返回结果示例**:
```
button-edit 组件的 disabled 属性：

类型: boolean
默认值: false
作用: 控制按钮的禁用状态。当设置为 true 时，按钮不可点击且样式变灰。

相关属性:
- readonly: boolean - 只读状态
- enabled: boolean - 启用状态（与 disabled 相反）

使用示例:
{
  "id": "editBtn",
  "type": "button-edit",
  "disabled": true
}
```

**性能**: 30-50 秒（包含向量检索和 LLM 生成）

---

### 场景 2：理解组件架构（Global Search）

**用户问题**:
> "UBML 中有哪些布局组件？它们之间的关系是什么？"

**在 Copilot 中操作**:
```
"UBML 的布局组件有哪些类别？"
```

**MCP Tool 调用**:
```json
{
  "tool": "search_ubml_global",
  "arguments": {
    "query": "UBML 布局组件分类和关系"
  }
}
```

**返回结果示例**:
```
UBML 布局组件架构：

📦 容器组件
- section: 页面分区容器
- fieldset: 字段集容器
- panel: 面板容器

📐 布局组件
- response-form-layout: 响应式表单布局
- response-layout-splitter: 响应式分隔布局
- splitter-pane: 分隔面板

🔀 关系
- section 可以包含 fieldset
- fieldset 可以包含 form-group
- response-layout-splitter 包含多个 splitter-pane

设计模式:
- 嵌套布局: 支持多层容器嵌套
- 响应式: 自适应不同屏幕尺寸
- 分隔器: 用户可调整布局比例
```

**性能**: 50-80 秒（包含社区查询和多轮 LLM 综合）

---

### 场景 3：Schema 验证

**用户问题**:
> "这个 button 配置是否符合规范？"

**在 Copilot 中操作**:
```
"使用 validate_json 验证这个 button 配置：
{
  'id': 'submitBtn',
  'type': 'button',
  'text': '提交',
  'disabled': false
}"
```

**MCP Tool 调用**:
```json
{
  "tool": "validate_json",
  "arguments": {
    "schema_name": "button",
    "instance": {
      "id": "submitBtn",
      "type": "button",
      "text": "提交",
      "disabled": false
    }
  }
}
```

**返回结果示例**:
```json
{
  "valid": true,
  "errors": []
}
```

或（如果有错误）:
```json
{
  "valid": false,
  "errors": [
    "'onClick' is a required property",
    "'disabled' should be boolean but got string"
  ]
}
```

---

### 场景 4：浏览 Schema 文件

**用户问题**:
> "有哪些可用的组件 Schema？"

**在 Copilot 中操作**:
```
"使用 list_schema_files 列出所有组件 Schema"
```

**返回结果示例**:
```json
{
  "schemas": [
    "button.schema.json",
    "button-edit.schema.json",
    "data-grid.schema.json",
    "date-picker.schema.json",
    "tabs.schema.json",
    ...
  ],
  "count": 50
}
```

然后读取特定 Schema:
```
"使用 read_schema_file 读取 data-grid.schema.json"
```

---

### 场景 5：查询参考文档

**用户问题**:
> "data-grid 组件的详细文档在哪里？"

**在 Copilot 中操作**:
```
"使用 read_reference 读取 data-grid/index.md"
```

**返回结果**:
完整的 Markdown 文档内容，包括：
- 组件概述
- 属性列表
- 事件说明
- 使用示例
- 最佳实践

## 🔧 配置说明

### 1. GraphRAG 配置

**位置**: `src/ubml_graphrag/settings.yaml`

#### LLM 模型配置
```yaml
models:
  default_chat_model:
    type: chat
    model_provider: openai  # OpenAI 兼容接口
    model: qwen-max  # 阿里云百炼大模型
    api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
    api_key: ${DASHSCOPE_API_KEY}  # 从环境变量读取
    model_supports_json: false  # qwen-max JSON 模式有 bug，禁用
    concurrent_requests: 10  # 并发请求数
    tokens_per_minute: 60000  # 每分钟 Token 限额
    requests_per_minute: 60  # 每分钟请求限额
```

#### Embedding 模型配置
```yaml
  default_embedding_model:
    type: embedding
    model_provider: openai
    model: text-embedding-v4  # 百炼向量模型（1536 维）
    api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
    api_key: ${DASHSCOPE_API_KEY}
    max_batch_size: 10  # 百炼限制每批最多 10 个
    concurrent_requests: 10
```

#### 文档分块配置
```yaml
chunks:
  size: 1200  # 每块 1200 字符
  overlap: 100  # 块间重叠 100 字符
  group_by_columns: [id]  # 按文档 ID 分组
```

**分块原理**:
```
原始文档 (5000 chars)
│
├─ Chunk 1: [0:1200]     ─┐
├─ Chunk 2: [1100:2300]  ─┼─ 100 chars 重叠
├─ Chunk 3: [2200:3400]  ─┤
├─ Chunk 4: [3300:4500]  ─┤
└─ Chunk 5: [4400:5000]  ─┘
```

#### 向量存储配置
```yaml
vector_store:
  default_vector_store:
    type: lancedb
    db_uri: output/lancedb  # 向量数据库路径
```

#### 中文 Prompt 配置
```yaml
prompts:
  entity_extraction: prompts/entity_extraction.txt
  summarize_descriptions: prompts/summarize_descriptions.txt
  claim_extraction: prompts/claim_extraction.txt
  community_report: prompts/community_report.txt
```

### 2. VSCode MCP 配置

**位置**: `.vscode/mcp.json`

```json
{
  "servers": {
    "ubml-mcp": {
      "type": "stdio",
      "command": "I:\\code\\...\\nl2dsl_mas\\.venv\\Scripts\\python.exe",
      "args": ["src/nl2dsl_mas/ubml.py"],
      "cwd": "I:\\code\\...\\nl2dsl_mas"
    }
  }
}
```

**关键配置**:
- `type: stdio`: MCP 协议要求使用标准输入输出
- `command`: 必须是虚拟环境中的 `python.exe` **完整路径**
- `args`: MCP Server 入口文件
- `cwd`: 项目根目录（确保能加载 `.env` 文件）

### 3. 环境变量配置

**位置**: `.env`（项目根目录）

```env
# 阿里云百炼 API Key
DASHSCOPE_API_KEY=sk-your-api-key-here

# 可选：自定义超时时间（秒）
GRAPHRAG_TIMEOUT=300
```

**注意事项**:
- `.env` 文件必须在项目根目录
- API Key 需要有 `qwen-max` 和 `text-embedding-v4` 权限
- 不要将 `.env` 文件提交到 Git（已在 `.gitignore` 中）

## 🗂️ 目录结构

```
nl2dsl_mas/
├── .env                              # API Key 配置 ⭐
├── .vscode/
│   └── mcp.json                      # VSCode MCP 配置 ⭐
├── .venv/                            # 虚拟环境
│   └── Scripts/
│       ├── python.exe                # Python 解释器
│       └── graphrag.exe              # GraphRAG CLI
├── build_knowledge_graph.py          # 知识图谱构建脚本 ⭐
├── src/
│   ├── nl2dsl_mas/
│   │   ├── ubml.py                   # MCP Server 主文件 ⭐
│   │   └── graphrag_wrapper.py       # GraphRAG 包装模块 ⭐
│   └── ubml_graphrag/
│       ├── settings.yaml             # GraphRAG 配置 ⭐
│       ├── prompts/                  # 中文提示词模板
│       │   ├── entity_extraction.txt
│       │   ├── community_report.txt
│       │   └── ...
│       ├── cache/                    # 缓存目录（自动生成）
│       │   ├── *.db                  # SQLite 缓存
│       │   └── *.json                # JSON 缓存
│       └── output/                   # 索引输出目录（自动生成）
│           └── <timestamp>/
│               └── artifacts/
│                   ├── entities.parquet          [597 个实体]
│                   ├── relationships.parquet     [1122 个关系]
│                   ├── documents.parquet         [55 个文档]
│                   ├── text_units.parquet        [文本块]
│                   ├── communities.parquet       [103 个社区]
│                   ├── community_reports.parquet [社区摘要]
│                   └── lancedb/                  [向量数据库]
│                       └── default/
│                           ├── entity_description.lance
│                           ├── text_unit_text.lance
│                           └── community_full_content.lance
├── schemas/                          # UBML Schema 源文件
│   ├── button.schema.json
│   ├── data-grid.schema.json
│   └── ...
├── references/                       # 参考文档源文件
│   ├── button/
│   │   └── index.md
│   ├── data-grid/
│   │   └── index.md
│   └── ...
├── docs/
│   ├── ARCHITECTURE.md               # 架构文档
│   ├── QUICKSTART.md                 # 快速开始
│   └── README_MCP_GRAPHRAG.md        # 本文档
├── requirements.txt                  # Python 依赖
└── pyproject.toml                    # 项目配置
```

**关键目录说明**:
- **⭐ 标记**: 关键配置文件，需要手动配置或生成
- **自动生成**: `cache/` 和 `output/` 在首次构建时自动创建
- **Git 忽略**: `.env`, `.venv/`, `cache/`, `output/` 不提交到 Git

## 🔄 更新知识库

当你修改了 `schemas/` 或 `references/` 后：

```powershell
# 增量更新（推荐，利用缓存）
python build_knowledge_graph.py

# 预期时间: 5-10 分钟（利用缓存）
```

### 完全重建（每周一次）

清理缓存后完全重建，确保索引一致性：

```powershell
# 1. 清理缓存
Remove-Item -Recurse src/ubml_graphrag/cache -Force

# 2. 重建索引
python build_knowledge_graph.py

# 预期时间: 10-20 分钟（无缓存）
```

### 重启 MCP Server

更新索引后需要重启 VSCode 以加载新索引：

```powershell
# 在 VSCode 中按 Ctrl+Shift+P
# 输入 "Reload Window" 并回车
```

### 构建过程详解

```mermaid
graph TD
    A[开始构建] --> B[读取 references/ 文档]
    B --> C[GraphRAG 实体提取]
    C --> D[GraphRAG 关系识别]
    D --> E[社区检测聚类]
    E --> F[生成向量嵌入]
    F --> G[存储到 LanceDB]
    G --> H[生成社区摘要]
    H --> I[构建完成]
    
    style I fill:#90EE90
```

**构建步骤**:
1. **文档读取**: 扫描 `references/` 下所有 Markdown 文件
2. **实体提取**: 使用 qwen-max 提取组件、属性、事件实体
3. **关系识别**: 识别实体间的语义关系（belongs_to, uses, extends 等）
4. **社区检测**: Leiden 算法将实体聚类为社区（103 个）
5. **向量嵌入**: 使用 text-embedding-v4 生成 1536 维向量
6. **存储**: 保存到 LanceDB 向量数据库
7. **摘要生成**: 为每个社区生成描述性摘要

## 📊 MCP 工具完整列表

### 1. GraphRAG 搜索工具（4 个）

| 工具名称 | 说明 | 参数 | 性能 |
|---------|------|------|------|
| `search_ubml_local` | 向量相似度检索 | `query: str`, `top_k: int = 5` | 30-50s |
| `search_ubml_global` | 知识图谱全局查询 | `query: str` | 50-80s |
| `get_knowledge_base_status` | 获取索引状态和统计 | 无 | < 1s |
| `build_knowledge_base` | 重建知识图谱索引 | 无 | 10-20 min |

**使用建议**:
- **Local Search**: 适合具体问题（属性、API、配置项）
- **Global Search**: 适合宏观问题（分类、架构、趋势）

### 2. Schema 管理工具（4 个）

| 工具名称 | 说明 | 参数 | 返回 |
|---------|------|------|------|
| `list_schema_files` | 列出所有 Schema 文件 | `pattern: str = None` | 文件名列表 |
| `read_schema_file` | 读取 Schema 文件内容 | `filename: str` | JSON Schema |
| `validate_json` | 验证 JSON 实例 | `schema_name: str`, `instance: dict` | 验证结果 |
| `search_schemas` | 搜索 Schema 文件 | `query: str`, `top_k: int = 5` | 匹配列表 |

**使用场景**:
- **validate_json**: 验证组件配置是否符合规范
- **search_schemas**: 快速找到相关 Schema（基于文件名和关键字）

### 3. 参考文档工具（2 个）

| 工具名称 | 说明 | 参数 | 返回 |
|---------|------|------|------|
| `list_references` | 列出所有参考文档 | `pattern: str = None` | 文档路径列表 |
| `read_reference` | 读取参考文档内容 | `path: str` | Markdown 内容 |

**文档路径格式**:
```
"button/index.md"          # button 组件文档
"data-grid/index.md"       # data-grid 组件文档
"tabs/index.md"            # tabs 组件文档
```

### 工具调用示例

#### 在 Python 中调用（开发调试）
```python
# search_ubml_local
from nl2dsl_mas.graphrag_wrapper import run_graphrag_query
result = run_graphrag_query("button disabled 属性", method="local", top_k=5)
print(result["response"])

# validate_json
from nl2dsl_mas.ubml import mcp
result = mcp.call_tool("validate_json", {
    "schema_name": "button",
    "instance": {"id": "btn1", "type": "button", "text": "提交"}
})
print(result)
```

#### 在 VSCode Copilot 中调用（用户使用）
```
用户: "使用 search_ubml_local 查询 data-grid 的 columns 属性"
Copilot: [自动调用 MCP Tool 并返回结果]

用户: "验证这个配置是否符合 button Schema: {...}"
Copilot: [调用 validate_json 并返回验证结果]
```

## 🐛 故障排查

### 问题 1: 查询总是超时

**症状**:
- MCP Tool 调用 5 分钟后超时
- Copilot 返回 "Request timeout"
- VSCode Output 没有响应日志

**原因**:
1. `.env` 文件未加载
2. `DASHSCOPE_API_KEY` 未设置
3. API Key 配额超限
4. 网络无法访问百炼 API

**排查步骤**:

```powershell
# 1. 验证 .env 文件存在
Get-Content .env
# 预期输出: DASHSCOPE_API_KEY=sk-...

# 2. 检查网络连接
Test-NetConnection dashscope.aliyuncs.com -Port 443
# 预期输出: TcpTestSucceeded : True

# 3. 手动测试 graphrag 命令
.\.venv\Scripts\graphrag.exe query `
  --root src/ubml_graphrag `
  --method local `
  --query "test"
# 预期: 30-50 秒后返回结果

# 4. 查看 MCP Server 日志
# VSCode → Output → GitHub Copilot Chat
# 查找: "[ERROR]" 或 "timeout"
```

**解决方案**:
```powershell
# 方案 1: 确保 .env 在项目根目录
Move-Item src/ubml_graphrag/.env . -Force

# 方案 2: 检查 API Key 配额
# 访问: https://dashscope.console.aliyun.com/

# 方案 3: 重启 VSCode
# Ctrl+Shift+P → Reload Window
```

---

### 问题 2: subprocess 阻塞不返回

**症状**:
- `search_ubml_local` 调用后进程挂起
- 没有超时也没有错误
- CPU 使用率为 0

**原因**:
`graphrag.exe` subprocess 在等待 stdin 输入

**解决方案**:
确认 `src/nl2dsl_mas/graphrag_wrapper.py` 中有此修复：

```python
# 确认此行存在
result = subprocess.run(
    cmd,
    stdin=subprocess.DEVNULL,  # ✅ 防止阻塞
    capture_output=True,
    text=True,
    timeout=300,
    env=os.environ.copy(),
    cwd=str(_GRAPHRAG_ROOT),
)
```

---

### 问题 3: GraphRAG 索引不存在

**症状**:
```
ERROR: GraphRAG index not found
FileNotFoundError: src/ubml_graphrag/output/.../artifacts/entities.parquet
```

**原因**:
未构建索引或索引文件被删除

**解决方案**:
```powershell
# 重新构建索引
python build_knowledge_graph.py

# 等待构建完成（10-20 分钟）
# 验证文件存在
ls src/ubml_graphrag/output/*/artifacts/entities.parquet
```

---

### 问题 4: API 认证失败

**症状**:
```
ERROR: 401 Unauthorized
或
ERROR: 403 Forbidden
```

**原因**:
- API Key 无效或过期
- API Key 未开通 qwen-max 或 text-embedding-v4

**解决方案**:
```powershell
# 1. 验证 API Key 格式
Get-Content .env
# 应该是: DASHSCOPE_API_KEY=sk-...（以 sk- 开头）

# 2. 测试 API Key
$headers = @{ "Authorization" = "Bearer sk-your-key-here" }
Invoke-RestMethod -Uri "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation" -Headers $headers -Method Get

# 3. 访问百炼控制台检查权限
# https://dashscope.console.aliyun.com/
```

---

### 问题 5: MCP Server 无法启动

**症状**:
- VSCode 重启后没有 MCP 日志
- Copilot 无法识别 UBML 工具

**原因**:
- `.vscode/mcp.json` 配置错误
- `command` 路径不正确
- `ubml.py` 有语法错误

**排查步骤**:

```powershell
# 1. 验证 mcp.json 配置
Get-Content .vscode\mcp.json

# 2. 验证 Python 路径是否正确
.\.venv\Scripts\python.exe --version
# 预期输出: Python 3.10.x 或更高

# 3. 手动运行 MCP Server（开发模式）
.\.venv\Scripts\python.exe src/nl2dsl_mas/ubml.py
# 预期: 日志输出到控制台

# 4. 检查语法错误
.\.venv\Scripts\python.exe -m py_compile src/nl2dsl_mas/ubml.py
# 无输出表示没有语法错误
```

**解决方案**:
```powershell
# 方案 1: 重新生成 mcp.json
@"
{
  "servers": {
    "ubml-mcp": {
      "type": "stdio",
      "command": "$PWD\.venv\Scripts\python.exe",
      "args": ["src/nl2dsl_mas/ubml.py"],
      "cwd": "$PWD"
    }
  }
}
"@ | Out-File .vscode\mcp.json -Encoding UTF8 -Force

# 方案 2: 重启 VSCode
# Ctrl+Shift+P → Reload Window

# 方案 3: 查看 VSCode 日志
# Help → Toggle Developer Tools → Console
```

---

### 问题 6: 编码错误

**症状**:
```
UnicodeDecodeError: 'utf-8' codec can't decode byte...
或
UnicodeEncodeError: 'ascii' codec can't encode character...
```

**原因**:
Markdown 文件编码不是 UTF-8-sig

**解决方案**:
```powershell
# 检查文件编码
Get-Content references/button/index.md -Encoding UTF8 -Raw

# 批量转换编码
Get-ChildItem -Path references -Recurse -Filter *.md | ForEach-Object {
    $content = Get-Content $_.FullName -Raw -Encoding UTF8
    $content | Out-File $_.FullName -Encoding UTF8 -Force
}

# 重建索引
python build_knowledge_graph.py
```

---

### 问题 7: 向量存储损坏

**症状**:
```
ERROR: Failed to read LanceDB
或
ERROR: Table not found
```

**原因**:
LanceDB 向量数据库文件损坏

**解决方案**:
```powershell
# 删除向量数据库
Remove-Item -Recurse src/ubml_graphrag/output -Force

# 重建索引
python build_knowledge_graph.py
```

---

## 🔍 调试技巧

### 1. 启用详细日志

编辑 `src/nl2dsl_mas/ubml.py`:
```python
import logging
logging.basicConfig(
    level=logging.DEBUG,  # 改为 DEBUG 级别
    format='[%(asctime)s] %(levelname)s %(name)s: %(message)s'
)
```

### 2. 查看 MCP Server 日志

```powershell
# VSCode Output 面板
# 1. Ctrl+Shift+U 打开 Output
# 2. 选择 "GitHub Copilot Chat" 通道
# 3. 查看 MCP Server 日志
```

### 3. 手动测试 GraphRAG CLI

```powershell
# 测试 Local Search
.\.venv\Scripts\graphrag.exe query `
  --root src/ubml_graphrag `
  --method local `
  --query "button disabled 属性"

# 测试 Global Search
.\.venv\Scripts\graphrag.exe query `
  --root src/ubml_graphrag `
  --method global `
  --query "UBML 组件分类"
```

### 4. 检查索引文件

```powershell
# 检查实体数量
$entities = Import-Csv "src/ubml_graphrag/output/*/artifacts/entities.parquet"
$entities.Count  # 应该是 597

# 检查向量存储
ls src/ubml_graphrag/output/*/artifacts/lancedb/default/*.lance
```

---

## 📈 性能优化建议

### 1. 调整并发配置

编辑 `src/ubml_graphrag/settings.yaml`:
```yaml
models:
  default_chat_model:
    concurrent_requests: 20  # 提高并发（需确保 API 配额支持）
    tokens_per_minute: 120000  # 翻倍配额
```

### 2. 使用缓存

```powershell
# 增量更新时保留缓存
python build_knowledge_graph.py

# 每周清理一次缓存
Remove-Item -Recurse src/ubml_graphrag/cache -Force
python build_knowledge_graph.py
```

### 3. 减少文档分块大小

```yaml
chunks:
  size: 800  # 减少到 800 字符（更快但精度降低）
  overlap: 50  # 减少重叠
```

---

## ❓ 常见问题 FAQ

**Q: 其他团队成员如何使用？**
A: 需要：1) 克隆仓库 2) 配置 `.env` 3) 构建索引 4) 配置 `.vscode/mcp.json` 5) 重启 VSCode

**Q: 索引文件为什么不在 Git 中？**
A: 体积大（150-450 MB）、快速重建（10-20 分钟）、个性化（不同 API Key 可能略有差异）

**Q: Local Search 和 Global Search 有什么区别？**
A: 
- **Local**: 向量相似度检索，精确匹配，适合具体问题
- **Global**: 知识图谱社区分析，综合理解，适合宏观问题

**Q: 支持其他 MCP 客户端吗？**
A: 是的，支持 Claude Desktop、Cursor（需 MCP 插件）和任何 stdio MCP 客户端

**Q: 如何更换为其他 LLM？**
A: 编辑 `settings.yaml`，更改 `model` 和 `api_base` 为 OpenAI 兼容的 API

---

## 📚 参考资料

### 官方文档
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag) - 知识图谱引擎
- [FastMCP](https://github.com/jlowin/fastmcp) - MCP 服务器框架
- [阿里云百炼](https://help.aliyun.com/zh/model-studio/) - DashScope API 文档
- [Model Context Protocol](https://modelcontextprotocol.io/) - MCP 协议规范

### 项目文档
- [ARCHITECTURE.md](ARCHITECTURE.md) - 系统架构和技术细节
- [QUICKSTART.md](QUICKSTART.md) - 快速开始指南
- [DEPLOYMENT.md](DEPLOYMENT.md) - 部署和生产环境配置

### 技术博客
- [GraphRAG 知识图谱原理](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)
- [MCP 协议介绍](https://modelcontextprotocol.io/introduction)
- [LanceDB 向量数据库](https://lancedb.github.io/lancedb/)

---

**文档版本**: v2.0  
**最后更新**: 2025-01-17  
**维护者**: nl2dsl_mas Team  
**支持**: 如有问题，请查看 [ARCHITECTURE.md](ARCHITECTURE.md) 或提交 Issue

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


**享受使用 UBML MCP Server with GraphRAG！** 🎉
