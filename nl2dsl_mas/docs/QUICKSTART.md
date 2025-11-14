# 🚀 快速开始 - MCP Server with GraphRAG

## 手动构建并集成 VSCode

### 前置要求
- Python 3.10+
- Git
- VSCode 最新版
- 阿里云百炼 API Key（[获取地址](https://help.aliyun.com/zh/model-studio/)）

### 步骤 1: 克隆仓库并配置环境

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
# 1. 创建 .env 文件
"DASHSCOPE_API_KEY=sk-your-key-here" | Out-File .env -Encoding UTF8

# 2. 验证配置
Get-Content .env
```

### 步骤 3: 手动构建知识图谱

```powershell
# 构建 GraphRAG 索引（首次运行需要 10-20 分钟）
python build_knowledge_graph.py

# 等待输出：
# ✅ GraphRAG index built successfully!
# ⚡ Statistics:
#    📊 Documents: 55
#    🔷 Entities: 597
#    🔗 Relationships: 1122
#    🏘️  Communities: 103
```

**构建过程说明**:
- 读取 `references/` 下的所有 Markdown 文档
- 使用百炼 API 提取实体和关系
- 构建知识图谱并生成向量索引
- 输出到 `src/ubml_graphrag/output/`

### 步骤 4: 测试查询功能

```powershell
# 测试 Local Search（向量检索）
.\.venv\Scripts\graphrag.exe query `
  --root src/ubml_graphrag `
  --method local `
  --query "button-edit组件的属性"

# 输出示例：
# SUCCESS: Local Search Response:
# button-edit组件具有以下属性：
# - disabled: boolean, 禁用状态
# - text: string, 按钮文本
# ...
```

### 步骤 5: 配置 VSCode MCP Server

```powershell
# 1. 创建 .vscode 目录（如果不存在）
New-Item -ItemType Directory -Path .vscode -Force

# 2. 创建 MCP 配置文件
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
"@ | Out-File .vscode\mcp.json -Encoding UTF8
```

**配置说明**:
- `type`: `stdio` 表示通过标准输入输出通信
- `command`: 虚拟环境中的 Python 解释器完整路径
- `args`: MCP 服务器入口文件
- `cwd`: 项目根目录

### 步骤 6: 重启 VSCode 并测试

```powershell
# 1. 在 VSCode 中按 Ctrl+Shift+P
# 2. 输入 "Reload Window" 并回车
# 3. 等待 VSCode 重新加载
```

**验证 MCP Server 是否启动**:
1. 打开 VSCode Output 面板（Ctrl+Shift+U）
2. 切换到 "GitHub Copilot Chat" 输出
3. 查看是否有日志：`[INFO] MCP Server starting...`

### 工作原理

```mermaid
sequenceDiagram
    participant User as 用户
    participant VSCode as VSCode
    participant MCP as MCP Server<br/>(ubml.py)
    participant GraphRAG as GraphRAG<br/>(graphrag.exe)
    participant API as 阿里云百炼
    
    User->>VSCode: 在 Copilot 中提问
    VSCode->>MCP: 调用 MCP Tool
    MCP->>GraphRAG: subprocess.run()
    GraphRAG->>API: LLM + Embedding
    API-->>GraphRAG: 返回结果
    GraphRAG-->>MCP: stdout 输出
    MCP-->>VSCode: JSON 响应
    VSCode-->>User: 显示答案
```

### 目录结构

```
nl2dsl_mas/
├── .env                            # API Key 配置 ⭐
├── .vscode/
│   └── mcp.json                    # VSCode MCP 配置 ⭐
├── build_knowledge_graph.py        # 索引构建脚本 ⭐
├── src/
│   ├── nl2dsl_mas/
│   │   ├── ubml.py                # MCP Server 主文件 ⭐
│   │   └── graphrag_wrapper.py    # GraphRAG 包装模块
│   └── ubml_graphrag/
│       ├── settings.yaml          # GraphRAG 配置
│       ├── prompts/               # 中文提示词模板
│       └── output/                # 索引输出目录（构建后生成）
│           └── */artifacts/
│               ├── entities.parquet         [597 个实体]
│               ├── relationships.parquet    [1122 个关系]
│               ├── documents.parquet        [55 个文档]
│               └── communities.parquet      [103 个社区]
├── schemas/                       # UBML Schema 源文件
└── references/                    # 参考文档源文件
```

## MCP 工具使用指南

配置完成后，在 VSCode Copilot 中可以使用以下工具：

### 1. GraphRAG 搜索工具

#### Local Search（精确查询）
```
在 Copilot 中询问:
"使用 search_ubml_local 查询 button-edit 组件的 disabled 属性"

或直接问:
"button 组件有哪些属性？"
```

**特点**: 
- 基于向量相似度检索
- 返回精确匹配的文档片段
- 适合具体问题：属性、API、配置项

#### Global Search（全局理解）
```
在 Copilot 中询问:
"使用 search_ubml_global 查询 UBML 的布局组件分类"

或直接问:
"UBML 组件按功能如何分类？"
```

**特点**:
- 基于知识图谱社区分析
- 返回宏观综合理解
- 适合宏观问题：分类、趋势、概览

#### 查询状态
```
在 Copilot 中询问:
"使用 get_knowledge_base_status 查询索引状态"
```

### 2. Schema 工具

#### 列出所有 Schema
```
在 Copilot 中询问:
"使用 list_schema_files 列出所有可用的组件 Schema"
```

#### 读取 Schema
```
在 Copilot 中询问:
"使用 read_schema_file 读取 button.schema.json"
```

#### 验证 JSON
```
在 Copilot 中询问:
"使用 validate_json 验证这个 button 组件配置是否符合规范：
{
  'id': 'btn1',
  'type': 'button',
  'text': '提交'
}"
```

### 3. 参考文档工具

```
"使用 list_references 列出所有参考文档"
"使用 read_reference 读取 button/index.md"
```

## 常见问题

### Q: 首次运行需要多久？

**A**: 首次构建索引需要 **10-20 分钟**，具体取决于：
- 文档数量（当前 55 个）
- 网络速度（百炼 API 调用）
- CPU 性能（并行处理）

后续重启 VSCode 只需几秒即可加载。

### Q: 其他团队成员如何使用？

**A**: 需要完成以下步骤：
1. 克隆仓库
2. 创建虚拟环境并安装依赖
3. 配置自己的 `.env` 文件（API Key）
4. 运行 `python build_knowledge_graph.py` 构建索引
5. 配置 `.vscode/mcp.json`
6. 重启 VSCode

### Q: 如何更新知识库？

**A**: 修改 `references/` 或 `schemas/` 后：

```powershell
# 方式 1: 完全重建（推荐，每周一次）
Remove-Item -Recurse src/ubml_graphrag/cache -Force
python build_knowledge_graph.py

# 方式 2: 增量更新（快速，利用缓存）
python build_knowledge_graph.py

# 方式 3: 重启 VSCode 后生效
# Ctrl+Shift+P → Reload Window
```

### Q: 查询总是超时怎么办？

**A**: 检查以下几点：

```powershell
# 1. 验证 API Key 是否正确
Get-Content .env

# 2. 检查网络连接
Test-NetConnection dashscope.aliyuncs.com -Port 443

# 3. 查看 MCP Server 日志
# VSCode → Output → GitHub Copilot Chat

# 4. 手动测试 graphrag 命令
.\.venv\Scripts\graphrag.exe query `
  --root src/ubml_graphrag `
  --method local `
  --query "test"
```

**常见原因**:
- `.env` 文件未加载 → 确保在项目根目录
- API Key 配额超限 → 检查百炼控制台
- 索引文件损坏 → 删除 `output/` 重建

### Q: 如何调试 MCP Server？

**A**: 启用详细日志：

```python
# 编辑 src/nl2dsl_mas/ubml.py
import logging
logging.basicConfig(
    level=logging.DEBUG,  # 改为 DEBUG 级别
    format='[%(asctime)s] %(levelname)s %(name)s: %(message)s'
)
```

然后在 VSCode Output 面板查看详细日志。

### Q: 支持其他 MCP 客户端吗？

**A**: 是的，任何支持 MCP 协议的客户端都可以使用：

**Claude Desktop** (macOS/Windows):
```json
// ~/Library/Application Support/Claude/claude_desktop_config.json (macOS)
// %APPDATA%\Claude\claude_desktop_config.json (Windows)
{
  "mcpServers": {
    "ubml-mcp": {
      "command": "I:\\...\\nl2dsl_mas\\.venv\\Scripts\\python.exe",
      "args": ["src/nl2dsl_mas/ubml.py"]
    }
  }
}
```

**Cursor** (需要 MCP 插件):
- 配置方式类似 VSCode

**其他客户端**:
- 任何支持 stdio MCP 协议的应用

## 性能指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **索引构建时间** | 10-20 分钟 | 首次构建（无缓存） |
| **增量更新时间** | 5-10 分钟 | 利用缓存 |
| **Local Search** | 30-50 秒 | 向量检索 + LLM 生成 |
| **Global Search** | 50-80 秒 | 知识图谱 + LLM 综合 |
| **索引大小** | 150-450 MB | 取决于文档数量 |
| **实体数量** | 597 个 | 当前知识库 |
| **关系数量** | 1122 个 | 实体间关系 |
| **文档数量** | 55 个 | 参考文档 |
| **社区数量** | 103 个 | 知识图谱社区 |

## 文档导航

- **[README_MCP_GRAPHRAG.md](../README_MCP_GRAPHRAG.md)** - 完整使用指南和 API 参考
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - 系统架构和技术细节
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - 部署和生产环境配置
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - MCP 工具快速参考

## 技术栈

| 组件 | 技术 | 版本 |
|------|------|------|
| **MCP 框架** | FastMCP | latest |
| **知识图谱** | Microsoft GraphRAG | 0.3.0+ |
| **大语言模型** | 阿里云百炼 qwen-max | - |
| **向量模型** | text-embedding-v4 | 1536 维 |
| **向量数据库** | LanceDB | latest |
| **编程语言** | Python | 3.10+ |
| **操作系统** | Windows | 10/11 |

## 下一步

✅ **已完成**: 
- 构建知识图谱索引
- 配置 VSCode MCP Server
- 验证查询功能

📝 **建议**:
1. 阅读 [ARCHITECTURE.md](ARCHITECTURE.md) 了解系统原理
2. 在 Copilot 中尝试不同类型的查询
3. 探索 Schema 验证功能
4. 根据实际需求调整 `settings.yaml` 配置

🚀 **开始使用**: 在 VSCode Copilot 中提问关于 UBML 组件的任何问题！

---

**最后更新**: 2025-01-17  
**维护者**: nl2dsl_mas Team
