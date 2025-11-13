# 复选框组 (check-group)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a check box

**type** (`string`)
- 默认值：`check-group`
- 说明：The type string of check box component
- 必填

**appearance** (`object`)
- 默认值：`{}`
- 说明：组件的外观样式配置，包含自定义 CSS 类名（class）和内联样式（style）。该属性用于扩展组件的视觉表现，不影响功能逻辑。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于关联组件与外部数据模型（如表单域）。具体结构由框架内部处理，通常无需手动配置。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用整个复选框组。设为 `true` 时，所有复选框均不可交互且呈禁用态。默认值为 `false`。

**textField** (`string`)
- 默认值：`name`
- 说明：指定数据源数组中用于显示文本的字段名。默认为 `'name'`，即从每个数据项的 `name` 属性读取显示文本。

**valueField** (`string`)
- 默认值：`value`
- 说明：指定数据源数组中用于获取选项值的字段名。默认为 `'value'`，即从每个数据项的 `value` 属性读取实际值。

**dataSourceType** (`string`)
- 默认值：`static`
- 说明：数据源类型，决定 `data` 属性的数据来源方式（如 `'static'` 表示静态数据）。当前 schema 默认为 `'static'`，但 props 文件未明确此属性，需结合框架上下文理解。

**data** (`array`)
- 默认值：无
- 说明：复选框组的选项数据源，格式为对象数组。每个对象应包含由 `textField` 和 `valueField` 指定的字段，默认结构为 `{ name: string, value: any }`。

**bindDataSource** (`string`)
- 默认值：`""`
- 说明：绑定的数据源标识符（如变量名或路径），用于在动态数据场景下关联外部数据。默认为空字符串，表示无绑定。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：只读模式。设为 `true` 时，复选框组不可编辑，但视觉上可能不同于 `disabled`。props 中注明其作用“同 disabled”，但语义上更侧重于内容不可变。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件的 Tab 键索引，控制键盘导航顺序。默认值 `-1` 表示不参与 Tab 导航（注意：props 中默认为 `0`，schema 默认为 `-1`，以 schema 为准）。

**separator** (`string`)
- 默认值：`,`
- 说明：当组件值以字符串形式输出时，用于分隔多个选中值的字符。默认为逗号 `','`。

**name** (`string`)
- 默认值：`""`
- 说明：组件名称，用于在表单中区分多个同类型组件实例。默认为空字符串。

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项。该属性影响表单验证逻辑，但复选框组本身通常通过选中项数量判断是否满足必填要求。

**direction** (`string`)
- 默认值：`horizontal`
- 说明：复选框的排列方向。可选值为 `'horizontal'`（横向，默认）或 `'vertical'`（纵向），控制选项的布局方式。
- 可选值：`horizontal` | `vertical`

## 技术规范
- Schema ID: https://farris-design.gitee.io/check-box.schema.json
- 必填字段: `type`
- 组件类型: object