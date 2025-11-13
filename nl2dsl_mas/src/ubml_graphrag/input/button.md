# 按钮 (button)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：按钮组件的唯一标识。

**type** (`string`)  
- 默认值：`"button"`  
- 说明：按钮组件的类型标识。参考文档中建议使用以下预设值以匹配 UI 样式：  
  - 可选值：`primary` | `warning` | `danger` | `success` | `link` | `secondary`

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：按钮组件的外观样式配置。
  - **class** (`string`)：按钮组件的类名。
  - **style** (`string`)：按钮组件的内联样式。

**disable** (`boolean`)  
- 默认值：`false`  
- 说明：按钮组件的禁用状态。

**text** (`string`)  
- 默认值：`""`  
- 说明：按钮组件显示的文本内容。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 说明：按钮中文本的对齐方式。  
  - 可选值：`left` | `middle` | `right`

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制按钮是否可见。

**onClick** (`string`)  
- 默认值：`""`  
- 说明：按钮点击时触发的事件处理逻辑（通常为函数名或表达式字符串）。

## 使用场景

- **基本用法**：用于通用操作入口，如提交、取消等。
- **状态控制**：支持禁用（`disable`）与显隐（`visible`）控制。
- **尺寸调整**：通过自定义 `class` 或 `style` 实现不同尺寸（参考文档提及 `size` 属性，但 Schema 中未定义；实际应通过 `appearance.class` 或 `appearance.style` 控制）。
- **类型区分**：通过 `type` 字段指定按钮语义类型，影响视觉样式。

> ⚠️ 注意：参考文档中提到的 `size` 属性在当前 JSON Schema 中未定义，应通过 `appearance.class` 或 `appearance.style` 实现尺寸控制。

## 示例与演示

- **基本用法**：`{demos/button/basic.vue}`
- **状态示例**：`{demos/button/status.vue}`
- **尺寸示例**：`{demos/button/size.vue}`

## 事件

- **onClick**：当用户点击按钮时触发。对应参考文档中的 `click` 事件。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/button.schema.json`
- 必填字段: `id`, `type`
- 组件类型: `object`