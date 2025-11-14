# UBML GraphRAG 架构说明

## 整体架构图

```mermaid
graph TB
    subgraph "AI 客户端层"
        A[VSCode with GitHub Copilot]
        B[Cursor Editor]
        C[其他 MCP 客户端]
    end
    
    subgraph "MCP 协议层"
        D[MCP Protocol<br/>stdio 通信]
    end
    
    subgraph "MCP Server 层 - ubml.py"
        E[FastMCP Server]
        E --> F[GraphRAG Tools]
        E --> G[Schema Tools]
        E --> H[Reference Tools]
        E --> I[Resources]
        E --> J[Prompts]
        
        F --> F1[search_ubml_local<br/>向量检索]
        F --> F2[search_ubml_global<br/>知识图谱查询]
        F --> F3[get_knowledge_base_status<br/>状态查询]
        F --> F4[build_knowledge_base<br/>重建索引]
        
        G --> G1[list_schema_files<br/>列出 Schema]
        G --> G2[read_schema_file<br/>读取 Schema]
        G --> G3[validate_json<br/>JSON 验证]
        G --> G4[search_schemas<br/>搜索 Schema]
        
        H --> H1[list_references<br/>列出文档]
        H --> H2[read_reference<br/>读取文档]
    end
    
    subgraph "GraphRAG 集成层"
        K[graphrag_wrapper.py]
        K --> K1[ensure_graphrag_initialized<br/>检查索引]
        K --> K2[run_graphrag_query<br/>执行查询]
        K --> K3[build_graphrag_index<br/>构建索引]
        K --> K4[get_index_stats<br/>统计信息]
    end
    
    subgraph "GraphRAG CLI 层"
        L[graphrag.exe<br/>subprocess 调用]
        L --> L1[graphrag query<br/>--method local]
        L --> L2[graphrag query<br/>--method global]
        L --> L3[graphrag index<br/>构建索引]
    end
    
    subgraph "数据存储层 - src/ubml_graphrag/"
        M[输入数据 input/]
        N[GraphRAG 索引 output/]
        O[向量数据库 LanceDB]
        P[缓存 cache/]
        
        M --> M1[Markdown 文档<br/>从 schemas/ 转换]
        M --> M2[参考文档<br/>从 references/ 复制]
        
        N --> N1[entities.parquet<br/>597 个实体]
        N --> N2[relationships.parquet<br/>1122 个关系]
        N --> N3[documents.parquet<br/>55 个文档]
        N --> N4[communities.parquet<br/>社区检测结果]
        N --> N5[community_reports.parquet<br/>社区摘要]
        
        O --> O1[entity embeddings<br/>text-embedding-v4]
        O --> O2[document embeddings<br/>1536 维向量]
    end
    
    subgraph "源数据层"
        Q[schemas/]
        R[references/]
        Q --> Q1[60+ JSON Schema 文件]
        R --> R1[组件参考文档 Markdown]
    end
    
    subgraph "配置层"
        S[settings.yaml<br/>GraphRAG 配置]
        T[.env<br/>API Key]
        U[prompts/<br/>中文提示词]
        
        S --> S1[模型: qwen-max]
        S --> S2[嵌入: text-embedding-v4]
        S --> S3[DashScope API]
        
        U --> U1[extract_graph.txt<br/>实体提取]
        U --> U2[local_search_system_prompt.txt]
        U --> U3[global_search_*.txt]
    end
    
    A & B & C --> D
    D --> E
    E --> K
    K --> L
    L --> N
    L --> O
    N -.读取.-> K
    O -.读取.-> K
    M -.读取.-> L
    P -.缓存.-> L
    Q & R -.构建时.-> M
    S & T & U -.配置.-> L
    
    style A fill:#e1f5ff
    style E fill:#fff3e0
    style K fill:#f3e5f5
    style L fill:#e8f5e9
    style N fill:#fce4ec
    style O fill:#fff9c4
```

