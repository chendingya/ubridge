# 组件：tabs (tabs)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/tabs.schema.json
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
- 描述: The unique identifier for a Tabs

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Tabs component
- 默认值: `"tabs"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### contents
- 类型: `array`
- 是否必填: 是
- 描述: 无描述
- 默认值: `[]`

### autoTitleWidth
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### titleWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### titleLength
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `7`

### fill
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`
