# InputGroup 智能输入框（`input-group`）

增强型文本输入框组件，支持自定义右侧按钮、文本对齐方式、清空功能、密码查看等功能，并可配置扩展区域与交互行为。

---

## 属性说明

**id** (`string`)  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"input-group"`  
- 必填  
- 说明：组件类型字符串，用于标识为 InputGroup 组件

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名（对应参考文档中的 `customClass`）

**style** (`string`)  
- 说明：内联样式字符串

### 绑定与验证

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（Schema 中无详细描述）

**formatValidation** (`object`)  
- 默认值：`{}`  
- 说明：格式校验规则（Schema 中无详细描述）

### 基础状态控制

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许编辑内容。设为 `false` 时禁止用户修改输入值

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：设置为只读状态，用户无法修改内容但可聚焦和复制

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：禁用整个输入框，包括交互和焦点获取（对应参考文档中的 `disable`）

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否可见（在 Schema 的 `ignore` 列表中，通常由框架自动处理）

### 标签与布局

**label** (`string`)  
- 默认值：`""`  
- 说明：关联的标签文本（常用于表单场景）

**labelWidth** (`number`)  
- 说明：标签宽度（单位：px 或其他 CSS 单位，具体取决于实现）

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位提示文本

**maxLength** (`number`)  
- 默认值：`""`（注意：Schema 默认值为空字符串，实际应为数字）  
- 说明：限制输入的最大字符长度

**tabIndex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键导航顺序索引。`-1` 表示不可通过 Tab 聚焦（参考文档默认为 `0`，存在差异）

### 文本与显示

**textAlign** (`enum: "left" | "middle" | "right"`)  
- 默认值：`"left"`  
- 说明：输入框内文本的对齐方式  
  - 注意：参考文档使用 `"center"`，而 Schema 使用 `"middle"`，可能存在命名不一致

**autoHeight** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用自动高度调整（适用于多行输入场景）

**maxHeight** (`number`)  
- 默认值：`500`  
- 说明：当启用 `autoHeight` 时，内容区域的最大高度（单位：px）

### 功能开关

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否在有输入内容时显示“清空”按钮

**enableViewPassword** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用“查看密码明文”功能（仅当 `inputType` 为 `password` 时有效）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（影响表单验证）

**showButtonWhenDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：当组件处于 `disabled` 或 `readonly` 状态时，是否仍显示右侧操作按钮

### 扩展区域（Addon）

**enableAddon** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用右侧扩展区域（按钮或静态文本）

**addonType** (`enum: "button" | "static"`)  
- 默认值：`"button"`  
- 说明：扩展区域的类型  
  - `"button"`：可点击的按钮  
  - `"static"`：不可交互的静态文本

**addonContent** (`string`)  
- 默认值：`""`  
- 说明：扩展区域显示的文本内容（对应参考文档中的 `groupText`）

**addonDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用扩展按钮（仅当 `addonType="button"` 时有效）

**onClickHandle** (`string`)  
- 默认值：`""`  
- 说明：点击扩展区域（图标/按钮）时触发的事件处理器名称（对应参考文档中的 `clickHandle` 事件）

### 链接标签（Link Label）

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接样式的标签（如“忘记密码？”）

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的事件处理器名称

### 输入类型

**inputType** (`enum: "input" | "password" | "text"`)  
- 默认值：`"input"`  
- 说明：输入框的类型  
  - `"input"`：普通输入框（可能映射为 `text`）  
  - `"password"`：密码输入框  
  - `"text"`：文本输入框  
  - ⚠️ 注意：参考文档中 `type` 支持 `text`、`number`、`password`、`textarea`，而 Schema 使用 `inputType` 且枚举不同，存在设计差异

### 弹窗配置（PopUp）

**popUp** (`object`)  
- 说明：配置点击扩展区域时弹出的对话框（如选择器弹窗）
  - **title** (`string`, 默认 `""`)：弹窗标题
  - **width** (`number`, 默认 `800`)：宽度（px）
  - **height** (`number`, 默认 `600`)：高度（px）
  - **maxHeight** (`number`, 默认 `500`)：内容区最大高度
  - **showMaxButton** (`boolean`, 默认 `true`)：是否显示最大化按钮
  - **showCloseButton** (`boolean`, 默认 `true`)：是否显示关闭按钮
  - **showFooter** (`boolean`, 默认 `true`)：是否显示底部区域
  - **footerButtons** (`array`, 默认 `[]`)：底部按钮配置
  - **contents** (`array`, 默认 `[]`)：弹窗内容组件列表
  - **dataMapping** (`object`)：数据映射规则

### 其他

**groupText** (`string`)  
- 默认值：`""`  
- 说明：扩展按钮的文本（与 `addonContent` 功能重复？需确认是否为同一字段的不同命名）

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的事件处理器名称

**onClear** (`string`)  
- 默认值：`""`  
- 说明：点击清空按钮时触发的事件处理器名称

**updateOn** (`string`)  
- 默认值：`"blur"`  
- 说明：值更新的触发时机，如 `"blur"`（失焦时）、`"input"`（输入时）等

---

## 事件

> 注：Schema 中以 `onXxx` 字符串形式定义事件处理器名称，实际运行时绑定对应方法。

| 事件名（Schema 字段）     | 对应参考文档事件      | 触发时机说明 |
|--------------------------|----------------------|-------------|
| `onBlur`                 | `blur`               | 输入框失去焦点时触发 |
| `onClickHandle`          | `clickHandle`        | 点击右侧扩展区域（图标/按钮）时触发 |
| `onClickLinkLabel`       | —                    | 点击链接标签时触发（参考文档未明确列出） |
| `onClear`                | `clear`              | 点击清空按钮时触发 |

> ⚠️ 注意：参考文档列出了更多原生事件（如 `focus`, `input`, `change`, `keydown` 等），但 Schema 未显式定义这些事件字段，可能通过通用事件机制处理。

---

## 插槽

**groupTextTemplate**  
- 说明：用于自定义扩展区域的内容模板（参考文档提及，Schema 未体现，需通过框架插槽机制实现）

---

## 使用场景

### 基本用法  
演示文件：`demos/input-group/basic.vue`

### 占位符  
演示文件：`demos/input-group/placeholder.vue`

### 状态（禁用、只读等）  
演示文件：`demos/input-group/state.vue`

### 扩展区域（Addon）  
演示文件：`demos/input-group/extend.vue`

### 样式定制  
演示文件：`demos/input-group/style.vue`

### 事件监听  
演示文件：`demos/input-group/events.vue`

---

## 重要提示

- **命名差异**：  
  - Schema 使用 `inputType`，参考文档使用 `type` 描述输入框类型  
  - Schema 使用 `addonContent` / `groupText`，参考文档使用 `groupText`  
  - Schema 的 `textAlign` 枚举含 `"middle"`，而常规应为 `"center"`

- **默认值冲突**：  
  - `tabIndex`：Schema 默认 `-1`（不可聚焦），参考文档默认 `0`（可聚焦）

- **功能覆盖**：  
  - 参考文档提到的 `autocomplete`、`modelValue`、`value`、`showBorder`、`useExtendInfo` 等属性在 Schema 中未定义，可能由底层 Input 组件继承或通过 `binding`/`appearance` 间接支持

- **事件模型**：  
  Schema 采用字符串引用事件处理器（如 `"handleBlur"`），而非直接传递函数，符合声明式 UI 框架的设计范式

---

> 💡 建议：在实际使用中，优先遵循 Schema 定义的属性结构，同时结合参考文档的语义理解各字段用途。对于不一致处，以运行时表现和官方 Demo 为准。