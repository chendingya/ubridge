# Switch 开关 (`switch`)

Switch 组件用于在两种状态之间进行切换，常用于启用/禁用某项功能或设置。

## 属性说明

**`type`** (`string`)  
- 默认值：`"switch"`  
- 说明：组件类型标识符，必须为 `"switch"`。  
- 必填字段。

**`disabled`** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用开关。设为 `true` 时用户无法操作。

**`readonly`** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。与 `disabled` 不同，只读状态下仍可聚焦但不可更改值（若框架支持）。

**`required`** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项，通常用于表单验证场景。

**`size`** (`enum`)  
- 默认值：`"medium"`  
- 说明：开关尺寸。  
- 可选值：`"small"` | `"medium"` | `"large"`

**`onBackground`** (`string`)  
- 默认值：`""`（空字符串）  
- 说明：开启状态下的背景颜色（CSS 颜色值，如 `#409EFF` 或 `red`）。

**`offBackground`** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下的背景颜色。

**`onColor`** (`string`)  
- 默认值：`""`  
- 说明：开启状态下的文本/图标颜色。

**`offColor`** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下的文本/图标颜色。

**`onLabel`** (`string`)  
- 默认值：`""`  
- 说明：开启状态下显示的文字标签（如 `"开"`）。

**`offLabel`** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下显示的文字标签（如 `"关"`）。

> **注意**：参考文档中提到的 `modelValue`（类型 `boolean`）未出现在 JSON Schema 中，但在实际使用中作为核心绑定值存在，用于控制开关状态。该属性由框架自动处理，不属于组件配置属性的一部分。

以下属性存在于 Schema 中但通常由系统自动管理，开发者一般无需手动设置：

- **`id`** (`string`)：组件唯一标识。
- **`appearance`** (`object`)：包含 `class` 和 `style`，用于自定义样式。
- **`binding`** (`object`)：数据绑定配置对象。

## 使用场景

- **基本用法**：实现简单的布尔状态切换。
- **禁用状态**：在特定条件下禁止用户操作。
- **尺寸调整**：适配不同布局需求（小、中、大）。
- **自定义颜色**：匹配品牌色或主题风格。
- **文字标签**：增强语义表达（如“开启/关闭”、“是/否”）。

## 示例与演示

- 基本用法：`{demos/switch/basic.vue}`
- 禁用状态：`{demos/switch/disable.vue}`
- 尺寸控制：`{demos/switch/size.vue}`
- 自定义颜色：`{demos/switch/color.vue}`
- 文字标签：`{demos/switch/text.vue}`
- 事件监听：`{demos/switch/events.vue}`

## 事件

- **`update:modelValue`**：当开关状态改变时触发，参数为当前布尔值。用于双向绑定（如 Vue 的 `v-model`）。
- **`onModelValueChanged`**：开关值发生变化时触发，无参数（具体行为依实现而定）。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/switch.schema.json`
- **必填字段**: `type`
- **组件类型**: `object`
- **忽略字段（非用户配置重点）**: `id`, `appearance`, `binding`