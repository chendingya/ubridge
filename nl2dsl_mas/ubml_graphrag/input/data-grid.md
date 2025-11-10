# 组件：data-grid (data-grid)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/data-grid.schema.json
- **Schema 版本**: https://json-schema.org/draft/2020-12/schema

## 概述
A Farris Data Grid Component

## 必需字段
- `columns`
- `id`
- `type`

## 属性说明
### id
- 类型: `string`
- 是否必填: 是
- 描述: The unique identifier for a Input Group

### type
- 类型: `string`
- 是否必填: 是
- 描述: The type string of Input Group component
- 默认值: `"data-grid"`

### appearance
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{}`

### fit
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### showStripe
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### showBorder
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### showSetting
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### size
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### dataSource
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### columns
- 类型: `array`
- 是否必填: 是
- 描述: 无描述
- 默认值: `[]`

### identifyField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述

### editable
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### disabled
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### fieldEditable
- 类型: `boolean`
- 是否必填: 否
- 描述: 是否可编辑
- 默认值: `false`

### cell
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### column
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### command
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### contextMenu
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### customizaiton
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### edit
- 类型: `obejct`
- 是否必填: 否
- 描述: 无描述

### filter
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### footer
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### group
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### header
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### pagination
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### row
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### rowNumber
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### onClickRow
- 类型: `string`
- 是否必填: 否
- 描述: 行点击事件
- 默认值: `""`

### onSelectionChange
- 类型: `string`
- 是否必填: 否
- 描述: 行切换事件
- 默认值: `""`

### onPageIndexChanged
- 类型: `string`
- 是否必填: 否
- 描述: 切换页码事件
- 默认值: `""`

### onPageSizeChanged
- 类型: `string`
- 是否必填: 否
- 描述: 分页条数变化事件
- 默认值: `""`

### selection
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### sort
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### summary
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### toolbar
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### visualization
- 类型: `(any)`
- 是否必填: 否
- 描述: 无描述

## 支持事件
该组件支持以下事件：
- **onClickRow**: 行点击事件
- **onSelectionChange**: 行切换事件
- **onPageIndexChanged**: 切换页码事件
- **onPageSizeChanged**: 分页条数变化事件
