# 组件：lookup (lookup)

## 元信息
- **Schema ID**: https://farris-design.gitee.io/lookup.schema.json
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
- 默认值: `"lookup"`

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
- 默认值: `"帮助"`

### lableWidth
- 类型: `number`
- 是否必填: 否
- 描述: 无描述

### placeholder
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"请选择"`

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

### visible
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### textField
- 类型: `string`
- 是否必填: 否
- 描述: 帮助显示文本字段
- 默认值: `""`

### mappingFields
- 类型: `object`
- 是否必填: 否
- 描述: 帮助字段映射
- 默认值: `{}`

### uri
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### dataSource
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### displayType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"list"`

### onUpdate:dataMapping
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### onClear
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### context
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### enableToSelect
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### idValue
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `""`

### multiSelect
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### separator
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `","`

### fitColumns
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### enableFavorite
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### enableUserData
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### showSelections
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### treeToList
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### navTreeToList
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### showNavigation
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### dictPicking
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### dictPicked
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### enableSearchBar
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### searchAnyField
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### dialog
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### idField
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"id"`

### pagination
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### allowFreeInput
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### loadTreeDataType
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"default"`

### onlySelectLeaf
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"default"`

### enableFullTree
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### beforeLoadData
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### beforeSelectData
- 类型: `object`
- 是否必填: 否
- 描述: 无描述

### enableCascade
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### showCascadeControl
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

### cascadeItems
- 类型: `object`
- 是否必填: 否
- 描述: 无描述
- 默认值: `{"both": true, "up": true, "down": true, "disable": true}`

### cascadeStatus
- 类型: `string`
- 是否必填: 否
- 描述: 无描述
- 默认值: `"both"`

### expandLevel
- 类型: `number`
- 是否必填: 否
- 描述: 无描述
- 默认值: `0`

### enableClear
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `true`

### enableTitle
- 类型: `boolean`
- 是否必填: 否
- 描述: 无描述
- 默认值: `false`

## 忽略字段
以下字段在某些场景下应该被忽略：
- `id`
- `appearance`
- `binding`
- `visible`

## 支持事件
该组件支持以下事件：
- **dictPicking**: 帮助前事件
- **dictPicked**: 帮助后事件
- **beforeSelectData**: 数据选择确认前事件
- **beforeLoadData**: 数据加载前事件