## 系统架构说明

### 1. 四层架构模型

```
┌──────────────────────────────────────────────────────────────┐
│  客户端层 (Client Layer)                                      │
│  - VSCode + GitHub Copilot                                   │
│  - Cursor Editor                                             │
│  - 通过 stdio 与 MCP Server 通信                             │
└──────────────────────────────────────────────────────────────┘
                           ↕ MCP Protocol (stdio)
┌──────────────────────────────────────────────────────────────┐
│  MCP Server 层 (Server Layer)                                │
│  - ubml.py: FastMCP 服务器                                   │
│  - 10 个工具 (Tools)                                         │
│  - 5 个资源 (Resources)                                      │
│  - 2 个提示模板 (Prompts)                                    │
└──────────────────────────────────────────────────────────────┘
                           ↕ Python API
┌──────────────────────────────────────────────────────────────┐
│  GraphRAG 集成层 (Integration Layer)                         │
│  - graphrag_wrapper.py: 封装 GraphRAG 调用                  │
│  - subprocess 管理                                           │
│  - 错误处理和重试                                            │
└──────────────────────────────────────────────────────────────┘
                           ↕ subprocess + env
┌──────────────────────────────────────────────────────────────┐
│  GraphRAG 引擎层 (Engine Layer)                              │
│  - graphrag.exe CLI                                          │
│  - 阿里云百炼 LLM (qwen-max)                                 │
│  - 阿里云百炼 Embedding (text-embedding-v4)                  │
│  - LanceDB 向量数据库                                        │
└──────────────────────────────────────────────────────────────┘
```

---

## 数据流详解

### 1. 知识库构建流程

```mermaid
sequenceDiagram
    participant User
    participant BuildScript as build_knowledge_graph.py
    participant Schemas as schemas/*.schema.json
    participant Refs as references/*.md
    participant Input as input/
    participant GraphRAG as graphrag CLI
    participant API as 阿里云百炼 API
    participant Output as output/
    
    User->>BuildScript: 运行构建脚本
    BuildScript->>Schemas: 读取 Schema 文件
    Schemas-->>BuildScript: 返回 JSON 定义
    BuildScript->>BuildScript: 转换为 Markdown
    BuildScript->>Input: 写入 Markdown 文档
    
    BuildScript->>Refs: 复制参考文档
    Refs-->>Input: 复制完成
    
    BuildScript->>GraphRAG: 调用 graphrag index
    GraphRAG->>Input: 读取所有文档
    
    loop 文档处理
        GraphRAG->>GraphRAG: 分块 (1200 chars)
        GraphRAG->>API: 请求文本嵌入
        API-->>GraphRAG: 返回向量 (1536 维)
        GraphRAG->>API: 请求实体提取
        API-->>GraphRAG: 返回实体和关系
    end
    
    GraphRAG->>GraphRAG: 社区检测
    GraphRAG->>API: 生成社区摘要
    API-->>GraphRAG: 返回摘要
    
    GraphRAG->>Output: 写入索引文件
    Output-->>BuildScript: 构建完成
    BuildScript-->>User: 显示统计信息<br/>597 实体, 1122 关系, 55 文档
```

### 2. 索引数据结构

