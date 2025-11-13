# 下拉树形选择器 (combo-tree)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a combo list

**type** (`string`)
- 默认值：`combo-tree`
- 说明：The type string of number combo list component

**appearance** (`object`)
- 默认值：`{}`
- 说明：组件的外观定制配置，包含 class（自定义 CSS 类名）和 style（内联样式字符串）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定相关配置对象，通常用于低代码平台中连接数据模型（参考通用 Farris 绑定机制）。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许用户手动编辑输入框内容，默认为 true（注意：props 默认值为 false，但 schema 默认值为 true，以 schema 为准）。

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：是否启用链接样式的标签显示（点击可触发 onClickLinkLabel 回调），默认不启用。

**label** (`string`)
- 默认值：`""`
- 说明：输入框左侧的标签文本。

**lableWidth** (`number`)
- 无默认值
- 说明：标签区域的宽度，单位为像素。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框为空时显示的占位提示文本。

**valueField** (`string`)
- 默认值：`"id"`
- 说明：指定数据项中作为实际值（value）的字段名，默认为 'id'。

**titleField** (`string`)
- 默认值：`"name"`
- 说明：指定数据项中用于鼠标悬停时显示 title 提示的字段名，默认为 'name'。

**textField** (`string`)
- 默认值：`"name"`
- 说明：指定数据项中用于显示文本内容的字段名，默认为 'name'。

**data** (`array`)
- 无默认值
- 说明：树形数据源数组，每一项为包含 id、name 等字段的对象，支持嵌套 children。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否为只读状态，禁止用户交互，默认为 false。

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，影响表单验证逻辑。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件的 tab 键导航顺序索引，默认为 -1（不参与 tab 导航）。

**textAlign** (`string`)
- 默认值：`"left"`
- 说明：输入框内文本的水平对齐方式，可选 left / middle / right，默认左对齐。
- 可选值：`left` | `middle` | `right`

**visible** (`boolean`)
- 默认值：`true`
- 说明：组件是否可见，默认为 true。

**onBlur** (`string`)
- 默认值：`""`
- 说明：输入框失去焦点时触发的回调函数名称（字符串形式，用于低代码事件绑定）。

**onClickLinkLabel** (`string`)
- 默认值：`""`
- 说明：当 enableLinkLabel 为 true 时，点击链接标签触发的回调函数名称（字符串形式）。

**formatter** (`object`)
- 默认值：`null`
- 说明：(Schema 中无描述)

**customRowStatus** (`object`)
- 默认值：`null`
- 说明：(Schema 中无描述)

**minPanelWidth** (`number`)
- 默认值：`160`
- 说明：下拉面板的最小宽度（单位：px），默认为 160。

## 技术规范
- Schema ID: https://farris-design.gitee.io/combo-list.schema.json
- 必填字段: ["id", "type"]
- 组件类型: object