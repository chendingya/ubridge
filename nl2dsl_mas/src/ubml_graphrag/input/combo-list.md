# 下拉列表组件 (combo-list)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a combo list

**type** (`string`)
- 默认值：`combo-list`
- 说明：The type string of number combo list component

**appearance** (`object`)
- 默认值：`{}`
- 说明：自定义组件外观样式，包含 class（CSS 类名）和 style（内联样式字符串）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于关联模型字段（具体结构由运行时框架决定）。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用组件交互，默认 false；禁用状态下无法打开下拉面板或修改值。

**enableClear** (`boolean`)
- 默认值：`false`
- 说明：是否启用清空按钮，默认 false（注意：props 默认为 true，但 schema 默认为 false，以 schema 为准）。

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否允许用户直接在输入框中编辑文本，默认 false。

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：是否启用链接样式的标签显示（点击可触发 onClickLinkLabel 事件），默认 false。

**label** (`string`)
- 默认值：`""`
- 说明：组件左侧显示的标签文本，默认为空。

**lableWidth** (`number`)
- 默认值：无
- 说明：标签区域的宽度（单位：px），影响布局。

**placeholder** (`string`)
- 默认值：`"请选择"`
- 说明：输入框无值时显示的占位提示文本，默认“请选择”。

**idField** (`string`)
- 默认值：`"id"`
- 说明：数据项中作为唯一标识的字段名，默认“id”。

**valueField** (`string`)
- 默认值：`"id"`
- 说明：数据项中作为实际值的字段名，默认“id”。

**titleField** (`string`)
- 默认值：`"name"`
- 说明：数据项中用于 tooltip 提示的字段名，默认“name”。

**textField** (`string`)
- 默认值：`"name"`
- 说明：数据项中用于下拉选项显示文本的字段名，默认“name”。

**dataSourceType** (`string`)
- 默认值：`"static"`
- 说明：数据源类型，如“static”（静态）或“remote”（远程），默认“static”。

**data** (`array`)
- 默认值：无
- 说明：静态数据源数组，每个元素为包含 id/value/text 等字段的对象。

**remote** (`string`)
- 默认值：无
- 说明：远程数据源配置（如 url、method、headers 等），用于异步加载选项。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否只读，默认 false；只读状态下可聚焦但不可修改值。

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，默认 false；影响表单验证逻辑。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件的 tab 键索引顺序，默认 -1 表示不参与 tab 导航。

**textAlign** (`string`)
- 默认值：`"left"`
- 说明：输入框中文本的对齐方式，可选 left / middle / right，默认 left。
- 可选值：`left` | `middle` | `right`

**multiSelect** (`boolean`)
- 默认值：`false`
- 说明：是否允许多选，默认 false；开启后可选择多个选项并以 separator 分隔。

**maxLength** (`number`)
- 默认值：`null`
- 说明：可编辑模式下的最大输入字符数，无默认值。

**visible** (`boolean`)
- 默认值：`true`
- 说明：组件是否可见，默认 true；设为 false 时完全隐藏。

**onBlur** (`string`)
- 默认值：`""`
- 说明：失去焦点时触发的回调函数名（字符串形式，用于低代码事件绑定）。

**onClickLinkLabel** (`string`)
- 默认值：`""`
- 说明：点击链接标签时触发的回调函数名（字符串形式）。

**maxHeight** (`number`)
- 默认值：`350`
- 说明：下拉面板的最大高度（px），超出将出现滚动条，默认 350。

**minPanelWidth** (`number`)
- 默认值：`160`
- 说明：下拉面板的最小宽度（px），默认 160。

**popupOnClick** (`boolean`)
- 默认值：`true`
- 说明：是否在点击输入框时自动弹出下拉面板，默认 true。

**separator** (`string`)
- 默认值：`","`
- 说明：多选模式下，多个值之间的分隔符，默认为英文逗号“,”。

## 技术规范
- Schema ID: https://farris-design.gitee.io/combo-list.schema.json
- 必填字段: ["type"]
- 组件类型: object