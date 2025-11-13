# 文本域 (textarea)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a textarea

**type** (`string`)
- 默认值：`"textarea"`
- 说明：The type string of textarea component
- 必填

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名与内联样式，支持外观定制。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于连接表单模型或外部状态。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用文本框，禁用状态下不可编辑且呈灰色样式。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许编辑内容（与readonly行为类似，但语义更广）。若为false，则用户无法修改内容。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框无内容时显示的提示文字。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置为只读模式，内容不可编辑但可选中复制。

**required** (`boolean`)
- 默认值：`false`
- 说明：标记为必填项，配合表单校验使用。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：设置组件在 Tab 键导航中的顺序，-1 表示不参与导航。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否显示，隐藏时不在页面渲染。

**rows** (`number`)
- 默认值：无
- 说明：设置文本区域默认可见的行数。

**showCount** (`boolean`)
- 默认值：`false`
- 说明：是否在输入框下方显示当前字符数/最大字符数。

**maxLength** (`number`)
- 默认值：`0`
- 说明：限制用户可输入的最大字符数，0 表示无限制。

**updateOn** (`string`)
- 默认值：`"blur"`
- 说明：控制值更新时机，可选 blur（失焦时）或 input（输入时）。

**allowUnlimtedWhenEmpty** (`boolean`)
- 默认值：`true`
- 说明：当 maxLength 为 0 时，若此属性为 true，则允许无限输入；否则仍受限制。

**autoHeight** (`boolean`)
- 默认值：`false`
- 说明：是否根据内容自动撑开文本框高度。

## 技术规范
- Schema ID: https://farris-design.gitee.io/switch.schema.json
- 必填字段: `["type"]`
- 组件类型: object