# ✅ 部署检查清单

使用此清单确保所有配置正确，避免部署问题。

---

## 📦 阶段 1: 克隆与安装（5-7 分钟）

### 1.1 克隆仓库
```powershell
□ git clone <repo-url>
□ cd nl2dsl_mas
□ 确认目录结构完整：schemas/, references/, src/
```

### 1.2 安装依赖
```powershell
□ 检查 Python 版本：python --version (需要 3.10-3.13)
□ 安装 uv：pip install uv
□ 安装项目依赖：uv sync
□ 验证 GraphRAG：graphrag --version
```

---

## 🔑 阶段 2: API 配置（2-3 分钟）

### 2.1 获取 API Key
```
□ 访问 https://bailian.console.aliyun.com/
□ 创建/获取 API Key（格式：sk-...）
□ 复制 Key 到剪贴板
```

### 2.2 配置环境变量
```powershell
□ 复制示例文件：cp .env.example src/nl2dsl_mas/ubml_graphrag/.env
□ 编辑 src/nl2dsl_mas/ubml_graphrag/.env
□ 填入真实 API Key（替换 sk-xxxxxxxx）
□ 保存文件
```

### 2.3 验证配置
```powershell
□ 检查文件存在：Test-Path src/nl2dsl_mas/ubml_graphrag/.env
□ 确认 Key 长度正确（约 40-50 字符）
□ 确认没有多余空格或引号
```

---

## 🏗️ 阶段 3: 构建知识库（10-20 分钟）

### 3.1 构建前检查
```powershell
□ 确认源文件存在：
  - schemas/ 包含 JSON Schema 文件
  - references/ 包含 Markdown 文档
□ 清理旧数据（如果需要）：
  Remove-Item src/nl2dsl_mas/ubml_graphrag/output/ -Recurse -Force
```

### 3.2 执行构建
```powershell
□ 运行构建脚本：python build_knowledge_graph.py
□ 观察进度输出：
  ✓ [Step 1] 转换 Schema... (预期: 55 个文件)
  ✓ [Step 1.5] 导入参考文档... (预期: 67 个文件)
  ✓ [Step 2] 初始化 GraphRAG...
  ✓ [Step 3] 构建索引... (10-20 分钟)
```

### 3.3 构建后验证
```powershell
□ 检查 input/ 目录：
  ls src/nl2dsl_mas/ubml_graphrag/input/*.md | Measure-Object
  预期: 122 个文件

□ 检查 output/ 目录：
  ls src/nl2dsl_mas/ubml_graphrag/output/
  预期包含:
  ✓ documents.parquet
  ✓ text_units.parquet
  ✓ entities.parquet
  ✓ relationships.parquet
  ✓ communities.parquet
  ✓ lancedb/ (目录)

□ 检查 output 大小：
  (Get-ChildItem src/nl2dsl_mas/ubml_graphrag/output/ -Recurse | Measure-Object -Property Length -Sum).Sum / 1MB
  预期: 150-450 MB
```

---

## 🧪 阶段 4: 功能测试（5 分钟）

### 4.1 基础查询测试
```powershell
□ 本地查询：
  graphrag query --root src/nl2dsl_mas/ubml_graphrag --method local --query "button 组件的属性"

□ 全局查询：
  graphrag query --root src/nl2dsl_mas/ubml_graphrag --method global --query "UBML 的核心组件有哪些类别"
```

### 4.2 运行测试脚本
```powershell
□ python test_graphrag_rag.py
  预期输出:
  ✅ Test 1: Button 组件属性查询 - PASSED
  ✅ Test 2: Data Grid 配置查询 - PASSED
  ✅ Test 3: 组件分类全局理解 - PASSED
  ✅ Test 4: 表单组件关系查询 - PASSED
  ✅ Test 5: Schema 定义查询 - PASSED
```

