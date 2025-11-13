# 按钮组件 (button)

## 属性说明

**id** (`string`)
- 必填
- 说明：按钮组件的唯一标识

**type** (`string`)
- 默认值：`button`
- 必填
- 说明：按钮的视觉样式类型，可选值包括 primary（主按钮）、secondary（次按钮）、success（成功）、warning（警告）、danger（危险）、link（链接）等。

**appearance** (`object`)
- 默认值：`{}`
- 说明：按钮组件的外观样式
  - **class** (`string`)
    - 默认值：无
    - 说明：按钮组件的 CSS 类名（字符串形式，如 'my-btn'）
  - **style** (`string`)
    - 默认值：无
    - 说明：按钮组件的内联样式（字符串形式，如 'color: red;'）

**disable** (`boolean`)
- 默认值：`false`
- 说明：是否禁用按钮，设为 true 时按钮不可点击且呈现禁用样式。

**text** (`string`)
- 默认值：`""`
- 说明：按钮组件的文本

**textAlign** (`string`)
- 默认值：`left`
- 说明：按钮组件的文本对齐方式
- 可选值：`left` | `middle` | `right`

**visible** (`boolean`)
- 默认值：`true`
- 说明：按钮组件的可见状态

**onClick** (`string`)
- 默认值：`""`
- 说明：点击按钮时触发的事件处理逻辑，通常填写事件处理函数名称或表达式。

## 技术规范
- Schema ID: https://farris-design.gitee.io/button.schema.json
- 必填字段: ["id", "type"]
- 组件类型: object