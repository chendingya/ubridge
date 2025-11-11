# 组件：external-container (external-container)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/external-container.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Visual Component

## 必需字段
- `externalComponent`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a external-container

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of external-container
- 默认值: `"external-container"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### url
- 类型: `string`
- 是否必填: 否
- 描述: The url that load the schema from

### externalComponent
- 类型: `ojbect`
- 是否必填: 是
- 描述: The unique identifier for component
- 默认值: `{}`
