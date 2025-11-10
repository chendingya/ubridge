# 组件：textarea (textarea)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/switch.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a textarea

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of textarea component
- 默认值: `"textarea"`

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

### rows
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### showCount
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### maxLength
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `0`

### updateOn
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"blur"`

### allowUnlimtedWhenEmpty
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### autoHeight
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
