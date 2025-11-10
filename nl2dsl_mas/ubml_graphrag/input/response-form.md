# 组件：response-form (response-form)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/response-form.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Data Collection Component

## 必需字段
- `contents`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a form group

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of form group component
- 默认值: `"response-form"`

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

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### labelAutoOverflow
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`