```
src/ubml_graphrag/output/
├── entities.parquet              [597 个实体]
│   ├── id: string               (实体唯一标识)
│   ├── name: string             (实体名称，如 "button", "disabled")
│   ├── type: string             (类型: component, property, event)
│   ├── description: string      (实体描述)
│   └── text_unit_ids: list      (来源文本块 ID)
│
├── relationships.parquet         [1122 个关系]
│   ├── source: string           (源实体 ID)
│   ├── target: string           (目标实体 ID)
│   ├── description: string      (关系描述)
│   ├── weight: float            (关系强度 1-10)
│   └── text_unit_ids: list      (来源文本块 ID)
│
├── documents.parquet             [55 个文档]
│   ├── id: string               (文档 ID)
│   ├── title: string            (文档标题)
│   ├── raw_content: string      (原始内容)
│   └── text_units: list         (包含的文本块)
│
├── text_units.parquet            [文本块]
│   ├── id: string               (文本块 ID)
│   ├── text: string             (文本内容)
│   ├── document_id: string      (所属文档)
│   ├── n_tokens: int            (Token 数量)
│   └── embedding: list[float]   (向量表示, 1536 维)
│
├── communities.parquet           [103 个社区]
│   ├── id: string               (社区 ID)
│   ├── level: int               (层级 0-2)
│   ├── title: string            (社区标题)
│   └── entity_ids: list         (包含的实体)
│
├── community_reports.parquet     [社区摘要]
│   ├── community_id: string     (社区 ID)
│   ├── title: string            (摘要标题)
│   ├── summary: string          (摘要内容)
│   ├── findings: list           (关键发现)
│   └── rating: float            (重要性评分)
│
└── lancedb/                      [向量数据库]
    └── default/
        ├── entity_description.lance
        ├── text_unit_text.lance
        └── community_full_content.lance
```

### 3. Local Search 查询流程（向量检索）

```mermaid
sequenceDiagram
    participant User as Copilot 用户
    participant MCP as MCP Server
    participant Wrapper as graphrag_wrapper.py
    participant CLI as graphrag.exe
    participant LanceDB as LanceDB 向量库
    participant API as 阿里云百炼 API
    
    User->>MCP: search_ubml_local("button-edit 属性")
    MCP->>Wrapper: run_graphrag_query(query, "local")
    Wrapper->>Wrapper: 检查索引是否存在
    Wrapper->>CLI: subprocess.run([graphrag, query, ...])
    
    CLI->>API: 请求查询文本嵌入
    API-->>CLI: 返回查询向量 
    
    CLI->>LanceDB: 向量相似度搜索
    LanceDB-->>CLI: 返回 Top-K 文本块
    
    CLI->>CLI: 构建上下文 prompt
    CLI->>API: 调用 LLM 生成答案
    API-->>CLI: 返回结构化答案
    
    CLI-->>Wrapper: stdout 返回结果
    Wrapper-->>MCP: JSON 响应
    MCP-->>User: 显示答案
    
    Note over CLI,API: 耗时约 30-50 秒<br/>主要在 LLM 调用
```

### 4. Global Search 查询流程（知识图谱查询）

```mermaid
sequenceDiagram
    participant User as Copilot 用户
    participant MCP as MCP Server
    participant Wrapper as graphrag_wrapper.py
    participant CLI as graphrag.exe
    participant Graph as 知识图谱
    participant API as 阿里云百炼 API
    
    User->>MCP: search_ubml_global("UBML 组件架构")
    MCP->>Wrapper: run_graphrag_query(query, "global")
    Wrapper->>CLI: subprocess.run([graphrag, query, ...])
    
    CLI->>Graph: 读取社区摘要
    Graph-->>CLI: 返回相关社区列表
    
    loop Map 阶段 (每个社区)
        CLI->>API: 基于社区摘要生成中间答案
        API-->>CLI: 返回中间答案
    end
    
    CLI->>CLI: 收集所有中间答案
    CLI->>API: Reduce 阶段合并答案
    API-->>CLI: 返回最终综合答案
    
    CLI-->>Wrapper: stdout 返回结果
    Wrapper-->>MCP: JSON 响应
    MCP-->>User: 显示综合答案
    
    Note over CLI,API: 耗时约 50-80 秒<br/>多次 LLM 调用
```

---

## 核心组件详解

### 1. MCP Server (ubml.py)

**职责**: 
- 提供标准化的 MCP 协议接口
- 通过 stdio 与客户端通信
- 调用 graphrag_wrapper 执行查询
- 直接访问 Schema 和 Reference 文件
- 加载 .env 环境变量（DASHSCOPE_API_KEY）

