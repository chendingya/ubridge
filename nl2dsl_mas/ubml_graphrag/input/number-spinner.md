# 组件：number-spinner (number-spinner)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/number-spinner.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a number spinner

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of number spinner component
- 默认值: `"number-spinner"`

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

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"请输入数字"`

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

### precision
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `0`

### min
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### step
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `1`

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

### nullable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### max
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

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

### showZero
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### useThousands
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### keyboard
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### bigNumber
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`
