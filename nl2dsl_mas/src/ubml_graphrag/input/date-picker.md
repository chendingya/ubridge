# 组件：date-picker (date-picker)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/date-picker.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for date picker

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of date picker
- 默认值: `"date-picker"`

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

### disabled
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### editable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"请选择日期"`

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

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### displayFormat
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"yyyy-MM-dd"`

### valueFormat
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"yyyy-MM-dd"`

### maxDate
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### minDate
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### showTime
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
