# UBML GraphRAG 快速参考

## 🚀 快速开始

```powershell
# 1. 配置 API Key
# 编辑 src/nl2dsl_mas/ubml_graphrag/.env，填入百炼 API Key

# 2. 一键启动
.\quick_start.ps1

# 3. 启动 MCP Server
uv run mcp dev src/nl2dsl_mas/ubml.py
```

---

## 📋 常用命令

### 构建知识库
```powershell
python build_knowledge_graph.py
```

### 运行测试
```powershell
python test_graphrag_rag.py
```

### 查询（CLI）
```powershell
# 向量检索
graphrag query --root src/nl2dsl_mas/ubml_graphrag --method local --query "你的问题"

# 知识图谱
graphrag query --root src/nl2dsl_mas/ubml_graphrag --method global --query "你的问题"
```

---

## 🛠️ MCP 工具速查

### search_ubml_local
向量检索，精确查找

**参数**:
- `query`: 查询问题（字符串）
- `top_k`: 返回结果数（默认 5）

**示例**:
```json
{
  "query": "data-grid 组件的必需属性",
  "top_k": 5
}
```

### search_ubml_global
知识图谱查询，关系推理

**参数**:
- `query`: 查询问题（字符串）

**示例**:
```json
{
  "query": "UBML 表单组件的整体架构"
}
```

### list_ubml_schemas
列出所有 Schema

**返回**:
```json
{
  "count": 60,
  "schemas": ["button", "data-grid", ...]
}
```

### read_ubml_schema
读取单个 Schema

**参数**:
- `component`: 组件名（字符串）

**示例**:
```json
{
  "component": "button"
}
```

---

## 📦 资源

### ubml://status
获取知识库状态

**返回**:
```json
{
  "index_exists": true,
  "schemas_count": 60,
  "embedding_model": "text-embedding-v3 (百炼)",
  "llm_model": "qwen-max (百炼)"
}
```

---

## 💡 Prompt 模板

### generate_ubml_component
生成组件智能提示

**参数**:
- `component_type`: 组件类型
- `requirements`: 需求描述

---

## 🔧 配置文件

### src/nl2dsl_mas/ubml_graphrag/.env
```bash
DASHSCOPE_API_KEY=sk-xxx  # 百炼 API Key
```

### src/nl2dsl_mas/ubml_graphrag/settings.yaml
```yaml
models:
  default_chat_model:
    model: qwen-max
  default_embedding_model:
    model: text-embedding-v3
```

---

## 📁 目录结构

```
nl2dsl_mas/
├── schemas/          # 60+ UBML Schema
├── references/       # 参考文档
├── src/nl2dsl_mas/
│   ├── ubml_graphrag/  # 知识库
│   │   ├── .env         # 配置
│   │   ├── input/       # 源文档
│   │   └── output/      # 索引
│   └── ubml.py          # MCP Server
└── build_knowledge_graph.py  # 构建脚本
```

---

## 🐛 故障排查

### API Key 无效
```bash
# 检查配置
cat src/nl2dsl_mas/ubml_graphrag/.env

# 验证 Key
# 访问: https://bailian.console.aliyun.com/
```

### 索引未构建
```bash
# 检查输出目录
ls src/nl2dsl_mas/ubml_graphrag/output/

# 重新构建
python build_knowledge_graph.py
```

### 查询超时
```bash
# 编辑 settings.yaml
concurrent_requests: 5  # 降低并发
```

---

## 📚 文档索引

| 文档 | 说明 |
|------|------|
| [README.md](../README.md) | 项目概览 |
| [README_使用指南.md](README_使用指南.md) | 详细教程 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 架构说明 |
| [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) | 实施总结 |

---

## 🔗 相关链接

- [GraphRAG 官方文档](https://microsoft.github.io/graphrag/)
- [阿里云百炼](https://bailian.console.aliyun.com/)
- [MCP 协议](https://modelcontextprotocol.io/)

---

**版本**: v0.2.0  
**更新**: 2025-11-09
