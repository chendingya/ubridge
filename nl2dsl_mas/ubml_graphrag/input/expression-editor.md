# 组件：expression-editor (expression-editor)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/expression-editor.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Expression Editor Component

## 必需字段
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a Expression Editor

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Expression Editor component
- 默认值: `"expression-editor"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### beforeOpen
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### modelValue
- 类型: `string`
- 是否必填: 否
- 描述: The value of Expression Editor
- 默认值: `""`

### variables
- 类型: `array`
- 是否必填: 否
- 描述: The variables of Expression Editor
- 默认值: `[]`

### entities
- 类型: `array`
- 是否必填: 否
- 描述: The entities of Expression Editor
- 默认值: `[]`

### onSubmitModal
- 类型: `function`
- 是否必填: 否
- 描述: The event of Expression Editor

### onExpressionChanged
- 类型: `function`
- 是否必填: 否
- 描述: The event of Expression Editor

### esprimaPath
- 类型: `string`
- 是否必填: 否
- 描述: The path of esprima
- 默认值: `"assets/esprima-config.json"`

### singleExpand
- 类型: `boolean`
- 是否必填: 否
- 描述: The singleExpand of Expression Editor
- 默认值: `true`

### showMessage
- 类型: `boolean`
- 是否必填: 否
- 描述: The showMessage of Expression Editor
- 默认值: `false`

### dialogTitle
- 类型: `string`
- 是否必填: 否
- 描述: The dialogTitle of Expression Editor
- 默认值: `"表达式编辑器"`

### dialogWidth
- 类型: `string`
- 是否必填: 否
- 描述: The dialogWidth of Expression Editor
- 默认值: `975`

### dialogHeight
- 类型: `string`
- 是否必填: 否
- 描述: The dialogHeight of Expression Editor
- 默认值: `600`

### beforeSubmit
- 类型: `function`
- 是否必填: 否
- 描述: The beforeSubmit of Expression Editor

### showMessageType
- 类型: `boolean`
- 是否必填: 否
- 描述: The showMessageType of Expression Editor
- 默认值: `false`
