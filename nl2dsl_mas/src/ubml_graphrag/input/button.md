# 组件：button (button)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/button.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
按钮组件

## 必需字段
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: 按钮组件的唯一标识

### type
- 类型: `string`
- 是否必填: 是
- 描述: 按钮组件的类型标识
- 默认值: `"button"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 按钮组件的外观样式
- 默认值: `{}`

### disable
- 类型: `string`
- 是否必填: 否
- 描述: 按钮组件的禁用状态
- 默认值: `false`

### text
- 类型: `string`
- 是否必填: 否
- 描述: 按钮组件的文本
- 默认值: `""`

### textAlign
- 类型: `string`
- 是否必填: 否
- 描述: 按钮组件的文本对齐方式
- 默认值: `"left"`
- 枚举取值: "left", "middle", "right"

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 按钮组件的可见状态
- 默认值: `true`

### onClick
- 类型: `sting`
- 是否必填: 否
- 描述: 按钮组件的点击事件
- 默认值: `""`
