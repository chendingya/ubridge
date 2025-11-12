# Time Picker（时间选择器）组件

Time Picker 组件用于让用户从下拉面板中选择一个具体的时间值。

---

## 属性说明

**id** (`string`)  
- 说明：组件的唯一标识符  
- 默认值：无  

**type** (`string`)  
- 说明：组件类型标识  
- 默认值：`"time-picker"`  
- 必填  

**disabled** (`string`)  
- ⚠️ **注意**：Schema 中定义为 `string` 类型，但参考文档中为 `boolean`。实际使用应以 `boolean` 为准。  
- 默认值：`false`  
- 说明：是否禁用组件  

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许用户手动输入时间  

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框的占位提示文字  

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可编辑，但可展开选择）  

**require** (`boolean`)  
- 默认值：`false`  
- 说明：（Schema 中无描述）通常表示该字段是否为必填项  

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：（Schema 中无描述）控制组件在 Tab 键导航中的顺序  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：（Schema 中无描述）控制组件是否显示（常用于动态显隐）  

**format** (`enum`)  
- 默认值：`"HH:mm:ss"`  
- 说明：时间显示格式，支持如 `"HH:mm"`、`"h:mm a"` 等格式（需与 use12Hours 配合）  

**showHeader** (`boolean`)  
- 默认值：`false`  
- 说明：时间下拉面板是否显示顶部标题栏（通常包含“现在”按钮等）  

**use12Hours** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用 12 小时制（AM/PM）  

**hourStep** (`number`)  
- 默认值：`1`  
- 说明：小时选择器的步长（例如设为 2，则显示 0, 2, 4, ..., 22）  

**minuteStep** (`number`)  
- 默认值：`1`  
- 说明：分钟选择器的步长  

**secondStep** (`number`)  
- 默认值：`1`  
- 说明：秒选择器的步长  

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名  

**style** (`string`)  
- 说明：内联样式字符串  

### 数据绑定 (binding)

**binding** (`object`)  
- 默认值：`{}`  
- 说明：（Schema 中无描述）通常用于数据模型绑定配置  

---

## 扩展属性（仅在参考文档中定义）

以下属性在 JSON Schema 中未定义，但在实际组件中支持：

**modelValue** (`string`)  
- 默认值：空字符串  
- 说明：绑定的时间值，格式必须与 `format` 属性一致  

**defaultOpenValue** (`Date`)  
- 默认值：`new Date()`  
- 说明：时间面板展开时默认高亮显示的时间  

**disabledHours** (`() => number[]`)  
- 说明：返回禁止选择的小时数组（如 `[0, 1, 2]`）  

**disabledMinutes** (`(hour: number) => number[]`)  
- 说明：根据当前选中的小时，返回禁止选择的分钟数组  

**disabledSeconds** (`(hour: number, minute: number) => number[]`)  
- 说明：根据当前选中的小时和分钟，返回禁止选择的秒数组  

**hideDisabledElements** (`boolean`)  
- 默认值：`false`  
- 说明：是否在面板中隐藏被禁用的时间选项（而非仅置灰）  

---

## 事件

**valueChange**  
- 触发时机：用户选择时间或输入有效时间后  
- 参数：当前显示的时间字符串（格式与 `format` 一致）  

**clear**  
- 触发时机：用户点击清除按钮（如有）  
- 参数：无  

> 💡 注意：事件机制在 Schema 中未体现，需依赖参考文档。

---

## 使用场景

**基本用法**  
演示文件：`demos/time-picker/basic.vue`

**禁用状态**  
演示文件：`demos/time-picker/disable.vue`

**只读模式**  
演示文件：`demos/time-picker/readonly.vue`

**可编辑模式**  
演示文件：`demos/time-picker/editable.vue`

**默认展开显示值**  
演示文件：`demos/time-picker/default-open-value.vue`

**启用十二小时制**  
演示文件：`demos/time-picker/use-hours.vue`

**自定义格式化**  
演示文件：`demos/time-picker/format.vue`

**显示面板标题**  
演示文件：`demos/time-picker/show-header.vue`

**指定时间步长**  
演示文件：`demos/time-picker/step.vue`

**禁止选择特定小时**  
演示文件：`demos/time-picker/disabled-hours.vue`

**禁止选择特定分钟**  
演示文件：`demos/time-picker/disabled-minutes.vue`

**禁止选择特定秒**  
演示文件：`demos/time-picker/disabled-seconds.vue`

**事件监听**  
演示文件：`demos/time-picker/events.vue`

---

## 插槽

暂不支持插槽。

---

## 重要提示

- ⚠️ **类型不一致**：`disabled` 在 Schema 中定义为 `string`，但实际应为 `boolean`，使用时请传入布尔值。
- 📝 **命名差异**：Schema 使用 `require`，常见语义应为 `required`，但此处按原字段名保留。
- 🔒 **使用限制**：`modelValue`、`disabledHours` 等关键属性未在 Schema 中声明，但在运行时组件中有效，建议在 UBML 配置中仍可使用（需确保运行时支持）。
- 🗑️ **忽略字段**：`id`、`appearance`、`binding`、`visible` 被标记为 `ignore`，可能由框架自动处理，无需手动配置。

---

**技术规范**  
- Schema ID: `https://farris-design.gitee.io/time-picker.schema.json`  
- 必填字段: `["type"]`  
- 组件类型: `"time-picker"`