**关键代码**:
```python
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# 加载环境变量（确保 DASHSCOPE_API_KEY 可用）
load_dotenv(Path(__file__).parents[2] / ".env")

# 创建 FastMCP 服务器实例
mcp = FastMCP(name="UBML MCP Server")

# GraphRAG 工具
@mcp.tool()
def search_ubml_local(query: str, top_k: int = 5) -> str:
    """向量检索，基于语义相似度"""
    result = run_graphrag_query(query, method="local", top_k=top_k)
    return json.dumps(result, ensure_ascii=False, indent=2)

@mcp.tool()
def search_ubml_global(query: str) -> str:
    """知识图谱查询，基于关系推理"""
    result = run_graphrag_query(query, method="global")
    return json.dumps(result, ensure_ascii=False, indent=2)

# Schema 工具
@mcp.tool()
def read_schema_file(filename: str) -> dict:
    """读取 Schema 文件"""
    data = _load_json_safe(_SCHEMAS_DIR, filename)
    return {"schema": data, "metadata": {...}}

# 资源
@mcp.resource("ubml://knowledge-base/status")
def resource_kb_status() -> str:
    """知识库状态资源"""
    return get_knowledge_base_status()

# Prompt 模板
@mcp.prompt(title="Search UBML Components")
def prompt_search_ubml() -> str:
    return "Search UBML component documentation using GraphRAG..."

# 启动入口
if __name__ == "__main__":
    mcp.run()  # stdio 模式启动
```

**关键特性**:
- **环境变量加载**: 启动时自动加载 `.env` 文件
- **日志记录**: DEBUG 级别日志用于故障排查
- **错误处理**: 捕获并返回详细错误信息
- **类型安全**: 使用 Python 类型提示

### 2. GraphRAG Wrapper (graphrag_wrapper.py)

**职责**:
- 封装 GraphRAG CLI 调用
- 管理 subprocess 生命周期
- 处理超时和错误
- 提供统一的 Python API

**关键代码**:
```python
import subprocess
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def run_graphrag_query(query: str, method: str = "local", **kwargs) -> dict:
    """运行 GraphRAG 查询"""
    # 1. 检查索引是否存在
    status = ensure_graphrag_initialized()
    if not status["index_exists"]:
        return {"success": False, "error": "Index not found"}
    
    # 2. 使用虚拟环境中的 graphrag 命令
    venv_graphrag = Path(sys.executable).parent / "graphrag.exe"
    graphrag_cmd = str(venv_graphrag)
    
    # 3. 构建命令
    cmd = [
        graphrag_cmd,
        "query",
        "--root", str(_GRAPHRAG_ROOT),
        "--method", method,
        "--query", query,
    ]
    if method == "local" and "top_k" in kwargs:
        cmd.extend(["--community-level", str(kwargs["top_k"])])
    
    logger.debug(f"Running: {cmd}")
    
    # 4. 执行 subprocess（关键：stdin=DEVNULL 防止阻塞）
    result = subprocess.run(
        cmd,
        stdin=subprocess.DEVNULL,  # 防止等待 stdin 输入
        capture_output=True,
        text=True,
        timeout=300,  # 5 分钟超时
        env=os.environ.copy(),  # 继承环境变量（包括 API Key）
        cwd=str(_GRAPHRAG_ROOT),  # 设置工作目录
    )
    
    # 5. 处理结果
    if result.returncode != 0:
        return {"success": False, "error": result.stderr}
    
    return {
        "success": True,
        "query": query,
        "method": method,
        "response": result.stdout.strip(),
    }
```

**关键技术点**:
- **stdin=subprocess.DEVNULL**: 解决 Windows 下 subprocess 阻塞问题
- **env=os.environ.copy()**: 继承环境变量，确保 API Key 可用
- **cwd 设置**: 确保 graphrag 能找到 settings.yaml
- **详细日志**: 记录命令、耗时、stdout/stderr 片段

