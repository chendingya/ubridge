# 查询方案组件 (query-solution)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a query solution

**type** (`string`)
- 默认值：`"query-solution"`
- 说明：The type string of query solution component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名和内联样式。class 指定附加类名，style 指定内联样式字符串。
- 子属性：
  - **class** (`string`)  
    - 默认值：无  
    - 说明：(Schema 中无描述)
  - **style** (`string`)  
    - 默认值：无  
    - 说明：(Schema 中无描述)

**formId** (`string`)
- 默认值：`true`
- 说明：关联表单的唯一标识符，用于绑定筛选方案所属的表单上下文。

**isControlInline** (`boolean`)
- 默认值：`true`
- 说明：控制筛选项标签是否与输入控件同行展示。true=同行，false=上下排列，部分实现支持 'auto' 自适应。

**expanded** (`boolean`)
- 默认值：`true`
- 说明：是否默认展开筛选面板。true=初始展开，false=折叠。

**fields** (`array`)
- 默认值：`[]`
- 说明：筛选项配置数组，每个元素为 FieldConfig 类型，定义筛选条件字段及其行为（如类型、校验等）。

**presetFields** (`array`)
- 默认值：无
- 说明：预设筛选字段配置数组，用于初始化或覆盖默认筛选项结构。

**defaultValues** (`array`)
- 默认值：无
- 说明：筛选方案的默认值配置数组，包含 readonly（是否只读）、data（键值对数组）、scope（作用范围：none/all/default）。

**solutions** (`array`)
- 默认值：无
- 说明：筛选方案列表，每个元素为 QuerySolution 类型，包含 id、name、conditions 等属性，用于管理多个筛选方案。

**presetQuerySolutionName** (`string`)
- 默认值：`"默认筛选方案"`
- 说明：预设筛选方案的显示名称，默认为“默认筛选方案”，用于 UI 展示。

**filterText** (`string`)
- 默认值：`"筛选"`
- 说明：筛选按钮上显示的文案，默认为“筛选”，支持国际化或自定义文案。

**initQuery** (`boolean`)
- 默认值：`false`
- 说明：初始化组件时是否自动触发查询。true=加载后立即查询，false=等待用户操作。

**changeQuery** (`boolean`)
- 默认值：`false`
- 说明：筛选条件值发生变化时是否自动触发查询。true=实时查询，false=手动触发。

## 技术规范
- Schema ID: `https://farris-design.gitee.io/query-solution.schema.json`
- 必填字段: `["id"]`
- 组件类型: `object`