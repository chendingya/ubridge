# 开关组件 (switch)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a switch

**type** (`string`)
- 默认值：`switch`
- 说明：The type string of switch component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义 CSS 类名与内联样式。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留数据绑定配置项，用于连接表单或数据模型。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用开关，禁用时用户无法操作且视觉置灰。

**onBackground** (`string`)
- 默认值：`""`
- 说明：开关处于“开启”状态时的背景色，接受 CSS 颜色值。

**offBackground** (`string`)
- 默认值：`""`
- 说明：开关处于“关闭”状态时的背景色，接受 CSS 颜色值。

**onColor** (`string`)
- 默认值：`""`
- 说明：开关“开启”状态时的文字颜色，接受 CSS 颜色值。

**offColor** (`string`)
- 默认值：`""`
- 说明：开关“关闭”状态时的文字颜色，接受 CSS 颜色值。

**onLabel** (`string`)
- 默认值：`""`
- 说明：开关“开启”状态时显示的自定义文字标签。

**offLabel** (`string`)
- 默认值：`""`
- 说明：开关“关闭”状态时显示的自定义文字标签。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否只读，表现同 disabled，但语义上更强调“不可更改”而非“不可交互”。

**size** (`enum`)
- 默认值：`medium`
- 说明：开关尺寸，可选 small（小号）、medium（中号，默认）、large（大号）。
- 可选值：`small` | `medium` | `large`

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，影响表单验证逻辑，不影响视觉或交互。

## 技术规范
- Schema ID: https://farris-design.gitee.io/switch.schema.json
- 必填字段: `type`
- 组件类型: object