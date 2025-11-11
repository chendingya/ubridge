# 组件：input-group (input-group)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/input-group.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a Input Group

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Input Group component
- 默认值: `"input-group"`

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

### formatValidation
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

### labelWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### readonly
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### disabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### required
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### tabIndex
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `-1`

### maxLength
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### textAlign
- 类型: `enum`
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

### addonDisabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### addonContent
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### autoHeight
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### enableAddon
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### addonType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"button"`
- 枚举取值: "button", "static"

### enableClear
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### enableViewPassword
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### inputType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"input"`
- 枚举取值: "input", "password", "text"

### maxHeight
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `500`

### popUp
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### groupText
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### onClickHandle
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### showButtonWhenDisabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### onClear
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### updateOn
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"blur"`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`
