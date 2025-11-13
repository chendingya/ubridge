# 列表视图 (list-view)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for list-view

**type** (`string`)
- 默认值：`"list-view"`
- 必填
- 说明：The type string of list-view

**appearance** (`object`)
- 默认值：`{}`
- 说明：自定义外观样式配置，包含 class（CSS 类名）和 style（内联样式字符串）两个子属性，用于覆盖组件默认样式。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留的数据绑定配置对象，当前无预设字段，可用于扩展绑定逻辑或与外部状态系统对接。

**disable** (`string`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许编辑列表项内容。默认为 true，设置为 false 时用户无法修改数据。

**placeholder** (`string`)
- 默认值：`""`
- 说明：列表为空时显示的占位提示文本。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否为只读模式。启用后用户无法进行选择、拖拽、删除等操作，但不影响数据展示。

**require** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项。在表单上下文中使用时，若为 true，则用户必须选择至少一项才能提交。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件在页面 Tab 键导航中的顺序索引。-1 表示不可聚焦，0 或正整数表示可聚焦且按数值排序。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否显示。设置为 false 时组件将从界面隐藏（display: none）。

## 技术规范
- Schema ID: https://farris-design.gitee.io/list-view.schema.json
- 必填字段: `["id", "type"]`
- 组件类型: object