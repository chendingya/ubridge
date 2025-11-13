# CheckBox 多选框 (check-box)

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"check-box"`  
- 必填  
- 说明：组件类型字符串，用于标识该组件为 CheckBox。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时决定）。

**disabled** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中类型为 `string`，但参考文档中为 `boolean`，以 Schema 为准，实际使用建议传入字符串形式的布尔值如 `"true"` 或 `"false"`。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位文本（对 CheckBox 组件通常无效，可能用于兼容其他输入组件接口）。

**text** (`string`)  
- 默认值：`""`  
- 说明：复选框旁显示的文本内容。

**value** (`string`)  
- 默认值：`""`  
- 说明：当前选中状态对应的值（单个复选框场景）。在多选组中，整体值由外部管理。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键导航顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

> **注意**：根据 Schema 定义，`id`、`appearance`、`binding`、`visible` 被标记为 `ignore`，可能在某些上下文中被忽略或由框架自动处理。

## 使用场景

- **基本用法**：创建标准复选框。
- **组件状态**：展示禁用、只读等状态。
- **数据值类型**：支持字符串或数组形式的值。
- **自定义字段**：通过 `textField` 和 `valueField` 自定义枚举项结构。
- **复选框模板**：使用插槽自定义选项渲染（尽管插槽部分标注“暂无内容”，但模板用法示例存在）。
- **按钮样式**：以按钮形式呈现复选框。
- **单个复选框**：独立使用的非分组复选框。

## 示例与演示

- `{demos/checkbox/basic.vue}`：基本用法
- `{demos/checkbox/status.vue}`：组件状态（禁用、只读等）
- `{demos/checkbox/valueType.vue}`：值类型处理
- `{demos/checkbox/field.vue}`：自定义字段映射
- `{demos/checkbox/checkbox_template.vue}`：模板用法
- `{demos/checkbox/checkbox_button.vue}`：按钮样式
- `{demos/checkbox/checkbox.vue}`：单个复选框

## 事件

- **changeValue**：当组件值发生变化时触发，回调参数为当前值（类型为 `any`）。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/check-box.schema.json`
- **必填字段**: `type`
- **组件类型**: `object`
- **忽略字段**: `id`, `appearance`, `binding`, `visible`

> 注：参考文档中提到的 `f-checkbox-group` 属性（如 `data`, `direction`, `isStringValue`, `modelValue`, `textField`, `valueField` 等）未出现在 JSON Schema 中，表明这些属性可能属于父级分组组件（如 `check-box-group`），而非单个 `check-box` 组件本身。单个 `check-box` 组件主要关注自身状态（`value`, `text`, `disabled` 等）。