### 3. GraphRAG 索引结构

**实际文件结构**（当前版本）:
```
src/ubml_graphrag/output/
├── entities.parquet              # 597 个实体
├── relationships.parquet         # 1122 个关系
├── documents.parquet             # 55 个文档
├── text_units.parquet            # 文本块
├── communities.parquet           # 103 个社区
├── community_reports.parquet     # 社区摘要
└── lancedb/                      # 向量索引
    └── default/
        ├── default-entity-description.lance
        ├── default-text_unit-text.lance
        └── default-community-full_content.lance
```

**关键概念**:
- **Entity (实体)**: UBML 组件、属性、事件（如 "button", "disabled", "onClick"）
- **Relationship (关系)**: 实体间的语义关系（如 "button HAS_PROPERTY disabled"）
- **Community (社区)**: 通过图算法检测的语义相关实体集群
- **Text Unit (文本块)**: 原始文档的分块片段（1200 字符/块，100 字符重叠）
- **Embedding (嵌入)**: 向量表示，用于相似度搜索

### 4. 阿里云百炼集成

#### 向量模型: text-embedding-v4
```yaml
default_embedding_model:
  type: embedding
  model_provider: openai  # 使用 OpenAI 兼容接口
  model: text-embedding-v4
  api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
  auth_type: api_key
  api_key: ${DASHSCOPE_API_KEY}  # 从环境变量读取
  concurrent_requests: 10
  max_batch_size: 10  # 百炼限制每批最多 10 个
```

**特点**:
- **中文优化**: 专为中文语义理解设计
- **向量维度**: 1536 维（与 OpenAI text-embedding-3-small 相同）
- **最大 Token**: 8192 tokens/请求
- **批量处理**: 支持批量嵌入，最多 10 个/批

#### 大语言模型: qwen-max
```yaml
default_chat_model:
  type: chat
  model_provider: openai  # 使用 OpenAI 兼容接口
  model: qwen-max
  api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
  auth_type: api_key
  api_key: ${DASHSCOPE_API_KEY}
  model_supports_json: false  # JSON 模式有 bug，禁用
  concurrent_requests: 10
  tokens_per_minute: 60000
  requests_per_minute: 60
```

**用途**:
- **实体提取**: 从文档中提取组件、属性、事件实体
- **关系识别**: 识别实体间的语义关系
- **社区摘要**: 为社区生成描述性摘要
- **查询生成**: 合成 Local Search 和 Global Search 的答案

**重要配置**:
- `model_supports_json: false`: qwen-max 的 JSON 模式有字段名转换 bug，必须禁用
- `max_batch_size: 10`: 百炼 API 限制每批最多 10 个请求
- `encoding_model: cl100k_base`: 使用 OpenAI 兼容的 Token 计数

---

## 性能优化

### 1. 并发控制策略

```yaml
# settings.yaml
models:
  default_chat_model:
    concurrent_requests: 10      # 同时最多 10 个请求
    tokens_per_minute: 60000     # 每分钟 6 万 Token
    requests_per_minute: 60      # 每分钟 60 个请求
    async_mode: threaded         # 使用线程池并发
    retry_strategy: exponential_backoff
    max_retries: 5               # 最多重试 5 次
```

**优化原理**:
- **线程池**: 使用 Python threading 实现并发
- **指数退避**: 请求失败后等待时间翻倍重试
- **速率限制**: 自动限流避免超出百炼 API 配额

### 2. 缓存机制

```
src/ubml_graphrag/cache/
├── *.db                  # SQLite 缓存数据库
└── *.json                # JSON 格式缓存文件
```

**缓存内容**:
- **Embedding 缓存**: 相同文本的向量只计算一次
- **LLM 响应缓存**: 相同 prompt 的响应直接返回
- **提取结果缓存**: 实体和关系提取结果持久化

