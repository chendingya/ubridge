# 分割面板组件 (splitter-pane)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a splitter

**type** (`string`)
- 默认值：`splitter-pane`
- 必填
- 说明：The type string of splitter component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于定义组件的自定义样式类名和内联样式。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**size** (`object`)
- 默认值：`{}`
- 说明：定义面板的初始尺寸。
- 子属性：
  - **width** (`number`)
  - **height** (`strnumbering`)

**collapsable** (`boolean`)
- 默认值：`false`
- 说明：是否允许面板被折叠。设为 true 时，用户可通过交互操作收起面板，默认为 false。

**contents** (`array`)
- 默认值：`[]`
- 必填
- 说明：面板内部承载的子组件或内容数组。此为必需属性，不能为空。

**minHeight** (`number`)
- 无默认值
- 说明：面板允许的最小高度（像素），防止过度缩小时影响内容展示，默认为 0。

**minWidth** (`number`)
- 无默认值
- 说明：面板允许的最小宽度（像素），防止过度缩小时影响布局，默认为 0。

**position** (`string`)
- 默认值：`left`
- 说明：面板在容器中的位置，可选值包括 'left', 'center', 'right', 'top', 'bottom'，默认为 'left'。
- 可选值：`left` | `center` | `right` | `top` | `bottom`

**resizable** (`boolean`)
- 默认值：`false`
- 说明：是否允许用户拖拽调整面板尺寸，默认为 false。

**visible** (`number`)
- 默认值：`true`
- 说明：控制面板是否可见。注意：schema 中类型标注为 number，但 props 中为 Boolean 类型且默认 true，建议修正为 boolean 类型以保持一致性。

## 技术规范
- Schema ID: https://farris-design.gitee.io/splitter-pane.schema.json
- 必填字段: id, type, contents
- 组件类型: object