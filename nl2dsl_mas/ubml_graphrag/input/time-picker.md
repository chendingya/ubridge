# 组件：time-picker (time-picker)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/time-picker.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a time picker

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of time picker component
- 默认值: `"time-picker"`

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
- 默认值: `true`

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

### require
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

### format
- 类型: `enum`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"HH:mm:ss"`

### showHeader
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### use12Hours
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### hourStep
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `1`

### minuteStep
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `1`

### secondStep
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `1`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`
