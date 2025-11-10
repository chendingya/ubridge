# 组件：component (component)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/component.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Visual Component

## 必需字段
- `contents`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a component

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of component
- 默认值: `"component"`

### componentType
- 类型: `string`
- 是否必填: 否
- 描述: The type string of component

### viewModel
- 类型: `string`
- 是否必填: 否
- 描述: The viewModel string of component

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

### onInit
- 类型: `string`
- 是否必填: 否
- 描述: 初始化事件
- 默认值: `""`

### onAfterViewInit
- 类型: `string`
- 是否必填: 否
- 描述: 视图初始化后事件
- 默认值: `""`
