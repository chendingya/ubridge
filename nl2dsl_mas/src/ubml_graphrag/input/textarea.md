# Textarea 多行文本框 (textarea)

Textarea 组件用于输入多行文本。

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"textarea"`  
- 说明：组件类型字符串，必须为 `"textarea"`。  
- 必填字段。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时决定）。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框占位提示文字。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，控制焦点顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

**rows** (`number`)  
- 默认值：无  
- 说明：文本区域的可见行数。

**showCount** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示字数统计。

**maxLength** (`number`)  
- 默认值：`0`  
- 说明：最大允许输入字符数；设为 0 表示不限制。

**updateOn** (`string`)  
- 默认值：`"blur"`  
- 说明：值更新的触发时机，如 `"blur"`（失焦时）、`"input"`（输入时）等。

**allowUnlimtedWhenEmpty** (`boolean`)  
- 默认值：`true`  
- 说明：当 maxLength 设置为 0 时，若开启此选项，则允许无限制输入。

**autoHeight** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动撑开高度以适应内容。

> 注意：参考文档中提到的 `autofocus`、`autocomplete`、`enableClear`、`minLength`、`modelValue`、`resizable`、`focusOnCreated` 和 `selectOnCreated` 等属性未在 JSON Schema 中定义，因此不属于当前规范支持的属性。

## 使用场景

- **基础用法**：提供一个多行文本输入区域。
- **只读禁用**：通过设置 `readonly` 或 `disabled` 控制用户交互能力。

## 示例与演示

- 基础用法：`{demos/textarea/basic.vue}`
- 只读禁用：`{demos/textarea/disabled.vue}`

## 技术规范

- Schema ID: `https://farris-design.gitee.io/switch.schema.json`
- 必填字段: `type`
- 组件类型: `object`
- 忽略字段（非核心配置）: `id`, `appearance`, `binding`, `visible`