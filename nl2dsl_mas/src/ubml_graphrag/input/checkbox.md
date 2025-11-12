# CheckBox 多选组（check-box）

CheckBox 组件用于实现多选功能，支持单个复选框或复选框组的使用场景。该组件基于 Farris 设计体系构建，可通过配置化方式灵活定义外观、数据源及交互行为。

---

## 属性说明

### 基础属性

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符  

**type** (`string`)  
- 默认值：`"check-box"`  
- 说明：组件类型字符串，必须为 `"check-box"`  
- 必填项：是  

**disabled** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中定义为 `string` 类型，但参考文档中为 `boolean`，实际使用建议传入布尔值或可被转换为布尔值的字符串（如 `'true'` / `'false'`）  

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑（Schema 中无描述，根据命名推断）  

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（Schema 中无描述）  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见（在 Schema 的 `ignore` 列表中，可能由框架控制渲染）  

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（Schema 中无描述）  

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，用于控制键盘焦点顺序  

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位文本（对复选框通常无效，可能用于兼容输入类组件结构）  

**text** (`string`)  
- 默认值：`""`  
- 说明：显示文本（可能用于单个复选框的标签文本）  

**value** (`string`)  
- 默认值：`""`  
- 说明：组件的值（注意：参考文档中 `modelValue` 支持 `string | Array<string>`，此处可能存在命名差异）  

---

### 外观与绑定

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置  
  - **class** (`string`)：自定义 CSS 类名  
  - **style** (`string`)：内联样式字符串  

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（Schema 中无详细描述，可能用于表单联动）  

---

### 复选框组特有属性（来自参考文档）

> ⚠️ 注意：以下属性未在 JSON Schema 中定义，但在参考文档中明确列出，适用于 `f-checkbox-group` 场景。

**data** (`Array<Checkbox>`)  
- 默认值：`[]`  
- 说明：枚举项数组，每项包含 `value` 和 `name` 字段  
  ```ts
  type Checkbox = {
    value: any;   // 枚举值
    name: string; // 显示文本
  };
  ```

**direction** (`string`)  
- 默认值：`'horizontal'`  
- 说明：枚举项排列方向，可选 `'horizontal'`（横向）或 `'vertical'`（纵向）  

**isStringValue** (`boolean`)  
- 默认值：`true`  
- 说明：值类型是否为字符串。若为 `false`，则值可能为数字、布尔值等原始类型  

**modelValue** (`string | Array<string>`)  
- 默认值：无  
- 说明：组件绑定的值。单选时为字符串，多选时为字符串数组  
- 📝 注：Schema 中使用 `value` 字段，而参考文档使用 `modelValue`，可能存在命名不一致，实际使用需根据框架约定  

**name** (`number` 或 `string`?)  
- 默认值：`''`  
- 说明：组件名称，用于区分多个同类型组件（参考文档中标注类型为 `number`，但默认值为字符串，可能存在笔误）  

**separator** (`string`)  
- 默认值：`','`  
- 说明：当值以字符串形式存储时使用的分隔符  

**textField** (`string`)  
- 默认值：`'name'`  
- 说明：`data` 数组中用于显示文本的字段名  

**valueField** (`string`)  
- 默认值：`'value'`  
- 说明：`data` 数组中用于取值的字段名  

> 🚫 **废弃属性**：`enumData` 已废弃，请使用 `data` 替代。

---

## 事件

**changeValue**  
- 触发时机：复选框值发生变化时  
- 参数类型：`EventEmitter<any>`  
- 说明：返回当前选中的值（可能是字符串或字符串数组，取决于 `isStringValue` 和选择数量）

---

## 使用场景

**基本用法**  
演示文件：`demos/checkbox/basic.vue`

**组件状态（禁用、只读等）**  
演示文件：`demos/checkbox/status.vue`

**数据值类型（字符串 vs 非字符串）**  
演示文件：`demos/checkbox/valueType.vue`

**自定义字段（textField / valueField）**  
演示文件：`demos/checkbox/field.vue`

**复选框模板（自定义渲染）**  
演示文件：`demos/checkbox/checkbox_template.vue`

**按钮样式复选框**  
演示文件：`demos/checkbox/checkbox_button.vue`

**单个复选框**  
演示文件：`demos/checkbox/checkbox.vue`

---

## 重要提示

- **类型不一致**：`disabled` 在 Schema 中为 `string`，但逻辑上应为布尔值；`name` 在参考文档中标注为 `number` 但默认值为字符串，使用时需注意。
- **命名差异**：Schema 使用 `value`，而参考文档使用 `modelValue` 作为值绑定字段，集成时需确认框架实际采用的属性名。
- **忽略字段**：`id`、`appearance`、`binding`、`visible` 被标记为 `ignore`，可能由上层框架自动处理，无需手动维护。
- **插槽支持**：当前版本暂不支持插槽自定义内容。

--- 

> ✅ 技术规范  
> - Schema ID: `https://farris-design.gitee.io/check-box.schema.json`  
> - 必填字段: `type`  
> - 组件类型: `check-box`