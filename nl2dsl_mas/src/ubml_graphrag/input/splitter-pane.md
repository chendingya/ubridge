# 分割面板 (splitter-pane)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a splitter

**type** (`string`)
- 默认值：`"splitter-pane"`
- 必填
- 说明：The type string of splitter component

**appearance** (`object`)
- 默认值：`{}`
- 说明：(Schema 中无描述)
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**size** (`object`)
- 默认值：`{}`
- 说明：(Schema 中无描述)
- 子属性：
  - **width** (`number`)
  - **height** (`strnumbering`)

**collapsable** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**contents** (`array`)
- 默认值：`[]`
- 必填
- 说明：(Schema 中无描述)

**minHeight** (`number`)
- 无
- 说明：(Schema 中无描述)

**minWidth** (`number`)
- 无
- 说明：(Schema 中无描述)

**position** (`string`)
- 默认值：`"left"`
- 说明：(Schema 中无描述)
- 可选值：`left` | `center` | `right` | `top` | `bottom`

**resizable** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**visible** (`number`)
- 默认值：`true`
- 说明：(Schema 中无描述)

## 技术规范
- Schema ID: https://farris-design.gitee.io/splitter-pane.schema.json
- 必填字段: id, type, contents
- 组件类型: object