# 组件：code-editor (code-editor)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/code-editor.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Code Editor Component

## 必需字段
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a Code Editor

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Code Editor component
- 默认值: `"code-editor"`

### language
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"json"`

### theme
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"vs-dark"`

### readonly
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### monacoEditorOptions
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### configPath
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"assets/monaco-editor.config.json"`

### modalTitle
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### onSubmitModal
- 类型: `function`
- 是否必填: 否
- 描述: 无描述
