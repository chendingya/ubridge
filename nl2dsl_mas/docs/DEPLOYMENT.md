# 🚀 快速部署指南

本文档说明如何在新环境中从零开始部署 UBML GraphRAG 知识库。

---

## 📋 前置条件

- ✅ Python 3.10 - 3.13
- ✅ 阿里云百炼 API Key
- ✅ 网络可访问 `dashscope.aliyuncs.com`

---

## 📥 1. 克隆仓库

```bash
git clone <your-repo-url>
cd nl2dsl_mas
```

---

## 🔑 2. 配置 API Key

创建 `src/nl2dsl_mas/ubml_graphrag/.env` 文件：

```bash
# 方式 1: 复制示例文件
cp .env.example src/nl2dsl_mas/ubml_graphrag/.env

# 方式 2: 直接创建
echo "DASHSCOPE_API_KEY=sk-your-actual-key-here" > src/nl2dsl_mas/ubml_graphrag/.env
```

编辑 `src/nl2dsl_mas/ubml_graphrag/.env`，填入你的真实 API Key：

```bash
DASHSCOPE_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
GRAPHRAG_API_KEY=${DASHSCOPE_API_KEY}
OPENAI_API_KEY=${DASHSCOPE_API_KEY}
OPENAI_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-max
OPENAI_EMBEDDING_MODEL=text-embedding-v4
```

---

## 📦 3. 安装依赖

```powershell
# 使用 uv (推荐)
uv sync

# 或使用 pip
pip install -e .
```

---

## 🏗️ 4. 构建知识库

**首次构建**（10-20 分钟）：

```powershell
python build_knowledge_graph.py
```

构建过程会：
1. 将 `schemas/` 下的 JSON Schema 转换为 Markdown
2. 导入 `references/` 下的参考文档
3. 使用百炼 API 构建知识图谱和向量索引
4. 生成 `src/nl2dsl_mas/ubml_graphrag/output/` 目录（150-450 MB）

**构建完成后的目录结构**：

```
src/nl2dsl_mas/ubml_graphrag/
├── input/         ✅ 自动生成（Markdown 文档）
├── output/        ✅ 自动生成（索引数据，150-450MB）
├── cache/         ✅ 自动生成（缓存）
├── logs/          ✅ 自动生成（日志）
├── settings.yaml  📄 已在 Git 中
├── prompts/       📄 已在 Git 中
└── .env          🔒 需要手动创建
```

---

## 🧪 5. 测试功能

```powershell
# 运行测试脚本
python test_graphrag_rag.py

# 或手动测试查询
graphrag query --root src/nl2dsl_mas/ubml_graphrag --method local --query "button 组件的属性"
```

---

## 🚀 6. 启动 MCP Server

```powershell
# 开发模式（带 Inspector）
uv run mcp dev src/nl2dsl_mas/ubml.py

# 生产模式
uv run src/nl2dsl_mas/ubml.py
```

---

## 📊 为什么不将 RAG 数据提交到 Git？

### ❌ 不提交的原因：

1. **文件太大**：
   - `output/` 目录：150-450 MB
   - Git 不适合管理大型二进制文件

2. **可重建**：
   - 只需运行 `python build_knowledge_graph.py`
   - 10-20 分钟即可完全重建

3. **环境差异**：
   - 不同机器的向量索引可能略有差异
   - 重建可以确保最佳性能

4. **安全性**：
   - `.env` 包含 API Key，不能提交

### ✅ 提交的内容：

| 目录/文件 | 是否提交 | 说明 |
|---------|---------|------|
| `schemas/` | ✅ 是 | 源 Schema 数据 |
| `references/` | ✅ 是 | 参考文档 |
| `build_knowledge_graph.py` | ✅ 是 | 构建脚本 |
| `src/nl2dsl_mas/ubml_graphrag/settings.yaml` | ✅ 是 | 配置文件 |
| `src/nl2dsl_mas/ubml_graphrag/prompts/` | ✅ 是 | Prompt 模板 |
| `src/nl2dsl_mas/ubml_graphrag/output/` | ❌ 否 | 可重建（大文件） |
| `src/nl2dsl_mas/ubml_graphrag/cache/` | ❌ 否 | 可重建 |
| `src/nl2dsl_mas/ubml_graphrag/input/` | ❌ 否 | 自动生成 |
| `src/nl2dsl_mas/ubml_graphrag/.env` | ❌ 否 | 包含密钥 |

---

## 🔄 更新源数据后的操作

当你修改了 `schemas/` 或 `references/` 后：

```powershell
# 重新构建索引（5-10 分钟，使用缓存加速）
python build_knowledge_graph.py
```

---

## 🐛 常见问题

### Q: 构建失败，提示 API Key 无效
```bash
# 检查配置
cat src/nl2dsl_mas/ubml_graphrag/.env

# 验证 Key
# 访问 https://bailian.console.aliyun.com/
```

### Q: 构建很慢
```bash
# 降低并发数，编辑 src/nl2dsl_mas/ubml_graphrag/settings.yaml：
concurrent_requests: 5  # 默认是 10
```

### Q: 查询无结果
```bash
# 确认索引已构建
ls src/nl2dsl_mas/ubml_graphrag/output/

# 重新构建
python build_knowledge_graph.py
```

---

## 📚 更多文档

- [README.md](../README.md) - 项目概览
- [README_使用指南.md](README_使用指南.md) - 详细教程
- [ARCHITECTURE.md](ARCHITECTURE.md) - 架构说明
- [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - 命令速查

---

## ⏱️ 时间估算

| 步骤 | 首次 | 后续 |
|------|------|------|
| 克隆仓库 | 1-2 分钟 | - |
| 安装依赖 | 2-5 分钟 | 1 分钟 |
| 配置 API Key | 1 分钟 | - |
| 构建知识库 | 10-20 分钟 | 5-10 分钟 |
| **总计** | **15-30 分钟** | **6-11 分钟** |

---

**版本**: v0.2.0  
**最后更新**: 2025-11-10
