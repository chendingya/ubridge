# 时间选择器 (time-picker)

时间选择器（`time-picker`）组件用于让用户从下拉面板中选择时间，支持多种格式、12/24 小时制切换、步长设置及禁用特定时间项等功能。

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：时间选择器的唯一标识符。

**type** (`string`)  
- 默认值：`"time-picker"`  
- 必填  
- 说明：组件类型字符串，固定为 `"time-picker"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由框架决定）。

**disabled** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中类型为 `string`，但参考文档中为 `boolean`，实际使用应以布尔值为准。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许用户手动输入时间。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框占位提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可编辑也不可从面板选择）。

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填字段（可能影响表单验证）。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，控制键盘焦点顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。

**format** (`enum`)  
- 默认值：`"HH:mm:ss"`  
- 说明：时间显示和解析的格式。常见格式如 `"HH:mm"`、`"hh:mm A"` 等。

**showHeader** (`boolean`)  
- 默认值：`false`  
- 说明：时间下拉面板是否显示标题栏（通常包含“现在”、“确定”等按钮）。

**use12Hours** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用 12 小时制（AM/PM）。

**hourStep** (`number`)  
- 默认值：`1`  
- 说明：小时选择器的步长（例如设为 2，则显示 0, 2, 4, ..., 22）。

**minuteStep** (`number`)  
- 默认值：`1`  
- 说明：分钟选择器的步长。

**secondStep** (`number`)  
- 默认值：`1`  
- 说明：秒选择器的步长。

> **注意**：以下属性在 JSON Schema 中未定义，但参考文档提及，可能通过其他机制（如事件或函数属性）实现：
> - `modelValue`：绑定的时间值（字符串，需与 `format` 一致）
> - `defaultOpenValue`：下拉面板默认显示的时间
> - `disabledHours` / `disabledMinutes` / `disabledSeconds`：用于动态禁用特定时间项的函数
> - `hideDisabledElements`：是否隐藏被禁用的时间选项

## 使用场景

- **基本用法**：提供标准时间选择功能。
- **禁用状态**：通过 `disabled` 属性使组件不可交互。
- **只读模式**：通过 `readonly` 属性禁止用户修改。
- **可编辑控制**：通过 `editable` 控制是否允许手动输入。
- **十二小时制**：设置 `use12Hours: true` 启用 AM/PM 显示。
- **自定义格式**：通过 `format` 指定显示格式（如 `"HH:mm"`）。
- **显示标题**：设置 `showHeader: true` 在下拉面板顶部显示操作区。
- **步长调整**：通过 `hourStep`、`minuteStep`、`secondStep` 控制时间粒度。
- **禁用特定时间**：通过函数属性动态禁用某些小时、分钟或秒（需结合运行时逻辑）。

## 示例与演示

- 基本用法：`demos/time-picker/basic.vue`
- 禁用：`demos/time-picker/disable.vue`
- 只读：`demos/time-picker/readonly.vue`
- 可编辑：`demos/time-picker/editable.vue`
- 默认展开值：`demos/time-picker/default-open-value.vue`
- 十二小时制：`demos/time-picker/use-hours.vue`
- 格式化：`demos/time-picker/format.vue`
- 显示标题：`demos/time-picker/show-header.vue`
- 指定步长：`demos/time-picker/step.vue`
- 禁用小时：`demos/time-picker/disabled-hours.vue`
- 禁用分钟：`demos/time-picker/disabled-minutes.vue`
- 禁用秒：`demos/time-picker/disabled-seconds.vue`
- 事件监听：`demos/time-picker/events.vue`

## 事件

- **valueChange**：当用户选择或输入新时间时触发，回调参数为当前显示的时间值（字符串）。
- **clear**：当用户点击清除按钮时触发（若组件支持清除操作）。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/time-picker.schema.json`
- 必填字段: `type`
- 组件类型: `object`
- 忽略字段（可能不参与校验或渲染）: `id`, `appearance`, `binding`, `visible`