**缓存效果**:
- **首次构建**: 10-20 分钟（无缓存）
- **增量更新**: 5-10 分钟（利用缓存）
- **重建索引**: 8-15 分钟（部分缓存）

### 3. 文档分块策略

```yaml
chunks:
  size: 1200              # 每块 1200 字符
  overlap: 100            # 块间重叠 100 字符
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

**优化效果**:
- **上下文完整性**: 重叠确保语义不被切断
- **检索精度**: 小块提高相关性匹配
- **API 成本**: 平衡 Token 使用和检索质量

### 4. 查询性能指标

| 指标 | Local Search | Global Search |
|------|-------------|---------------|
| **平均耗时** | 30-50 秒 | 50-80 秒 |
| **API 调用** | 2-3 次 | 5-10 次 |
| **Token 消耗** | 1000-2000 | 3000-5000 |
| **结果准确性** | 高（精确匹配） | 中（综合理解） |
| **适用场景** | 具体问题 | 宏观问题 |

---

## 扩展性设计

### 1. 水平扩展能力

#### 多数据源支持
```bash
references/
├── ubml-components/        # UBML 组件文档
├── api-reference/          # API 参考文档
├── design-patterns/        # 设计模式文档
└── business-logic/         # 业务逻辑文档
```

**扩展步骤**:
1. 在 `references/` 下创建新目录
2. 添加 Markdown 文档
3. 运行 `python build_knowledge_graph.py` 重建索引
4. GraphRAG 自动发现并索引新文档

#### 多模型支持
```yaml
# settings.yaml - 可替换为其他兼容模型
models:
  embedding:
    model: text-embedding-v4           # 可换为 text-embedding-3-small
    api_base: https://api.openai.com/v1  # 可换为其他 OpenAI 兼容 API
  
  chat:
    model: qwen-max                    # 可换为 gpt-4, claude-3.5-sonnet
    api_base: https://api.openai.com/v1
```

### 2. 垂直扩展策略

#### 资源调优配置
```yaml
# 高性能配置（适用于大规模知识库）
models:
  default_chat_model:
    concurrent_requests: 20           # 并发提升至 20
    tokens_per_minute: 120000         # 翻倍 Token 配额
    requests_per_minute: 120          # 翻倍请求配额
  
  default_embedding_model:
    max_batch_size: 20                # 批量提升至 20
    concurrent_requests: 20
