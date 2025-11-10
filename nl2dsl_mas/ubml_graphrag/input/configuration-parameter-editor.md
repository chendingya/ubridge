# 组件：configuration-parameter-editor (configuration-parameter-editor)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/configuration-parameter-editor.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Component

## 属性说明
### type
- 类型: `string`
- 是否必填: 否
- 描述: The type string of configuration-parameter-editor
- 默认值: `"configuration-parameter-editor"`

### parameterDescriptors
- 类型: `array`
- 是否必填: 否
- 描述: Description of parameters to be configured
- 默认值: `[]`

### formContextData
- 类型: `object`
- 是否必填: 否
- 描述: Form context data
- 默认值: `{}`

### beforeOpen
- 类型: `function`
- 是否必填: 否
- 描述: Before opening the configuration dialog, the callback function is executed
