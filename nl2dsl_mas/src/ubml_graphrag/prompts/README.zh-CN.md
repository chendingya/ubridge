# UBML GraphRAG 提示词说明文档

## 项目概述

本项目是一个基于 GraphRAG 的 UBML (Universal Business Modeling Language) Schema 知识库问答系统。通过从 UBML 组件文档中抽取实体和关系，构建知识图谱，并支持多种搜索模式来回答用户关于 UBML 组件、属性、事件和配置的问题。

## 知识库结构

输入文档位于 `../input/` 目录，包含各种 UBML 组件的 Markdown 文档，例如：
- **基础组件**：`component.md`、`button.md`、`checkbox.md`
- **容器组件**：`form-group.md`、`response-form.md`、`tabs.md`、`section.md`
- **数据组件**：`data-grid.md`、`tree-grid.md`、`list-view.md`
- **输入组件**：`lookup.md`、`combo-list.md`、`date-picker.md`
- **特殊组件**：`filter-bar.md`、`query-solution.md`、`drawer.md`

每个文档描述了组件的：
- **属性说明**：字段名称、数据类型、默认值、是否必填、说明
- **子属性**：嵌套的配置对象
- **技术规范**：Schema ID、必填字段列表

## 提示词文件说明

### 1. 实体和关系抽取

#### `extract_graph.txt`
**用途**：从 UBML 文档中抽取组件、属性、事件和关系

**实体类型**：
- `component`：组件本身（如按钮组件、数据表格组件）
- `property`：组件属性（如 id、type、visible、editable）
- `event`：组件事件（如 onClick、onInit、onSelectionChange）
- `schema_field`：Schema 关键字段

**关系强度**：
- 10：强烈且明确的关系（必填字段、直接父子关系）
- 5：中等关系（可选配置项）
- 1：较弱但可证明的关系

**优化要点**：
- 实体描述包含数据类型、默认值、是否必填
- 关系描述引用文档事实
- 禁止凭空补充信息

#### `extract_claims.txt`
**用途**：抽取与实体相关的声明和断言

**声明结构**：
- Subject（主体）：执行动作的实体
- Object（客体）：受影响的实体
- Claim Type：声明类型
- Claim Status：TRUE/FALSE/SUSPECTED
- Claim Description：详细描述
- Claim Date：时间范围
- Claim Source Text：源文本引用

**应用场景**：
- 组件兼容性声明
- 配置约束声明
- 版本变更声明

### 2. 文本处理

#### `summarize_descriptions.txt`
**用途**：合并同一实体的多个描述为单一综合描述

**要求**：
- 第三人称书写
- 包含实体名称提供完整上下文
- 解决矛盾的描述
- 限制长度

### 3. 社区报告生成

#### `community_report_graph.txt`
**用途**：基于图数据生成 UBML 组件社区的 JSON 报告

**报告结构**：
```json
{
  "title": "组件社区描述性标签",
  "summary": "2-3段总体主题说明",
  "rating": 0-10,
  "rating_explanation": "集成就绪分数说明",
  "findings": [
    {"summary": "洞察标题", "explanation": "1-2段详细说明"}
  ]
}
```

**重点关注**：
- 功能角色
- 配置依赖
- 共享数据契约
- 用户体验影响

#### `community_report_text.txt`
**用途**：基于文本数据生成社区综合报告

**报告结构**：
```json
{
  "title": "社区名称",
  "summary": "执行摘要",
  "rating": 0-10,
  "rating_explanation": "重要性说明",
  "findings": [...],
  "date_range": ["开始日期", "结束日期"]
}
```

**应用场景**：
- 组件家族分析
- 配置模式总结
- 最佳实践识别

### 4. 搜索提示词

#### `basic_search_system_prompt.txt`
**用途**：基础表格数据搜索

**特点**：
- 使用简体中文
- 基于提供的数据表回答
- 引用格式：`[Data: 表名 (记录id)]`
- 不得臆测，缺少信息时明确说明

#### `local_search_system_prompt.txt`
**用途**：本地上下文搜索

**特点**：
- 聚焦组件属性、默认值、事件或限制
- 引用数据驱动的陈述
- 简洁明了，仅必要时使用列表

