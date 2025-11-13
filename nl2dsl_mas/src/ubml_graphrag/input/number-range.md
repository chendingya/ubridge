# 数字区间输入框 (number-range)

`number-range` 是 Farris Design 提供的用于录入和展示数字区间的组件，支持上下限值分别设置、格式化显示、精度控制等功能。

---

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"number-range"`  
- 说明：组件类型字符串，必须为 `"number-range"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置。
  - **class** (`string`)：附加 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时框架决定）。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个组件。禁用状态下用户无法交互。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。若为 `false`，则输入框不可修改内容。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：整体占位提示文本（注意：参考文档中使用了 `beginPlaceholder` 和 `endPlaceholder`，但 Schema 中未定义这两个字段，仅保留通用 `placeholder`）。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。只读状态下仍可聚焦但不能修改值。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否必填。

**precision** (`number`)  
- 默认值：`0`  
- 说明：数值精度（小数点后保留位数）。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

**beginValue** (`number`)  
- 默认值：无  
- 说明：区间的下限值。

**endValue** (`number`)  
- 默认值：无  
- 说明：区间的上限值。

**nullable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许值为空（即清空输入）。

**min** (`string`)  
- 默认值：无  
- 说明：允许的最小值（以字符串形式表示，可能包含格式化符号）。

**max** (`string`)  
- 默认值：无  
- 说明：允许的最大值（以字符串形式表示，可能包含格式化符号）。

> ⚠️ 注意：参考文档中列出的部分属性（如 `showButton`, `textAlign`, `useThousands`, `groupSeparator`, `groupSize`, `prefix`, `suffix`, `decimalSeparator`, `showZero`, `formatter`, `parser`, `beginPlaceholder`, `endPlaceholder`）在当前 JSON Schema 中 **未定义**，因此不纳入本技术规范。实际实现应以 Schema 为准。

---

## 使用场景

- **基本用法**：用于需要同时输入一个范围（如价格区间、年龄范围等）的场景。
- **禁用状态**：适用于表单预览或条件限制下的不可操作状态。
- **只读模式**：用于展示已提交的数据，不允许用户更改。
- **可编辑控制**：动态控制是否允许用户编辑区间值。
- **最大/最小值约束**：对输入范围进行边界限制。
- **格式化与精度**：支持自定义数字显示格式及精度要求。
- **空值处理**：通过 `nullable` 控制是否允许清空输入。

---

## 示例与演示

以下为常见使用方式对应的示例文件（来自参考文档）：

- 基本样式：`{demos/number-range/appearance.vue}`
- 禁用状态：`{demos/number-range/disabled.vue}`
- 只读模式：`{demos/number-range/readonly.vue}`
- 可编辑控制：`{demos/number-range/editable.vue}`
- 最大最小值限制：`{demos/number-range/max-min-value.vue}`
- 格式化显示：`{demos/number-range/format.vue}`
- 空值与零值处理：`{demos/number-range/zero-null.vue}`

---

## 事件

- **beginValueChange**：当下限值发生变化时触发，参数为新的 `beginValue`（类型为 `number` 或 `string`）。
- **endValueChange**：当上限值发生变化时触发，参数为新的 `endValue`（类型为 `number` 或 `string`）。

> 注：事件名称和行为依据参考文档描述；Schema 本身不包含事件定义。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/number-range.schema.json`
- **必填字段**: `type`
- **组件类型**: `object`
- **默认 type 值**: `"number-range"`