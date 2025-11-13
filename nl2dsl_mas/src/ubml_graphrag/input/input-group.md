# InputGroup 智能输入框 (input-group)

增强型文本输入框，支持自定义右侧按钮、文本对齐方式、扩展区域及多种交互状态。

## 属性说明

**id** (`string`)  
- 无默认值 / 非必填  
- 说明：InputGroup 的唯一标识符。

**type** (`string`)  
- 默认值：`"input-group"`  
- 必填  
- 说明：组件类型字符串，固定为 `"input-group"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含 `class` 和 `style` 字段。  
  - **class** (`string`)：自定义 CSS 类名。  
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（具体结构由运行时决定）。

**formatValidation** (`object`)  
- 默认值：`{}`  
- 说明：格式校验规则（具体结构由运行时决定）。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许编辑内容。设为 `false` 时禁止用户修改输入值。

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接标签功能（点击标签触发事件）。

**label** (`string`)  
- 默认值：`""`  
- 说明：输入框关联的标签文本。

**labelWidth** (`number`)  
- 无默认值 / 非必填  
- 说明：标签区域宽度（单位：px）。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否设为只读状态。只读状态下用户无法修改内容，但可聚焦和复制。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用输入功能。禁用状态下组件不可交互且通常显示为灰色。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。影响表单验证逻辑。

**tabIndex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引。`-1` 表示不可通过 Tab 聚焦；`0` 或正整数表示可聚焦顺序。

**maxLength** (`number`)  
- 默认值：`""`（实际应为数字，Schema 中默认值类型有误）  
- 说明：输入内容的最大字符长度限制。

**textAlign** (`enum`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：输入框内文本的水平对齐方式。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该组件。设为 `false` 时组件不渲染或隐藏。

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的回调函数名称（字符串形式，用于事件绑定）。

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名称。

**addonDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：扩展区域（addon）是否禁用。

**addonContent** (`string`)  
- 默认值：`""`  
- 说明：扩展区域显示的静态文本内容。

**autoHeight** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用自动高度调整（适用于多行输入场景）。

**enableAddon** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用扩展区域（右侧按钮或静态文本）。

**addonType** (`enum`)  
- 默认值：`"button"`  
- 可选值：`"button"` | `"static"`  
- 说明：扩展区域类型。`"button"` 表示可点击按钮，`"static"` 表示静态文本。

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否在有输入内容时显示清空按钮。

**enableViewPassword** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用“查看密码明文”功能（仅当 `inputType` 为 `"password"` 时有效）。

**inputType** (`enum`)  
- 默认值：`"input"`  
- 可选值：`"input"` | `"password"` | `"text"`  
- 说明：输入框类型。注意：与参考文档中的 `type`（含 number/textarea）存在差异，此处以 Schema 为准。

**maxHeight** (`number`)  
- 默认值：`500`  
- 说明：输入框最大高度（单位：px），常用于多行输入场景。

**popUp** (`object`)  
- 默认值：见子属性  
- 说明：弹窗配置对象，用于关联弹出内容（如选择器）。  
  - **footerButtons** (`array`)：底部按钮配置，默认 `[]`。  
  - **height** (`number`)：弹窗高度，默认 `600`。  
  - **dataMapping** (`object`)：数据映射规则。  
  - **contents** (`array`)：弹窗内容组件列表，默认 `[]`。  
  - **showMaxButton** (`boolean`)：是否显示最大化按钮，默认 `true`。  
  - **showCloseButton** (`boolean`)：是否显示关闭按钮，默认 `true`。  
  - **showFooter** (`boolean`)：是否显示底部区域，默认 `true`。  
  - **title** (`string`)：弹窗标题，默认 `""`。  
  - **width** (`number`)：弹窗宽度，默认 `800`。

**groupText** (`string`)  
- 默认值：`""`  
- 说明：扩展按钮上显示的文本（当 `enableAddon` 为 `true` 且 `addonType` 为 `"button"` 时生效）。

**onClickHandle** (`string`)  
- 默认值：`""`  
- 说明：点击扩展区域（按钮）时触发的回调函数名称。

**showButtonWhenDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：当组件处于禁用或只读状态时，是否仍显示扩展按钮。

**onClear** (`string`)  
- 默认值：`""`  
- 说明：点击清空按钮时触发的回调函数名称。

**updateOn** (`string`)  
- 默认值：`"blur"`  
- 说明：值更新的触发时机。`"blur"` 表示失焦时更新，其他可能值（如 `"input"`）未在 Schema 中枚举。

> ⚠️ 注意：Schema 中未包含参考文档提到的部分属性（如 `autocomplete`, `customClass`, `modelValue`, `value`, `showBorder`, `useExtendInfo`, `extendInfo` 等），这些属性可能属于底层 Input 组件或已废弃。本文档以 JSON Schema 为准。

## 使用场景

- 基本用法
- 占位符设置
- 状态控制（禁用、只读、必填等）
- 扩展区域（按钮或静态文本）
- 样式定制
- 事件监听

## 示例与演示

- `{demos/input-group/basic.vue}`：基本用法
- `{demos/input-group/placeholder.vue}`：占位符
- `{demos/input-group/state.vue}`：状态（禁用、只读等）
- `{demos/input-group/extend.vue}`：扩展区域
- `{demos/input-group/style.vue}`：样式定制
- `{demos/input-group/events.vue}`：事件处理

## 事件

- **onBlur**：输入框失去焦点时触发。
- **onClickLinkLabel**：点击链接标签时触发（需 `enableLinkLabel=true`）。
- **onClickHandle**：点击扩展按钮时触发（需 `enableAddon=true` 且 `addonType="button"`）。
- **onClear**：点击清空按钮时触发（需 `enableClear=true` 且有输入内容）。

> ⚠️ 注意：参考文档中列出的 `clear`, `change`, `focus`, `input` 等原生事件未在 Schema 中显式声明，可能通过底层 Input 组件透传，但不在当前组件 Schema 的直接事件属性中。

## 插槽

- **groupTextTemplate**：用于自定义扩展区域的内容模板（参考文档提及，Schema 未体现，但保留以兼容使用）。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/input-group.schema.json`
- 必填字段: `["type"]`
- 组件类型: `object`
- 忽略字段（非核心配置）: `["id", "appearance", "binding", "visible"]`