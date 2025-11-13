# Combo Tree 下拉树输入框 (combo-tree)

Combo Tree 组件提供下拉框形式选择树形数据。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件唯一标识符。

**type** (`string`)  
- 默认值：`"combo-tree"`  
- 说明：组件类型字符串，固定为 `"combo-tree"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含 class 和 style。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：绑定配置（具体用途需结合框架上下文）。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。参考文档中默认值为 `false`，以 Schema 为准。

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接标签功能。

**label** (`string`)  
- 默认值：`""`  
- 说明：标签文本。

**lableWidth** (`number`)  
- 无默认值  
- 说明：标签宽度（注意拼写为 `lableWidth` 而非 `labelWidth`）。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位符文本。

**valueField** (`string`)  
- 默认值：`"id"`  
- 说明：数据源中用作值的字段名。

**titleField** (`string`)  
- 默认值：`"name"`  
- 说明：数据源中用作 title 的字段名。

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：数据源中用于显示的字段名。

**data** (`array`)  
- 无默认值  
- 说明：树形数据源，结构同 tree grid 组件的 data 属性。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否必填。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：文本对齐方式。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失焦事件回调函数名（字符串形式）。

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时的回调函数名（字符串形式）。

**formatter** (`object`)  
- 默认值：`null`  
- 说明：格式化器配置。

**customRowStatus** (`object`)  
- 默认值：`null`  
- 说明：自定义行状态配置。

**minPanelWidth** (`number`)  
- 默认值：`160`  
- 说明：下拉面板最小宽度（像素）。

> ⚠️ 注意：参考文档中提及的以下属性在 Schema 中未定义，可能不适用于当前版本或需通过其他方式配置：
> - `disabled`
> - `dropDownIcon`
> - `enableClear`
> - `enableSearch`
> - `enableTitle`
> - `fitEditor`
> - `forcePlaceholder`
> - `hidePanelOnClear`
> - `idField`
> - `mapFields`
> - `maxHeight`
> - `maxLength`
> - `multiSelect`
> - `placement`
> - `remote`
> - `remoteSearch`
> - `separator`
> - `viewType`
> - `displayText`

## 使用场景

- **基本用法**：用于从树形结构数据中选择一项或多项。

## 示例与演示

- [基本用法示例](demos/combo-tree/basic.vue)

## 事件

- **clear**：触发清空操作。
- **change**：值变化时触发，回调参数为 `Array<ChangeItemObject>`，其中每个对象包含：
  - `checked` (`boolean`)：是否选中
  - `disabled` (`boolean`)：是否禁用
  - `textField` (`string`)：显示字段值
  - `valueField` (`string`)：值字段值

## 技术规范

- Schema ID: `https://farris-design.gitee.io/combo-list.schema.json`
- 必填字段: `id`, `type`
- 组件类型: `object`