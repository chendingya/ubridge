# 组件：response-toolbar-item (response-toolbar-item)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/response-toolbar-item.schema.json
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
- 默认值: `"response-toolbar-item"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### alignment
- 类型: `string`
- 是否必填: 否
- 描述: 对齐
- 默认值: `"right"`

### text
- 类型: `string`
- 是否必填: 是
- 描述: 文本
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

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 是否可见
- 默认值: `true`

### onClick
- 类型: `string`
- 是否必填: 否
- 描述: 点击事件
- 默认值: `""`

### tipsEnable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### tipsText
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### dropdownClass
- 类型: `string`
- 是否必填: 否
- 描述: 处于下拉菜单时的样式
- 默认值: `""`
