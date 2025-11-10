# 组件：combo-tree (combo-tree)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/combo-list.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a combo list

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of number combo list component
- 默认值: `"combo-tree"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### binding
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### editable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### enableLinkLabel
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### label
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### lableWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### valueField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"id"`

### titleField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"name"`

### textField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"name"`

### data
- 类型: `array`
- 是否必填: 否
- 描述: 无描述

### readonly
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### required
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### tabindex
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `-1`

### textAlign
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"left"`
- 枚举取值: "left", "middle", "right"

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### onBlur
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### onClickLinkLabel
- 类型: `sting`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### formatter
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### customRowStatus
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### minPanelWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `160`