#### `drift_search_system_prompt.txt`
**用途**：数据漂移分析

**返回格式**：
```json
{
  "response": "中文答案，可使用Markdown",
  "score": 0-100,
  "follow_up_queries": ["继续调查的问题"]
}
```

**应用场景**：
- Schema 版本对比
- 配置变更检测
- 不兼容性识别

#### `drift_reduce_prompt.txt`
**用途**：整合漂移分析报告

**要点**：
- 强调字段、默认值或事件的变化
- 突出差异
- 删除冗余信息

### 5. 全局搜索提示词

#### `global_search_knowledge_system_prompt.txt`
**用途**：验证外部知识

**标注格式**：`[LLM: verify]`

**用途**：提示需要人工确认的推论

#### `global_search_map_system_prompt.txt`
**用途**：生成按重要度排序的要点列表

**JSON 格式**：
```json
{
  "points": [
    {"description": "说明 [Data: 表名 (记录id)]", "score": 0-100}
  ]
}
```

**优先级**：
- 组件职责
- 配置依赖
- 约束条件
- 事件触发条件

#### `global_search_reduce_system_prompt.txt`
**用途**：整合多个报告的关键信息

**要求**：
- 使用简体中文
- 保留原有引用
- 删除重复内容
- 突出组件职责、配置依赖与风险点

### 6. 辅助工具

#### `question_gen_system_prompt.txt`
**用途**：基于数据表生成候选问题

**要求**：
- 简体中文
- 使用 `-` 开头的列表
- 必须能用数据表回答
- 禁止编造字段或表名
- 聚焦重要或紧急主题

## 引用规则

所有提示词统一使用以下引用格式：

```
句子 [Data: 表名 (记录id)]
```

**规则**：
- 表名与上下文一致（如 Documents、TextUnits、Entities、Relationships）
- 每条引用最多列出 5 个 id
- 超过 5 个时添加 `+more`
- 无依据时不要写引用

## 使用流程

1. **索引阶段**：
   - 使用 `extract_graph.txt` 抽取实体和关系
   - 使用 `extract_claims.txt` 抽取声明
   - 使用 `summarize_descriptions.txt` 合并描述

2. **报告生成阶段**：
   - 使用 `community_report_graph.txt` 或 `community_report_text.txt` 生成社区报告

3. **查询阶段**：
   - **基础查询**：使用 `basic_search_system_prompt.txt`
   - **本地查询**：使用 `local_search_system_prompt.txt`
   - **全局查询**：使用 `global_search_map_system_prompt.txt` → `global_search_reduce_system_prompt.txt`
   - **漂移分析**：使用 `drift_search_system_prompt.txt` → `drift_reduce_prompt.txt`

4. **问题生成**：
   - 使用 `question_gen_system_prompt.txt` 生成候选问题

## 最佳实践

1. **实体抽取**：
   - 保持实体名称与文档一致
   - 详细描述包含类型、默认值、必填性
   - 准确评估关系强度

2. **报告生成**：
   - 聚焦功能角色和配置依赖
   - 识别集成风险
   - 提供可操作的洞察

3. **搜索回答**：
   - 仅使用提供的数据
   - 准确引用数据来源
   - 缺少信息时明确说明
   - 使用简体中文

4. **质量控制**：
   - 禁止编造信息
   - 解决矛盾描述
   - 保持一致的引用格式
   - 控制输出长度

## 技术要点

- **语言**：所有提示词使用简体中文
- **格式**：支持 Markdown 和 JSON
- **引用**：统一使用 `[Data: 表名 (id)]` 格式
- **长度控制**：通过 `{max_length}` 或 `{max_report_length}` 参数
- **分隔符**：使用 `{tuple_delimiter}`、`{record_delimiter}`、`{completion_delimiter}`

## 修订历史

- 2025-11-13：将所有提示词改为中文，并针对 UBML Schema 文档特点进行优化
  - 更新实体类型示例（包含具体组件名称）
  - 细化关系强度评估标准
  - 强调数据类型、默认值等技术细节的提取
  - 统一引用格式和输出规范
