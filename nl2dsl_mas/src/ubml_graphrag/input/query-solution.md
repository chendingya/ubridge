# QuerySolution 筛选方案组件

`query-solution` 是一个用于实现数据筛选与过滤的容器型组件，支持用户自定义筛选条件、保存/加载筛选方案，并提供灵活的 UI 展示配置。

---

## 组件概述

- **Schema ID**: `https://farris-design.gitee.io/query-solution.schema.json`
- **组件类型**: `query-solution`
- **用途**: 提供一套完整的筛选方案管理能力，包括字段配置、默认值设置、方案保存/切换等。

---

## 属性说明

### 基础属性

**id** (`string`)  
- 说明：筛选方案的唯一标识符

**type** (`string`)  
- 默认值：`"query-solution"`  
- 说明：组件类型字符串，固定为 `"query-solution"`

**formId** (`string`)  
- 默认值：`true`（⚠️ 注意：此处 Schema 定义为 string 类型但默认值是布尔值，可能存在不一致）  
- 说明：所属表单 ID（参考文档中对应 `belongId`）

**isControlInline** (`boolean`)  
- 默认值：`true`  
- 说明：控制标签是否同行展示

**expanded** (`boolean`)  
- 默认值：`true`  
- 说明：初始展开状态（Schema 中无描述，根据命名推断）

**initQuery** (`boolean`)  
- 默认值：`false`  
- 说明：是否在初始化时自动触发查询

**changeQuery** (`boolean`)  
- 默认值：`false`  
- 说明：筛选条件变化时是否自动触发查询

**filterText** (`string`)  
- 默认值：`"筛选"`  
- 说明：筛选按钮显示文本

**presetQuerySolutionName** (`string`)  
- 默认值：`"默认筛选方案"`  
- 说明：预置筛选方案的名称

---

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

---

### 数据与配置

**fields** (`array`)  
- 默认值：`[]`  
- 说明：筛选项配置列表，每个元素为 `FieldConfig` 对象，具体结构参见 `condition` 组件

**presetFields** (`array`)  
- 说明：预置筛选字段配置（Schema 中无默认值）

**defaultValues** (`array`)  
- 说明：筛选项的默认值列表（Schema 中无默认值）

**solutions** (`array`)  
- 说明：已保存的筛选方案列表，每个元素为 `QuerySolution` 对象

---

### QuerySolution 对象结构（来自参考文档）

`solutions` 数组中的每个方案对象包含以下属性：

| 属性名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| id | `string` | `''` | 筛选方案唯一标识 |
| belongId | `string` | `''` | 所属表单 ID（对应 Schema 中的 `formId`）|
| code | `string` | `''` | 筛选方案编号 |
| name | `string` | `''` | 筛选方案名称 |
| conditions | `Array<Condition>` | `[]` | 筛选条件列表，结构参见 `Condition` 组件 |
| queryConditionString | `string` | `''` | 序列化后的查询条件字符串（用于存储）|
| isDefault | `boolean` | `false` | 是否为默认方案 |
| isSystem | `boolean` | `false` | 是否为系统预置方案 |
| mode | `string` | `'1'` | 模式类型，当前仅支持标准模式 `'1'` |
| type | `'private' \| 'public'` | `'private'` | 方案可见性：`private`（个人）、`public`（公共）|

> ⚠️ 注意：Schema 中的 `formId` 与参考文档中的 `belongId` 可能为同一概念，命名存在差异。

---

## 事件

组件支持以下事件：

| 事件名 | 参数类型 | 说明 |
|--------|--------|------|
| `save` | `QuerySolution` | 用户点击“保存”时触发，传递当前方案 |
| `saveAs` | `QuerySolution` | 用户点击“另存为”时触发 |
| `delete` | `QuerySolution` | 删除某个筛选方案时触发 |
| `change` | `Condition` | 单个筛选条件值发生变化时触发 |
| `query` | `QueryItem[]` | 执行查询时触发，返回所有筛选项的值 |
| `conditionChange` | `QueryItem[]` | 筛选项整体变化时触发（如增删条件）|

> 注：`QueryItem` 结构应与 `Condition` 或 `FieldConfig` 的输出格式一致。

---

## 使用场景

### 基本用法
演示文件：`demos/query-solution/basic.vue`

---

## 示例与演示

Reference 文档提供了以下演示文件：
- `demos/query-solution/basic.vue` - 基本用法

> 💡 提示：Schema 中未提供 `examples` 字段，实际配置请结合参考文档中的 demo 实现。

---

## 重要提示

- **类型不一致**：`formId` 在 Schema 中定义为 `string` 类型，但默认值设为 `true`（布尔值），使用时需注意传入字符串。
- **命名差异**：Schema 使用 `formId`，而参考文档使用 `belongId`，二者语义相同，建议统一使用 `formId`。
- **扩展性**：`fields` 和 `solutions` 是核心配置项，需结合 `condition` 组件和后端方案管理接口使用。
- **自动查询**：通过 `initQuery` 和 `changeQuery` 可控制是否自动触发查询，适用于不同交互需求。

--- 

> ✅ 该组件适用于需要复杂筛选、方案记忆与共享的企业级数据查询场景。