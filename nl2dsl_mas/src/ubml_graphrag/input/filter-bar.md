# Filter Bar 筛选条 (`filter-bar`)

Filter Bar 组件用于实现简单筛选功能，支持多种编辑器类型和筛选条件配置。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"filter-bar"`  
- 说明：组件类型字符串

### 外观与交互属性

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置对象  
  - **class** (`string`)：自定义 CSS 类名  
  - **style** (`string`)：内联样式字符串

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见

**disable** (`string`)  
- 默认值：`false`  
- ⚠️ 注意：Schema 中定义为 `string` 类型，但通常应为布尔值，实际使用时建议传入布尔字符串 `"true"`/`"false"`

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否必填（校验用）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位文本

### 业务功能属性（来自参考文档）

**data** (`array<Condition>`)  
- 默认值：`[{id: 'name',fieldCode: 'name',fieldName: '名称',compareType: '0',valueType: 0,value: '示例 1',relation: '1'}]`  
- 说明：被绑定的筛选条件数据

**fields** (`array<FieldConfig>`)  
- 默认值：`[{ id: 'name', code: 'name', labelCode:'name', name: '名称', editor: { type: 'text' } }]`  
- 说明：筛选字段配置

**mode** (`FilterMode`)  
- 默认值：`"editable"`  
- 说明：筛选模式  
- 可选值：`"editable"` | `"display-only"`

**showReset** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示重置按钮

**resetText** (`string`)  
- 默认值：`"清空已选"`  
- 说明：重置按钮显示文字

## 类型定义

### FilterMode
```typescript
type FilterMode = 'editable' | 'display-only'
```

### EditorType
```typescript
type EditorType =
    | 'button-edit'
    | 'check-box'
    | 'combo-list'
    | 'combo-lookup'
    | 'date-picker'
    | 'date-range'
    | 'datetime-picker'
    | 'datetime-range'
    | 'month-picker'
    | 'month-range'
    | 'year-picker'
    | 'year-range'
    | 'input-group'
    | 'lookup'
    | 'number-range'
    | 'number-spinner'
    | 'radio-group'
    | 'text'
```

## FieldConfig 配置项

| 属性名 | 类型 | 说明 |
|--------|------|------|
| id | `string` | 字段 ID |
| code | `string` | 字段标签，字段编号的唯一标识 |
| labelCode | `string` | 字段名称代码 |
| name | `string` | 字段显示名称 |
| editor | `object` | 编辑器配置，包含 `type: EditorType` |

## Condition 配置项

| 属性名 | 类型 | 说明 |
|--------|------|------|
| id | `string` | 唯一性标识 |
| fieldCode | `string` | 字段编号 |
| fieldName | `string` | 字段名称 |
| valueType | `ValueType` | 值类型 |
| value | `string` | 字段值 |

## 使用场景

**基本用法**  
演示文件：`demos/filter-bar/basic.vue`

**是否允许重置**  
演示文件：`demos/filter-bar/show_reset.vue`

**修改重置文字**  
演示文件：`demos/filter-bar/reset_text.vue`

**是否可选择（mode 模式）**  
演示文件：`demos/filter-bar/mode.vue`

## 技术规范

- Schema ID: `https://farris-design.gitee.io/filter-bar.schema.json`
- 必填字段: `["id", "type"]`
- 组件类型: `filter-bar`（默认值）

> **注意**：Schema 定义中的 `disable` 属性类型为 `string`，但实际业务中通常使用布尔语义，使用时需注意类型转换。