```

**注意事项**:
- 需确保百炼 API 配额支持更高并发
- 监控内存使用（大批量可能导致 OOM）
- 网络带宽需匹配高并发需求

### 3. 自定义 Prompt

编辑 `src/ubml_graphrag/prompts/*.txt`:
```
prompts/
├── entity_extraction.txt               # 实体提取提示
├── summarize_descriptions.txt          # 实体摘要提示
├── claim_extraction.txt                # 声明提取提示
├── community_report.txt                # 社区报告提示
└── ...
```

**中文 Prompt 示例**:
```txt
# entity_extraction.txt
从以下文档中提取组件、属性和事件的实体信息...

# community_report.txt
为以下UBML组件社区生成一份全面的摘要报告...
```

---

## 监控与调试

### 1. 日志系统架构

```mermaid
graph LR
    A[VSCode/Copilot] -->|stdio| B[ubml.py]
    B -->|logging.DEBUG| C[VSCode Output Panel]
    B -->|subprocess| D[graphrag.exe]
    D -->|stdout/stderr| C
    D -->|写入| E[src/ubml_graphrag/logs/]
```

#### 日志配置
```python
# ubml.py - MCP Server 日志
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='[%(asctime)s] %(levelname)s %(name)s: %(message)s'
)

# graphrag_wrapper.py - 子进程日志
logger = logging.getLogger(__name__)
logger.info(f"Starting subprocess.run: {' '.join(cmd)}")
logger.debug(f"Environment: {os.environ.get('DASHSCOPE_API_KEY', 'NOT SET')}")
```

#### 日志查看位置
- **MCP Server 日志**: VSCode → Output → GitHub Copilot Chat
- **GraphRAG 日志**: `src/ubml_graphrag/logs/*.log`
- **子进程输出**: stdout/stderr 实时输出到 VSCode

### 2. 状态监控工具

#### 使用 MCP Tool 监控
```python
# 在 VSCode Copilot 中调用
mcp_ubml-mcp_get_knowledge_base_status()
```

**返回信息**:
```json
{
  "indexed": true,
  "entity_count": 597,
  "relationship_count": 1122,
  "document_count": 55,
  "community_count": 103,
  "vector_stores": {
    "entity_description": "default-entity-description.lance",
    "text_units": "default-text_unit-text.lance",
    "community_content": "default-community-full_content.lance"
  }
}
```

#### 手动检查索引文件
```powershell
# 检查核心数据文件
ls src/ubml_graphrag/output/*/artifacts/*.parquet

# 输出示例
entities.parquet         # 597 rows
relationships.parquet    # 1122 rows
documents.parquet        # 55 rows
communities.parquet      # 103 rows
```

### 3. 常见问题排查

| 问题 | 症状 | 排查方法 |
|------|------|---------|
| **查询超时** | 5 分钟无响应 | 检查 `DASHSCOPE_API_KEY` 是否设置 |
| **subprocess 阻塞** | 进程挂起不返回 | 确认 `stdin=subprocess.DEVNULL` 已添加 |
| **API 认证失败** | 401/403 错误 | 检查 `.env` 文件和环境变量加载 |
| **向量存储缺失** | `FileNotFoundError` | 运行 `python build_knowledge_graph.py` |
| **编码错误** | `UnicodeDecodeError` | 确保所有 Markdown 文件为 UTF-8-sig |

---

## 最佳实践

### 1. 开发工作流

```bash
# ========== 步骤 1: 更新文档 ==========
# 添加新组件文档
New-Item -ItemType Directory -Path references/new-component
"# 新组件\n\n属性说明..." | Out-File references/new-component/index.md -Encoding UTF8

# ========== 步骤 2: 重建知识图谱 ==========
python build_knowledge_graph.py
# 输出: Processing 56 documents...
#       Extracted 605 entities, 1150 relationships

# ========== 步骤 3: 测试查询 ==========
.\.venv\Scripts\graphrag.exe query --root src/ubml_graphrag --method local --query "新组件的功能"

# ========== 步骤 4: 重启 MCP Server ==========
# 在 VSCode 中: Ctrl+Shift+P → Reload Window
```

### 2. 索引维护策略

#### 增量更新（推荐）
- **场景**: 修改少量文档（< 10 个）
- **操作**: 修改文档后运行 `python build_knowledge_graph.py`
- **优势**: 利用缓存，5-10 分钟完成
- **风险**: 可能有缓存不一致

#### 完全重建（每周一次）
```bash
# 清理缓存
Remove-Item -Recurse src/ubml_graphrag/cache -Force

# 重建索引
python build_knowledge_graph.py

# 验证结果
.\.venv\Scripts\graphrag.exe query --root src/ubml_graphrag --method local --query "测试查询"
```

### 3. 查询策略优化

| 查询类型 | 适用场景 | 示例 | 性能 |
|---------|---------|------|------|
| **Local Search** | 具体问题、属性查询 | "button 组件的 disabled 属性" | 30-50s |
| **Global Search** | 宏观问题、分类总结 | "UBML 有哪些布局组件" | 50-80s |
| **组合查询** | 复杂问题 | 先 Global 获取分类，再 Local 查询细节 | 80-130s |

#### 查询优化技巧
```python
# ✅ 好的 Local Search 查询
"button-edit 组件的 click 事件参数"
"data-grid 的 columns 属性配置"

# ✅ 好的 Global Search 查询
"UBML 组件按功能分类"
"所有表单输入组件的共同特点"

# ❌ 避免的查询
"组件"  # 太宽泛
"button 和 data-grid 和 tabs 的所有属性"  # 太复杂
```

### 4. API 额度管理

- **监控用量**: 百炼控制台查看调用统计
- **降低并发**: 接近限额时减少 `concurrent_requests`
- **批量处理**: 合并多个小文档减少请求次数
- **使用缓存**: 增量更新时利用缓存减少 API 调用

---

## 技术约束与限制

### 1. 编码要求
- **强制 UTF-8-sig**: 所有 Markdown 文档必须带 BOM
- **原因**: GraphRAG 0.3.0+ 对中文编码敏感
- **检查方法**: `Get-Content file.md -Encoding UTF8 -Raw`

### 2. API 配额限制
- **百炼 qwen-max**: 60,000 Token/分钟, 60 请求/分钟
- **百炼 embedding**: 10 个/批次, 8192 Token/请求
- **超限行为**: 自动重试（指数退避）

### 3. 查询超时设置
```python
# graphrag_wrapper.py
subprocess.run(
    cmd,
    timeout=300,  # 5 分钟超时
    stdin=subprocess.DEVNULL,  # 防止阻塞
)
```

### 4. Windows 路径处理
```python
# ✅ 正确写法
from pathlib import Path
path = Path(__file__).parent / "data" / "file.json"

# ❌ 错误写法
path = os.path.join(__file__, "..", "data", "file.json")  # 反斜杠问题
```

### 5. MCP 通信协议
- **模式**: stdio（标准输入输出）
- **协议**: JSON-RPC 2.0
- **传输**: VSCode 进程 ↔ Python 进程
- **限制**: 不支持 HTTP/WebSocket

---

## 故障排查清单

### 查询超时 Checklist
- [ ] `.env` 文件存在且包含 `DASHSCOPE_API_KEY`
- [ ] `ubml.py` 中 `load_dotenv()` 正确调用
- [ ] `graphrag_wrapper.py` 中 `stdin=subprocess.DEVNULL` 已添加
- [ ] `env=os.environ.copy()` 已添加到 `subprocess.run()`
- [ ] 网络可访问 `https://dashscope.aliyuncs.com`
- [ ] API Key 配额未超限

### 索引构建失败 Checklist
- [ ] 所有 Markdown 文件编码为 UTF-8-sig
- [ ] `settings.yaml` 配置正确
- [ ] `.env` 中 API Key 有效
- [ ] Python 版本 >= 3.10
- [ ] 已安装 `graphrag` 包: `pip install graphrag`

### MCP Server 无法启动 Checklist
- [ ] `.vscode/mcp.json` 配置正确
- [ ] `command` 指向虚拟环境的 `python.exe`
- [ ] `cwd` 设置为项目根目录
- [ ] VSCode 已重启（Reload Window）
- [ ] 检查 VSCode Output → GitHub Copilot Chat 的日志

---

## 参考资料

### 官方文档
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag) - GraphRAG 核心引擎
- [FastMCP](https://github.com/jlowin/fastmcp) - MCP 服务器框架
- [阿里云百炼](https://help.aliyun.com/zh/model-studio/) - DashScope API 文档
- [Model Context Protocol](https://modelcontextprotocol.io/) - MCP 协议规范

### 关键技术
- **知识图谱**: 实体-关系-社区三层结构
- **向量检索**: LanceDB + text-embedding-v4
- **RAG 增强**: Local Search (精确) + Global Search (综合)
- **MCP 集成**: VSCode/Copilot 原生支持

### 相关工具
- **Python**: 3.10+ (类型注解、pathlib)
- **PowerShell**: 7.x (跨平台脚本)
- **VSCode**: 最新版（MCP 支持）
- **graphrag CLI**: 0.3.0+（中文支持）

---

**架构版本**: v2.0  
**最后更新**: 2025-01-17  
**变更说明**: 添加完整架构图、序列图、性能指标和故障排查清单