### 4.3 MCP Server 测试
```powershell
□ 启动服务器：
  uv run mcp dev src/nl2dsl_mas/ubml.py

□ 在 Inspector 中测试：
  ✓ 工具可见：search_ubml_local, search_ubml_global, list_ubml_schemas, read_ubml_schema
  ✓ 资源可见：ubml://status
  ✓ Prompt 可见：generate_ubml_component

□ 执行测试查询：
  search_ubml_local("button 组件的 disabled 属性")
```

---

## 📊 阶段 5: 性能验证（可选）

### 5.1 查询响应时间
```
□ 本地查询（向量搜索）：< 2 秒
□ 全局查询（知识推理）：5-15 秒
```

### 5.2 内存使用
```
□ 构建时峰值：< 4 GB
□ 查询时峰值：< 2 GB
```

### 5.3 存储空间
```
□ output/ 目录：150-450 MB
□ cache/ 目录：50-150 MB
□ input/ 目录：5-10 MB
```

---

## 🔒 阶段 6: 安全检查

### 6.1 敏感信息保护
```
□ 确认 .env 不在 Git 中：
  git status | Select-String ".env"
  预期: 无输出（已被 .gitignore 忽略）

□ 确认 .gitignore 生效：
  git status
  预期: 不显示 output/, cache/, .env
```

### 6.2 配置文件审查
```
□ src/nl2dsl_mas/ubml_graphrag/.env - 包含真实 API Key，不提交
□ .env.example - 示例 Key，已提交
□ settings.yaml - 无敏感信息，已提交
```

---

## 📝 阶段 7: 文档完整性

```
□ README.md - 项目概览
□ DEPLOYMENT.md - 部署指南（本文档）
□ README_使用指南.md - 详细教程
□ ARCHITECTURE.md - 架构说明
□ QUICK_REFERENCE.md - 命令速查
□ CHECKLIST.md - 检查清单
□ .env.example - API Key 示例
```

---

## 🎯 最终确认清单

### 必须通过的测试
- [ ] `python build_knowledge_graph.py` 成功完成
- [ ] `src/nl2dsl_mas/ubml_graphrag/output/` 包含所有 .parquet 文件
- [ ] `graphrag query --method local` 返回有效结果
- [ ] `graphrag query --method global` 返回有效结果
- [ ] `python test_graphrag_rag.py` 所有测试通过
- [ ] `uv run mcp dev src/nl2dsl_mas/ubml.py` 成功启动
- [ ] `.env` 文件不在 Git 追踪中

### 可选但推荐
- [ ] 本地查询响应时间 < 2 秒
- [ ] 全局查询响应时间 < 15 秒
- [ ] 阅读 README_使用指南.md 了解详细功能

---

## 🐛 故障排除

### ❌ 构建失败：ValueError: Invalid placeholder in string

**原因**：settings.yaml 中包含 `$` 符号被误解析为环境变量

**解决**：
```powershell
# 检查 settings.yaml 第 43-50 行
# 确保 file_pattern 不包含 $:
file_pattern: ".*\\.md"    # ✅ 正确
file_pattern: ".*\\.md$"   # ❌ 错误（$ 会被解析）
```

### ❌ 查询无结果

**原因**：索引未构建或损坏

**解决**：
```powershell
# 清理并重建
Remove-Item src/nl2dsl_mas/ubml_graphrag/output/ -Recurse -Force
python build_knowledge_graph.py
```

### ❌ API Key 错误

**原因**：.env 配置错误

**解决**：
```powershell
# 检查配置
cat src/nl2dsl_mas/ubml_graphrag/.env

# 确保格式正确：
DASHSCOPE_API_KEY=sk-xxxx...
# 注意：没有引号，没有空格
```

---

## 📞 获取帮助

- 查看详细教程：[README_使用指南.md](README_使用指南.md)
- 架构说明：[ARCHITECTURE.md](ARCHITECTURE.md)
- 命令速查：[QUICK_REFERENCE.md](QUICK_REFERENCE.md)

---

**版本**: v0.2.0  
**最后更新**: 2025-11-10  
**预计完成时间**: 15-30 分钟（首次部署）
