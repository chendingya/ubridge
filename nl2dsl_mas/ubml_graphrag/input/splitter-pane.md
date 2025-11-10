# 组件：splitter-pane (splitter-pane)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/splitter-pane.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Container Component

## 必需字段
- `contents`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a splitter

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of splitter component
- 默认值: `"splitter-pane"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### size
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### collapsable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### contents
- 类型: `array`
- 是否必填: 是
- 描述: 无描述
- 默认值: `[]`

### minHeight
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### minWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### position
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"left"`
- 枚举取值: "left", "center", "right", "top", "bottom"

### resizable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### visible
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`
