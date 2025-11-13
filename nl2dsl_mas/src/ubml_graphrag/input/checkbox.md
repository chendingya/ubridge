# 复选框组件 (check-box)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a check box

**type** (`string`)
- 默认值：`check-box`
- 说明：The type string of check box component

**appearance** (`object`)
- 默认值：`{}`
- 说明：自定义外观样式，包含 CSS 类名（class）和内联样式（style）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于关联数据源字段、格式化规则等（具体结构依框架实现而定）。

**disabled** (`string`)
- 默认值：`false`
- 说明：是否禁用复选框，设为 true 时用户无法交互且通常呈现灰色状态。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否可编辑，设为 false 时禁止用户修改复选框状态（具体行为由实现决定）。

**placeholder** (`string`)
- 默认值：`""`
- 说明：占位提示文本（复选框组件通常不使用此属性，建议留空或忽略）。

**text** (`string`)
- 默认值：`""`
- 说明：复选框右侧显示的文本标签内容。

**value** (`string`)
- 默认值：`""`
- 说明：复选框选中时所代表的值，通常用于表单提交或数据绑定。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：只读状态，设为 true 时禁止用户修改值，但可能仍可获得焦点（具体行为取决于组件实现）。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：Tab 键导航顺序索引，-1 表示该复选框不可通过 Tab 键聚焦。

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否可见，设为 false 时组件将从界面中隐藏（不影响数据绑定）。

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，用于表单验证，设为 true 时表示用户必须选中该复选框。

## 技术规范
- Schema ID: https://farris-design.gitee.io/check-box.schema.json
- 必填字段: `type`
- 组件类型: object