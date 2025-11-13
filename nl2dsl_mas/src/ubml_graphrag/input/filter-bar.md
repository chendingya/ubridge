# 筛选条 (filter-bar)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：筛选条的唯一标识符。

**type** (`string`)  
- 默认值：`"filter-bar"`  
- 说明：组件类型字符串，固定为 `"filter-bar"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件外观样式的配置对象。  
  - **class** (`string`)：自定义 CSS 类名。  
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时决定）。

**disable** (`string`)  
- 默认值：`false`  
- 说明：控制组件是否禁用。注意：Schema 中类型为 `string`，但语义上应为布尔值，实际使用中建议传入 `"true"` / `"false"` 字符串或根据实现确认。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许编辑筛选条件。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，用于控制键盘焦点顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。

---

### 扩展属性（来自参考文档）

以下属性未在 JSON Schema 中定义，但出现在参考文档中，可能由运行时或高层封装提供：

**data** (`array<Condition>`)  
- 默认值示例：`[{id: 'name', fieldCode: 'name', fieldName: '名称', compareType: '0', valueType: 0, value: '示例 1', relation: '1'}]`  
- 说明：当前已设置的筛选条件列表。

**fields** (`array<FieldConfig>`)  
- 默认值示例：`[{ id: 'name', code: 'name', labelCode:'name', name: '名称', editor: { type: 'text' } }]`  
- 说明：可筛选字段的配置集合。

**mode** (`string`，取值为 `FilterMode`)  
- 默认值：`"editable"`  
- 可选值：`"editable"` | `"display-only"`  
- 说明：筛选条模式，控制是否可交互选择。

**resetText** (`string`)  
- 默认值：`"清空已选"`  
- 说明：重置按钮显示的文本。

**showReset** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示“重置”按钮。

---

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

### FieldConfig
| 属性名    | 类型     | 说明                         |
|----------|---------|----------------------------|
| id       | string  | 字段 ID                     |
| code     | string  | 字段编号的唯一标识           |
| labelCode| string  | 字段名称（用于国际化等）     |
| name     | string  | 显示名称                    |
| editor   | object  | 编辑器配置，包含 `type: EditorType` |

### Condition
| 属性名    | 类型     | 说明         |
|----------|---------|-------------|
| id       | string  | 唯一性标识   |
| fieldCode| string  | 字段编号     |
| fieldName| string  | 字段名称     |
| valueType| number  | 值类型       |
| value    | string  | 当前筛选值   |

> ⚠️ 注意：`data`、`fields`、`mode`、`resetText`、`showReset` 等属性未包含在官方 JSON Schema 中，可能属于组件的运行时扩展属性或高层封装接口。在严格遵循 Schema 的场景下，这些属性不属于基础 filter-bar 组件定义。

## 使用场景

- **基本用法**：展示可交互的筛选条件输入区域。
- **是否允许重置**：通过 `showReset` 控制是否显示重置按钮。
- **修改重置文字**：通过 `resetText` 自定义重置按钮文案。
- **是否可选择**：通过 `mode` 切换为只读或可编辑模式。

## 示例与演示

- `{demos/filter-bar/basic.vue}`：基础筛选条
- `{demos/filter-bar/show_reset.vue}`：启用重置功能
- `{demos/filter-bar/reset_text.vue}`：自定义重置文本
- `{demos/filter-bar/mode.vue}`：切换编辑/只读模式

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/filter-bar.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `object`