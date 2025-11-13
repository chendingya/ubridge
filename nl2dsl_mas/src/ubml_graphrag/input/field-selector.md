# 字段选择器 (field-selector)

字段选择器（`field-selector`）是 Farris 表单设计器中用于选择绑定字段的输入组件，支持弹窗式多字段选取、自定义数据源与展示列，并可配置多种绑定类型。

## 属性说明

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件交互。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否设为只读状态。

**modelValue** (`object`)  
- 默认值：`null`  
- 说明：当前选中的字段值对象。

**data** (`array`)  
- 默认值：`[]`  
- 说明：字段选择弹窗中展示的数据源，数组项为字段对象。

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：数据项中作为唯一标识的字段名。

**columns** (`array`)  
- 默认值：`[]`  
- 说明：弹窗表格中要显示的列配置（如列标题、字段映射等）。

**title** (`string`)  
- 默认值：`"字段选择器"`  
- 说明：弹窗标题文本。

**modalWidth** (`number`)  
- 默认值：`800`（Schema） / `600`（参考文档）  
- 说明：弹窗宽度（单位：px）。以 Schema 定义为准，默认为 `800`。

**modalHeight** (`number`)  
- 默认值：`600`（Schema） / `500`（参考文档）  
- 说明：弹窗高度（单位：px）。以 Schema 定义为准，默认为 `600`。

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选字段。

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选时用于拼接选中值的分隔符。

**bindingData** (`array`)  
- 默认值：`[]`  
- 说明：已绑定的字段数据列表。

**textField** (`string`)  
- 默认值：`"code"`  
- 说明：数据项中用于显示文本的字段名。

**beforeOpenDialog** (`object`)  
- 默认值：`null`  
- 说明：打开弹窗前的回调配置（如预处理逻辑）。

**editorParams** (`object`)  
- 默认值：`null`  
- 说明：编辑器相关参数，用于上下文传递。

**onSubmitModal** (`object`)  
- 默认值：`null`  
- 说明：弹窗确认提交时的处理逻辑配置。

**onFieldSelected** (`object`)  
- 默认值：`null`  
- 说明：字段被选中时的回调配置。

**repositoryToken** (`object`)  
- 默认值：`null`  
- 说明：用于依赖注入或服务解析的令牌对象。

> **注意**：参考文档中提到的 `bindingType` 属性在 JSON Schema 中未定义，因此不作为标准属性。若需使用，应视为扩展配置，不在本组件核心 Schema 范围内。

## 使用场景

- **基本用法**：在表单设计器中嵌入字段选择器，允许用户从可用字段列表中选择绑定目标。
- **仅选择数据字段**：限制选择范围为纯数据字段，排除计算字段或系统字段。

## 示例与演示

- 基础示例：`{demos/field-selector/basic.vue}`
- 仅数据字段示例：`{demos/field-selector/only-datafield.vue}`

## 事件

- **selected**：当用户完成字段选择并确认后触发，返回选中的字段数组（`Array<any>`）。
- **bindingTypeChanged**：当绑定类型切换时触发（如“绑定字段” → “绑定组件变量”），返回新类型值（`string`）。

> 注：事件 `bindingTypeChanged` 依赖于 `bindingType` 配置，而该配置未在 Schema 中声明，使用时需确保上下文支持。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/field-selector.schema.json`
- **组件类型**: `object`
- **必填字段**: 无（所有属性均有默认值或可为空）
- **适用环境**: Farris 表单设计器、低代码平台字段绑定场景