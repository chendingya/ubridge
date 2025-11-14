# 🚀 快速开始 - MCP Server with GraphRAG

## 一键启动

```powershell
# 1. 克隆仓库
git clone <your-repo-url>
cd nl2dsl_mas

# 2. 配置 API Key（首次运行）
# 复制环境变量模板
cp src\ubml_graphrag\.env.example src\ubml_graphrag\.env
# 编辑 .env 文件，填入你的阿里云百炼 API Key
notepad src\ubml_graphrag\.env

# 3. 一键启动（自动检查索引并启动 MCP Server）
.\start_mcp.ps1
```

## 工作原理

### 自动化流程

1. **检查环境**：验证虚拟环境和依赖
2. **检查配置**：验证 API Key 配置
3. **检查索引**：
   - 如果不存在：自动构建（10-20 分钟）
   - 如果已存在：直接启动
   - 如果过期：提示是否重建
4. **启动 MCP Server**：提供 GraphRAG 和 Schema 访问

### 目录结构

```
nl2dsl_mas/
├── start_mcp.ps1                    # 一键启动脚本 ⭐
├── build_knowledge_graph.py         # 索引构建脚本
├── README_MCP_GRAPHRAG.md          # 详细文档
├── src/
│   ├── nl2dsl_mas/
│   │   ├── ubml.py                 # MCP Server 主文件
│   │   └── graphrag_wrapper.py     # GraphRAG 包装模块
│   └── ubml_graphrag/
│       ├── .env                    # API Key 配置（你需要创建）
│       ├── settings.yaml           # GraphRAG 配置
│       └── prompts/                # 中文提示词模板
├── schemas/                        # UBML Schema 源文件
└── references/                     # 参考文档源文件
```

## MCP 工具速查

### GraphRAG 搜索

```javascript
// 向量检索（精确查找）
search_ubml_local({
  query: "button 组件的 disabled 属性有什么作用？",
  top_k: 5
})

// 知识图谱查询（全局理解）
search_ubml_global({
  query: "UBML 的核心组件有哪些类别？"
})

// 获取索引状态
get_knowledge_base_status()
```

### Schema 访问

```javascript
// 列出所有 Schema
list_schema_files()

// 读取 Schema
read_schema_file({ filename: "button.schema.json" })

// 验证 JSON
validate_json({
  schema_name: "button",
  instance: { id: "btn1", type: "button", text: "提交" }
})
```

## 常见问题

### Q: 首次运行需要多久？

A: 首次运行需要构建索引，大约 10-20 分钟。后续启动只需几秒。

### Q: 其他人克隆仓库后需要做什么？

A: 需要：
1. 配置自己的 API Key（`src/ubml_graphrag/.env`）
2. 运行 `.\start_mcp.ps1`（会自动构建索引）

### Q: 索引文件为什么不在 Git 中？

A: 索引文件较大（150-450 MB）且可以快速重建，不适合版本控制。

### Q: 如何更新知识库？

A: 修改 `schemas/` 或 `references/` 后，运行：
```powershell
.\start_mcp.ps1 -RebuildIndex
```

### Q: 可以跳过索引检查吗？

A: 可以（用于调试）：
```powershell
.\start_mcp.ps1 -SkipCheck
```

## 集成到 Claude Desktop

编辑配置文件：`%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "ubml": {
      "command": "powershell",
      "args": [
        "-ExecutionPolicy", "Bypass",
        "-File", "I:\\path\\to\\nl2dsl_mas\\start_mcp.ps1"
      ]
    }
  }
}
```

## 性能指标

- **索引构建**：首次 10-20 分钟，增量 5-10 分钟
- **Local Search**：< 2 秒
- **Global Search**：5-15 秒
- **索引大小**：150-450 MB
- **支持的组件**：50+ UBML 组件

## 文档

- [README_MCP_GRAPHRAG.md](README_MCP_GRAPHRAG.md) - 完整使用指南
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - 架构说明
- [docs/QUICK_REFERENCE.md](docs/QUICK_REFERENCE.md) - API 参考

## 技术栈

- **MCP Server**: FastMCP
- **GraphRAG**: Microsoft GraphRAG
- **LLM**: 阿里云百炼 qwen-max
- **Embedding**: 百炼 text-embedding-v4
- **Vector Store**: LanceDB
- **Language**: Python 3.10+

---

**开始使用**: `.\start_mcp.ps1` 🎉
