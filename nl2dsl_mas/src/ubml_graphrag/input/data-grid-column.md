# 组件：data-grid-column (data-grid-column)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/data-grid-column.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris data-grid-column Component

## 必需字段
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a data-grid-column
- 默认值: `""`

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of data-grid-column component
- 默认值: `"data-grid-column"`

### allowGrouping
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### colspan
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### dataType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### editor
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### field
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### filterable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### fixed
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 枚举取值: "left", "right"

### align
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"left"`
- 枚举取值: "left", "center", "right"

### halign
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"left"`
- 枚举取值: "left", "center", "right"

### title
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### readonly
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### resizable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### rowspan
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### showTips
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### sort
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"none"`
- 枚举取值: "asc", "desc", "none"

### sortable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### sortOrder
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### tipMode
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 枚举取值: "allways", "auto"

### valign
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"middle"`
- 枚举取值: "top", "middle", "bottom"

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### width
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `120`
