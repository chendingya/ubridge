# 组件：response-toolbar (response-toolbar)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/response-toolbar.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Toolbar Component

## 必需字段
- `buttons`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a Response Toolbar

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Response Toolbar
- 默认值: `"response-toolbar"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### alignment
- 类型: `string`
- 是否必填: 否
- 描述: The alignment of Response Toolbar Button.
- 默认值: `"right"`

### buttons
- 类型: `array`
- 是否必填: 是
- 描述: The items of Response Toolbar.
- 默认值: `[]`

### buttonSize
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`
