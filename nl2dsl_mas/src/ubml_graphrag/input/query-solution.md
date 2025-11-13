# 筛选方案 (query-solution)

`query-solution` 是 Farris 设计体系中的容器组件，用于实现数据筛选与过滤功能。该组件支持配置多个筛选字段、预设筛选方案，并提供保存、删除、切换等交互能力。

## 属性说明

**id** (`string`)  
- 无默认值 / 必填  
- 说明：筛选方案的唯一标识符。

**type** (`string`)  
- 默认值：`"query-solution"`  
- 说明：组件类型字符串，固定为 `"query-solution"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置对象。
  - **class** (`string`)：附加的 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**formId** (`string`)  
- 默认值：`true`（注：Schema 中定义为 string 类型但默认值为布尔值，可能存在不一致）  
- 说明：所属表单 ID。

**isControlInline** (`boolean`)  
- 默认值：`true`  
- 说明：是否将控件标签与输入框同行展示。

**expanded** (`boolean`)  
- 默认值：`true`  
- 说明：筛选区域是否默认展开。

**fields** (`array`)  
- 默认值：`[]`  
- 说明：筛选项配置列表，每一项为 `FieldConfig` 对象，具体结构参考 `condition` 组件。

**presetFields** (`array`)  
- 无默认值  
- 说明：预设筛选字段配置。

**defaultValues** (`array`)  
- 无默认值  
- 说明：筛选项的默认值列表。

**solutions** (`array`)  
- 无默认值  
- 说明：筛选方案列表，每个元素为 `QuerySolution` 对象，包含以下属性：
  - **id** (`string`)：方案唯一标识。
  - **belongId** (`string`)：所属表单 ID。
  - **code** (`string`)：方案编号。
  - **name** (`string`)：方案名称。
  - **conditions** (`Array<Condition>`)：筛选条件列表。
  - **queryConditionString** (`string`)：序列化后的查询条件字符串。
  - **isDefault** (`boolean`)：是否为默认方案。
  - **isSystem** (`boolean`)：是否为系统预置方案。
  - **mode** (`string`)：模式类型，当前仅支持标准模式 `'1'`。
  - **type** (`string`)：方案可见性类型，可选值为 `'private'`（个人方案）或 `'public'`（公共方案）。

**presetQuerySolutionName** (`string`)  
- 默认值：`"默认筛选方案"`  
- 说明：预设筛选方案的显示名称。

**filterText** (`string`)  
- 默认值：`"筛选"`  
- 说明：筛选按钮上显示的文本。

**initQuery** (`boolean`)  
- 默认值：`false`  
- 说明：是否在初始化时自动触发查询。

**changeQuery** (`boolean`)  
- 默认值：`false`  
- 说明：筛选条件变化时是否自动触发查询。

## 使用场景

- **基本用法**：通过配置 `fields` 和 `solutions` 实现动态筛选界面，支持用户切换、保存、删除筛选方案。

## 示例与演示

- [基础示例](demos/query-solution/basic.vue)

## 事件

- **save**：触发保存当前筛选方案，回调参数为 `QuerySolution` 对象。
- **saveAs**：触发“另存为”操作，回调参数为 `QuerySolution` 对象。
- **delete**：触发删除指定筛选方案，回调参数为 `QuerySolution` 对象。
- **change**：任一筛选条件值发生变化时触发，回调参数为 `Condition` 对象。
- **query**：执行查询时触发，回调参数为 `QueryItem[]`。
- **conditionChange**：筛选项配置或状态变化时触发，回调参数为 `QueryItem[]`。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/query-solution.schema.json`
- 必填字段: `id`
- 组件类型: `object`