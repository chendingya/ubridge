# 日期选择器 (date-picker)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for date picker

**type** (`string`)
- 默认值：`date-picker`
- 说明：The type string of date picker

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名（class）和内联样式（style）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留数据绑定配置对象，用于连接外部数据源或状态管理。

**disabled** (`string`)
- 默认值：`false`
- 说明：设置为 true 时禁用组件，用户无法交互。

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否允许用户直接编辑输入框内容，默认不允许。

**placeholder** (`string`)
- 默认值：`请选择日期`
- 说明：输入框为空时显示的提示文字。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置为 true 时组件只读，不可更改值，但保留焦点与样式。

**required** (`boolean`)
- 默认值：`false`
- 说明：标记为必填项，配合表单验证使用。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：控制组件在 Tab 键导航中的顺序，-1 表示不可通过 Tab 聚焦。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否渲染显示，false 时完全从 DOM 中移除。

**displayFormat** (`enum`)
- 默认值：`yyyy-MM-dd`
- 说明：日期在界面上的显示格式，如 “yyyy-MM-dd HH:mm:ss”。

**valueFormat** (`enum`)
- 默认值：`yyyy-MM-dd`
- 说明：组件绑定值（v-model）的实际存储格式，应与后端或数据模型一致。

**maxDate** (`string`)
- 默认值：无
- 说明：允许选择的最大日期，格式需与 valueFormat 一致。

**minDate** (`string`)
- 默认值：无
- 说明：允许选择的最小日期，格式需与 valueFormat 一致。

**showTime** (`boolean`)
- 默认值：`false`
- 说明：是否在日期选择器中同时显示并选择时间部分。

## 技术规范
- Schema ID: https://farris-design.gitee.io/date-picker.schema.json
- 必填字段: `type`
- 组件类型: object