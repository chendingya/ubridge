# 响应式工具栏项 (response-toolbar-item)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Response Toolbar

**type** (`string`)
- 默认值：`response-toolbar-item`
- 必填
- 说明：The type string of Response Toolbar

**appearance** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)
- 子属性：
  - **class** (`string`)
    - 默认值：`btn-secondary`

**alignment** (`string`)
- 默认值：`right`
- 说明：对齐

**text** (`string`)
- 默认值：`按钮`
- 必填
- 说明：文本

**icon** (`string`)
- 默认值：`""`
- 说明：图标

**disabled** (`boolean`)
- 默认值：`false`
- 说明：禁用

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否可见

**onClick** (`string`)
- 默认值：`""`
- 说明：点击事件

**tipsEnable** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**tipsText** (`string`)
- 默认值：`""`
- 说明：(Schema 中无描述)

**dropdownClass** (`string`)
- 默认值：`""`
- 说明：处于下拉菜单时的样式

## 技术规范
- Schema ID: https://farris-design.gitee.io/response-toolbar-item.schema.json
- 必填字段: `id`, `type`, `text`
- 组件类型: object