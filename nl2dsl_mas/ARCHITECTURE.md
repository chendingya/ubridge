# UBML GraphRAG 架构说明

## 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                    AI Agent / MCP Client                     │
│                  (Claude, GPT, 自定义 Agent)                 │
└────────────────────┬────────────────────────────────────────┘
                     │ MCP Protocol
                     │
┌────────────────────▼────────────────────────────────────────┐
│              UBML MCP Server (ubml.py)                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Tools (工具)                                         │  │
│  │  • search_ubml_local  (向量检索)                     │  │
│  │  • search_ubml_global (知识图谱查询)                 │  │
│  │  • list_ubml_schemas  (列出 Schema)                  │  │
│  │  • read_ubml_schema   (读取 Schema)                  │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Resources (资源)                                     │  │
│  │  • ubml://status      (知识库状态)                   │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Prompts (提示模板)                                   │  │
│  │  • generate_ubml_component                           │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴───────────┐
        │                        │
        ▼                        ▼
┌───────────────┐        ┌──────────────────┐
│ GraphRAG CLI  │        │  Direct Schema   │
│  (subprocess) │        │  File Access     │
└───────┬───────┘        └────────┬─────────┘
        │                         │
        │                         │
┌───────▼─────────────────────────▼──────────────────────────┐
│            UBML Knowledge Base (src/nl2dsl_mas/ubml_graphrag/)             │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Vector Index (LanceDB)                            │   │
│  │  • 向量数据库                                       │   │
│  │  • text-embedding-v4                               │   │
│  │  • 文档嵌入索引                                     │   │
│  └────────────────────────────────────────────────────┘   │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Knowledge Graph (output/)                         │   │
│  │  • 实体-关系图谱                                    │   │
│  │  • 社区检测结果                                     │   │
│  │  • 组件依赖关系                                     │   │
│  └────────────────────────────────────────────────────┘   │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Source Documents (input/)                         │   │
│  │  • Markdown 格式化文档                              │   │
│  │  • 来自 schemas/ (60+ 组件)                         │   │
│  │  • 来自 references/ (参考文档)                      │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────┘
                     ▲
                     │ Build Process
                     │
