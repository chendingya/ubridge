# 单选组组件 (radio-group)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a radio-group

**type** (`string`)
- 默认值：`radio-group`
- 说明：The type string of radio-group component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名（class）和内联样式（style）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留数据绑定配置对象，通常由框架内部使用，开发者一般无需手动设置。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用组件，禁用后用户无法切换选项。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：功能同 disabled，设为 true 时禁止用户交互。

**required** (`boolean`)
- 默认值：`false`
- 说明：标记该单选组为必填项，表单验证时若未选择将提示错误。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：设置组件在 Tab 键导航中的顺序索引，默认 -1 表示不参与 Tab 导航。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否可见，设为 false 时完全隐藏组件且不参与布局。

**textField** (`string`)
- 默认值：`name`
- 说明：指定数据源中用于显示文本的字段名，默认为 'name'。

**valueField** (`string`)
- 默认值：`value`
- 说明：指定数据源中用于实际值的字段名，默认为 'value'。

**dataSourceType** (`string`)
- 默认值：`static`
- 说明：数据源类型，可选值如 'static'（静态数据），决定数据加载方式。

**data** (`array`)
- 默认值：无
- 说明：静态数据源数组，每一项应包含 textField 和 valueField 指定的字段。

**bindDataSource** (`string`)
- 默认值：`""`
- 说明：绑定动态数据源的标识符或路径，用于从外部数据服务获取选项列表。

**direction** (`string`)
- 默认值：`horizontal`
- 说明：枚举项排列方向，可选 'horizontal'（横向）或 'vertical'（纵向），默认横向。

## 技术规范
- Schema ID: https://farris-design.gitee.io/radio-group.schema.json
- 必填字段: `type`
- 组件类型: object