# 表单组 (form-group)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a form group

**type** (`string`)
- 默认值：`"form-group"`
- 必填
- 说明：The type string of form group component

**appearance** (`object`)
- 默认值：`{}`
- 说明：(Schema 中无描述)
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**editor** (`object`)
- 默认值：`null`
- 必填
- 说明：(Schema 中无描述)

**label** (`string`)
- 默认值：`""`
- 说明：(Schema 中无描述)

**lableWidth** (`number`)
- 无默认值
- 说明：(Schema 中无描述)

**binding** (`object`)
- 默认值：`{}`
- 说明：(Schema 中无描述)

**visible** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**errors** (`object`)
- 默认值：`null`
- 说明：(Schema 中无描述)

## 技术规范
- Schema ID: https://farris-design.gitee.io/form-group.schema.json
- 必填字段: `id`, `type`, `editor`
- 组件类型: object