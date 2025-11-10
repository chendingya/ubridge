# 组件：section-toolbar-item (section-toolbar-item)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/section-toolbar-item.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Toolbar Item Component

## 必需字段
- `id`
- `text`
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
- 默认值: `"section-toolbar-item"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### text
- 类型: `string`
- 是否必填: 是
- 描述: 按钮
- 默认值: `"按钮"`

### icon
- 类型: `string`
- 是否必填: 否
- 描述: 图标
- 默认值: `""`

### disabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 禁用
- 默认值: `false`

### onClick
- 类型: `string`
- 是否必填: 否
- 描述: 点击事件
- 默认值: `""`
