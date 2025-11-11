# 组件：radio-group (radio-group)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/radio-group.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a radio-group

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of radio-group component
- 默认值: `"radio-group"`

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
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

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

### textField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"name"`

### valueField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"value"`

### dataSourceType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"static"`

### data
- 类型: `array`
- 是否必填: 否
- 描述: 无描述

### bindDataSource
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### direction
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"horizontal"`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`
