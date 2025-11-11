# 组件：tab-page (tab-page)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/tab-page.schema.json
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
- 描述: The unique identifier for a tab-page Item

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of tab-page Item component
- 默认值: `"tab-page"`

### contents
- 类型: `array`
- 是否必填: 是
- 描述: 无描述
- 默认值: `[]`

### title
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"标题"`

### disabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### removeable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### show
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### toolbar
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### tabWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### toolbarPosition
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"inHead"`

### customTitleClass
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### onTabChange
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"切换标签页事件"`

### onTabRemove
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"移除标签页事件"`
