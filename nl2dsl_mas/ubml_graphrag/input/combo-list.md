# 组件：combo-list (combo-list)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/combo-list.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Input Component

## 必需字段
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 否
- 描述: The unique identifier for a combo list

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of number combo list component
- 默认值: `"combo-list"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### binding
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### disabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### enableClear
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### editable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### enableLinkLabel
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### label
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### lableWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"请选择"`

### idField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"id"`

### valueField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"id"`

### titleField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"name"`

### textField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"name"`

### dataSourceType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"static"`

### data
- 类型: `array`
- 是否必填: 否
- 描述: 无描述

### remote
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### readonly
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### required
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### tabindex
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `-1`

### textAlign
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"left"`
- 枚举取值: "left", "middle", "right"

### multiSelect
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### maxLength
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### onBlur
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### onClickLinkLabel
- 类型: `sting`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### maxHeight
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `350`

### minPanelWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `160`

### popupOnClick
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### separator
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `","`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`
