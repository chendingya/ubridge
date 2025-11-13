# 数字微调器 (number-spinner)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a number spinner

**type** (`string`)
- 默认值：`number-spinner`
- 说明：The type string of number spinner component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件外观的 CSS 类名与内联样式。
  - **class** (`string`)
    - 默认值：无
    - 说明：(Schema 中无描述)
  - **style** (`string`)
    - 默认值：无
    - 说明：(Schema 中无描述)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留的数据绑定配置对象，用于框架内部数据流管理。

**editable** (`boolean`)
- 默认值：`true`
- 说明：控制输入框是否允许用户编辑内容，默认为 true。

**placeholder** (`string`)
- 默认值：`请输入数字`
- 说明：输入框为空时显示的提示文本，默认为“请输入数字”。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置为 true 时，用户不可修改输入内容，但可聚焦与复制。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：设置为 true 时，组件完全禁用，不可交互且视觉置灰。

**required** (`boolean`)
- 默认值：`false`
- 说明：标记为必填项，配合表单验证使用，不影响 UI 显示。

**precision** (`number`)
- 默认值：`0`
- 说明：数值保留的小数位数，默认为 0（整数）。

**min** (`number`)
- 默认值：无
- 说明：允许输入的最小数值，超出将被限制或校验失败。

**step** (`number`)
- 默认值：`1`
- 说明：点击微调按钮时的数值变化步长，默认为 1。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：控制组件在 Tab 键导航中的顺序，默认 -1 表示不参与导航。

**textAlign** (`string`)
- 默认值：`left`
- 说明：输入框内文本的水平对齐方式，支持 left / middle / right，默认 left。
- 可选值：`left` | `middle` | `right`

**nullable** (`boolean`)
- 默认值：`false`
- 说明：是否允许值为空（null 或 undefined），默认 false。

**max** (`number`)
- 默认值：无
- 说明：允许输入的最大数值，超出将被限制或校验失败。

**onBlur** (`string`)
- 默认值：`""`
- 说明：输入框失去焦点时触发的回调函数名称或表达式。

**onClickLinkLabel** (`string`)
- 默认值：`""`
- 说明：点击关联标签时触发的回调函数名称或表达式。

**showZero** (`boolean`)
- 默认值：`true`
- 说明：数值为 0 时是否显示“0”，默认 true；设为 false 则显示为空。

**useThousands** (`boolean`)
- 默认值：`true`
- 说明：是否启用千分位分隔符（如 1,000），默认 true。

**keyboard** (`boolean`)
- 默认值：`true`
- 说明：是否启用键盘快捷键（如方向键、PageUp/Down）调整数值，默认 true。

**bigNumber** (`boolean`)
- 默认值：`false`
- 说明：是否启用大数支持（如超过 Number.MAX_SAFE_INTEGER），默认 false。

## 技术规范
- Schema ID: https://farris-design.gitee.io/number-spinner.schema.json
- 必填字段: ["type"]
- 组件类型: object