# 时间选择器 (time-picker)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a time picker

**type** (`string`)
- 默认值：`time-picker`
- 说明：The type string of time picker component

**appearance** (`object`)
- 默认值：`{}`
- 说明：组件的外观配置，包含自定义 class 和 style 样式。用于覆盖默认样式或添加额外视觉表现。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，通常用于连接表单模型或数据源（具体绑定机制需结合框架上下文）。

**disabled** (`string`)
- 默认值：`false`
- 说明：是否禁用组件。设为 true 时用户无法操作，视觉上呈禁用态。默认 false。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许用户手动输入时间。设为 false 时仅可通过选择器面板选择时间。默认 true。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框占位提示文字，当无值时显示。默认为空字符串。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否只读。设为 true 时用户不可更改值，但可聚焦和复制。默认 false。

**require** (`boolean`)
- 默认值：`false`
- 说明：是否必填。用于表单校验场景，标记该字段必须有值。默认 false。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件在页面 Tab 键导航中的顺序索引。默认 -1 表示不参与 Tab 导航。

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否可见。设为 false 时组件完全隐藏（非 display:none，可能仍占布局空间）。默认 true。

**format** (`enum`)
- 默认值：`HH:mm:ss`
- 说明：时间显示与输入格式，遵循 moment.js 格式规范（如 'HH:mm:ss'）。默认 'HH:mm:ss'。

**showHeader** (`boolean`)
- 默认值：`false`
- 说明：时间选择面板是否显示顶部标题栏（含“确认/取消”按钮等）。默认 false。

**use12Hours** (`boolean`)
- 默认值：`false`
- 说明：是否启用 12 小时制（AM/PM）。默认 false，使用 24 小时制。

**hourStep** (`number`)
- 默认值：`1`
- 说明：小时选择器的步长，即每次点击递增/递减的小时数。默认 1。

**minuteStep** (`number`)
- 默认值：`1`
- 说明：分钟选择器的步长。默认 1。

**secondStep** (`number`)
- 默认值：`1`
- 说明：秒选择器的步长。默认 1。

## 技术规范
- Schema ID: https://farris-design.gitee.io/time-picker.schema.json
- 必填字段: `type`
- 组件类型: object