┌────────────────────┴────────────────────────────────────────┐
│           Build Pipeline (build_knowledge_graph.py)         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Step 1: Schema → Markdown                           │  │
│  │  • 读取 schemas/*.schema.json                        │  │
│  │  • 转换为结构化 Markdown                             │  │
│  │  • 提取属性、类型、约束                              │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Step 2: Import References                           │  │
│  │  • 复制 references/ 下的文档                         │  │
│  │  • 保留原始目录结构                                   │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Step 3: GraphRAG Indexing                           │  │
│  │  • 文档分块 (chunk_size=1200, overlap=100)          │  │
│  │  • 向量化 (百炼 text-embedding-v3)                   │  │
│  │  • 实体提取 (百炼 qwen-max)                          │  │
│  │  • 关系识别                                           │  │
│  │  • 社区检测                                           │  │
│  │  • 生成摘要                                           │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 数据流详解

### 1. 知识库构建流程

```
schemas/*.schema.json ─┐
                       │
                       ├─→ [Schema Parser] ─→ Markdown Docs
                       │
references/*.md ───────┘                           │
                                                   │
                                                   ▼
                                        src/nl2dsl_mas/ubml_graphrag/input/
                                                   │
                                                   │
                    ┌──────────────────────────────┘
                    │
                    ▼
          [GraphRAG Indexing Pipeline]
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
   Chunking    Embedding   Entity
  (分块处理)   (向量化)    Extraction
                             (实体提取)
        │           │           │
        └───────────┼───────────┘
                    │
                    ▼
           [Knowledge Graph]
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
    Vector      Relations   Communities
    Index       (关系图)    (社区检测)
        │           │           │
        └───────────┼───────────┘
                    │
                    ▼
            src/nl2dsl_mas/ubml_graphrag/output/
```

### 2. 查询处理流程

#### Local Search (向量检索)

```
用户查询
   │
   ▼
[Embedding]
   │ (百炼 text-embedding-v3)
   ▼
查询向量 (1536 维)
   │
   ▼
[Vector Search]
   │ (LanceDB 余弦相似度)
   ▼
Top-K 文档片段
   │
   ▼
[LLM Synthesis]
   │ (百炼 qwen-max)
   ▼
结构化答案
```

#### Global Search (知识图谱查询)

```
用户查询
   │
   ▼
[Community Selection]
   │ (选择相关社区)
   ▼
社区摘要 + 实体关系
   │
   ▼
[Map Phase]
   │ (每个社区生成中间答案)
   │ (百炼 qwen-max)
   ▼
中间答案列表
   │
   ▼
[Reduce Phase]
   │ (聚合多个答案)
   │ (百炼 qwen-max)
   ▼
最终综合答案
```

---

## 核心组件说明

### 1. MCP Server (ubml.py)

**职责**: 
- 提供标准化的 MCP 接口
- 调用 GraphRAG CLI 进行查询
- 管理 Schema 文件访问
- 生成智能 Prompt

**接口设计**:
```python
@ubml_mcp.tool()
def search_ubml_local(query: str, top_k: int = 5) -> str:
    """向量检索，基于语义相似度"""
    pass

@ubml_mcp.tool()
def search_ubml_global(query: str) -> str:
    """知识图谱查询，基于关系推理"""
    pass

@ubml_mcp.resource("ubml://status")
def get_knowledge_base_status() -> str:
    """获取知识库状态"""
    pass

@ubml_mcp.prompt()
def generate_ubml_component(...) -> List[Any]:
    """生成组件的智能提示"""
    pass
```

### 2. GraphRAG 索引

**存储结构**:
```
src/nl2dsl_mas/ubml_graphrag/output/
├── create_final_nodes.parquet         # 节点（实体）
├── create_final_relationships.parquet # 边（关系）
├── create_final_communities.parquet   # 社区
├── create_final_community_reports.parquet  # 社区摘要
├── create_final_text_units.parquet    # 文本块
└── lancedb/                           # 向量索引
    └── default/
        ├── entity_embedding.lance
        └── description_embedding.lance
```

**关键概念**:
- **Node (节点)**: UBML 组件、属性、概念
- **Edge (边)**: 组件间的依赖、继承、组合关系
- **Community (社区)**: 语义相关的组件集群
- **Text Unit (文本块)**: 原始文档的分块片段

### 3. 百炼集成

#### 向量模型: text-embedding-v3
```yaml
model: text-embedding-v3
api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
dimensions: 1536
max_tokens: 8192
```

**特点**:
- 专为中文优化
- 支持长文本
- 余弦相似度检索

#### 大语言模型: qwen-max
```yaml
model: qwen-max
api_base: https://dashscope.aliyuncs.com/compatible-mode/v1
context_window: 32K
supports_json: true
```

**用途**:
- 实体和关系提取
- 社区摘要生成
- 查询结果综合

---

## 性能优化

### 1. 并发控制

```yaml
# settings.yaml
concurrent_requests: 10  # 并发请求数
tokens_per_minute: 60000  # 每分钟 Token 限额
requests_per_minute: 60   # 每分钟请求限额
```

### 2. 缓存机制

```
src/nl2dsl_mas/ubml_graphrag/cache/
├── embeddings/        # 向量缓存
├── entities/          # 实体提取缓存
└── relationships/     # 关系提取缓存
```

### 3. 分块策略

```yaml
chunks:
  size: 1200           # 每块 1200 字符
  overlap: 100         # 重叠 100 字符
  group_by_columns: [id]  # 按文档 ID 分组
```

---

## 扩展性

### 1. 添加新组件

```bash
# 1. 添加 Schema 文件
schemas/new-component.schema.json

# 2. 重建索引
python build_knowledge_graph.py
```

### 2. 切换向量模型

编辑 `src/nl2dsl_mas/ubml_graphrag/settings.yaml`:
```yaml
default_embedding_model:
  model: text-embedding-v2  # 或其他模型
```

### 3. 自定义 Prompt

编辑 `src/nl2dsl_mas/ubml_graphrag/prompts/*.txt`:
- `extract_graph.txt` - 实体提取提示
- `local_search_system_prompt.txt` - Local Search 系统提示
- `global_search_map_system_prompt.txt` - Global Search Map 提示

---

## 监控和调试

### 1. 日志文件

```
src/nl2dsl_mas/ubml_graphrag/logs/
└── indexing-engine.log  # 索引构建日志
```

### 2. 状态检查

```python
# MCP Resource
ubml://status

# CLI 命令
graphrag query --root src/nl2dsl_mas/ubml_graphrag --method local --query "test"
```

### 3. 索引统计

```python
import pandas as pd

# 读取节点数据
nodes = pd.read_parquet("src/nl2dsl_mas/ubml_graphrag/output/create_final_nodes.parquet")
print(f"节点数量: {len(nodes)}")

# 读取关系数据
edges = pd.read_parquet("src/nl2dsl_mas/ubml_graphrag/output/create_final_relationships.parquet")
print(f"关系数量: {len(edges)}")
```

---

## 最佳实践

### 1. 查询优化

- **精确查询**: 使用 Local Search + 具体组件名
- **宏观查询**: 使用 Global Search + 描述性问题
- **结合使用**: 先 Local 再 Global，逐步深入

### 2. 知识库维护

- **定期更新**: Schema 变更后重建索引
- **增量更新**: 只修改部分文档时可使用缓存
- **版本管理**: 保留 `metadata.json` 追踪变更

### 3. API 额度管理

- **监控用量**: 百炼控制台查看调用统计
- **降低并发**: 接近限额时减少 `concurrent_requests`
- **批量处理**: 合并多个小文档减少请求次数

---

**架构版本**: v1.0  
**最后更新**: 2025-11-09
