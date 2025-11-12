# Combo Tree 下拉树输入框（combo-tree）

Combo Tree 组件提供下拉框形式选择树形数据，适用于需要从层级结构中进行单选或多选的场景。

---

## Schema 概览

- **组件类型**：`combo-tree`
- **必填字段**：`id`, `type`
- **默认值说明**：未显式设置时，属性将使用其默认值（如存在）

---

## 属性说明

### 基础配置

**id** (`string`)  
- 必填  
- 说明：组件唯一标识符

**type** (`string`)  
- 默认值：`"combo-tree"`  
- 说明：组件类型字符串，固定为 `"combo-tree"`

**data** (`array`)  
- 默认值：无（Schema 中未设默认值）  
- 说明：数据源，格式同 Tree Grid 组件的 `data` 属性，用于构建下拉树结构

**valueField** (`string`)  
- 默认值：`"id"`  
- 说明：指定数据项中作为值的字段名

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：指定数据项中用于显示文本的字段名

**titleField** (`string`)  
- 默认值：`"name"`  
- 说明：指定数据项中用于 tooltip 提示（title）的字段名

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框占位提示文本

**label** (`string`)  
- 默认值：`""`  
- 说明：（Schema 描述为空）结合上下文推测为表单项标签文本

**lableWidth** (`number`)  
- 说明：（Schema 描述为空）推测为标签宽度（注意拼写应为 `labelWidth`）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：HTML `tabindex` 属性，控制焦点顺序

**minPanelWidth** (`number`)  
- 默认值：`160`  
- 说明：下拉面板的最小宽度（单位：px）

---

### 状态与交互

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许用户编辑输入内容（参考文档中默认为 `false`，存在差异）

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可编辑、不可选择）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（影响表单验证）

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接样式的标签（点击可触发事件）

---

### 外观与样式

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：自定义外观配置  
  - **class** (`string`)：附加的 CSS 类名  
  - **style** (`string`)：内联样式字符串

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：文本对齐方式

---

### 数据绑定与行为

**binding** (`object`)  
- 默认值：`{}`  
- 说明：（Schema 描述为空）用于数据绑定上下文，通常由框架自动注入

**formatter** (`object`)  
- 默认值：`null`  
- 说明：值格式化器配置（具体结构依实现而定）

**customRowStatus** (`object`)  
- 默认值：`null`  
- 说明：自定义行状态（如禁用、高亮等）

---

### 事件回调

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的回调函数名（字符串形式，供模板调用）

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名

> ⚠️ 注意：Schema 中以字符串形式定义事件处理函数名，实际使用需在上下文中提供对应方法。

---

## 扩展属性（来自参考文档）

以下属性在 JSON Schema 中未定义，但参考文档提及，可能为运行时支持或历史遗留属性：

| 属性名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `disabled` | `boolean` | `false` | 是否禁用（功能上与 `readonly` 类似，但语义不同） |
| `enableClear` | `boolean` | `true` | 是否显示清空按钮（单选且可编辑时生效） |
| `enableSearch` | `boolean` | `false` | 是否启用下拉面板内的搜索功能 |
| `multiSelect` | `boolean` | `false` | 是否支持多选 |
| `placement` | `'top' \| 'bottom' \| 'auto'` | — | 下拉面板弹出位置 |
| `viewType` | `'text' \| 'tag'` | `'text'` | 多选时的展示模式（标签 or 文本） |
| `separator` | `string` | `","` | 多选值之间的分隔符 |
| `maxHeight` | `number` | `350` | 下拉面板最大高度 |
| `remote` | `object` | `null` | 远程数据源配置 |
| `remoteSearch` | `boolean` | `false` | 是否启用远程搜索 |

> 📝 **提示**：若需使用上述扩展属性，请确认当前 UBML 或运行时环境是否支持。

---

## 事件（来自参考文档）

| 事件名 | 参数类型 | 说明 |
|--------|--------|------|
| `change` | `Array<ChangeItemObject>` | 值变更时触发<br>每个 `ChangeItemObject` 包含：<br>- `checked: boolean`<br>- `disabled: boolean`<br>- `textField: string`<br>- `valueField: string` |
| `clear` | `null` | 用户点击清空按钮时触发 |

---

## 使用示例

基本用法演示文件：  
`demos/combo-tree/basic.vue`

---

## 注意事项

- **命名差异**：Schema 中使用 `lableWidth`（拼写错误），常规应为 `labelWidth`。
- **默认值冲突**：`editable` 在 Schema 中默认为 `true`，参考文档中为 `false`，请以实际运行表现为准。
- **事件定义方式**：Schema 使用字符串表示事件处理器（如 `"onBlur": "handleBlur"`），需确保方法在作用域内可用。
- **多选支持**：若需多选，请设置 `multiSelect: true` 并注意 `value` 将为数组形式。

--- 

> ✅ 建议：在 UBML 配置中优先使用 Schema 定义的属性，扩展属性需验证兼容性。