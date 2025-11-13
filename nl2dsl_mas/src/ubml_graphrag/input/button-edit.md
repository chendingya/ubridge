# 按钮输入框 (button-edit)

按钮输入框（Button Edit）是一种允许在其编辑器内部嵌入按钮的文本输入组件。开发者可以自定义输入框右侧的按钮内容，以实现丰富的录入交互形式，例如弹出选择面板、清空输入、打开模态窗口等。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"button-edit"`  
- 说明：组件类型字符串，固定为 `"button-edit"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于设置组件的外观样式。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置对象（具体结构由运行时框架决定）。

**disable** (`string`)  
- 默认值：`false`  
- 说明：将组件设置为禁用状态。注意：Schema 中类型为 `string`，但参考文档中为 `boolean`，实际使用应以布尔值为准（如 `"true"` 字符串可能被解析为真）。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许在输入框中编辑文本。当 `inputType` 为 `"tag"` 时，此属性无效。

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接样式的标签（点击可触发事件）。

**label** (`string`)  
- 默认值：`""`  
- 说明：输入框左侧的标签文本。

**lableWidth** (`number`)  
- 无默认值  
- 说明：标签区域的宽度（单位：px）。注意字段名为 `lableWidth`（拼写错误，应为 `labelWidth`）。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框的占位提示文本。

**forcePlaceholder** (`boolean`)  
- 默认值：`false`  
- 说明：是否始终显示占位符，即使输入框已有内容。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：将输入框设为只读状态，用户无法修改内容。

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（通常用于表单验证）。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 Tab 键导航索引。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：输入框中文本的对齐方式。注意：Schema 中枚举为 `"middle"`，但参考文档使用 `"center"`；实际实现应以 Schema 为准（即使用 `"middle"` 表示居中）。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该组件。

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：输入框失去焦点时触发的回调函数名称（字符串形式，用于事件绑定）。

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名称。

**autoComplete** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用浏览器自动完成功能。

**buttonContent** (`string`)  
- 默认值：`""`  
- 说明：按钮区域显示的内容（支持文本或图标类名）。若为空，则显示默认按钮图标。

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示清空按钮（位于输入框右侧）。

**inputType** (`string`)  
- 默认值：`"text"`  
- 可选值：`"text"` | `"tag"`  
- 说明：输入框类型。`"text"` 为普通文本输入，`"tag"` 为标签式输入（多选场景）。

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否支持多选（通常与 `inputType: "tag"` 配合使用）。

**popup** (`object`)  
- 默认值：见下  
- 说明：配置弹出面板（Popup/Modal）的行为和内容。
  - **footerButtons** (`array`)：底部按钮配置，默认 `[]`。
  - **height** (`number`)：弹窗高度，默认 `600`。
  - **dataMapping** (`object`)：数据映射规则。
  - **contents** (`array`)：弹窗内容组件列表，默认 `[]`。
  - **showMaxButton** (`boolean`)：是否显示最大化按钮，默认 `true`。
  - **showCloseButton** (`boolean`)：是否显示关闭按钮，默认 `true`。
  - **showFooter** (`boolean`)：是否显示底部区域，默认 `true`。
  - **title** (`string`)：弹窗标题，默认 `""`。
  - **width** (`number`)：弹窗宽度，默认 `800`。

**popupClass** (`string`)  
- 默认值：`""`  
- 说明：弹出面板的自定义 CSS 类名。

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选模式下，多个值之间的分隔符。

**showButtonWhenDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：即使组件被禁用，是否仍显示按钮。

**wrapText** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许文本换行显示。

**onClear** (`string`)  
- 默认值：`""`  
- 说明：点击清空按钮时触发的回调函数名称。

## 使用场景

- **基本用法**：通过 `v-model` 实现双向数据绑定。
- **输入框类型**：支持普通文本输入和标签式输入（`inputType`）。
- **对齐方式**：控制输入内容的水平对齐（`textAlign`）。
- **状态控制**：支持禁用（`disable`）、只读（`readonly`）、必填（`require`）等状态。
- **按钮定制**：通过 `buttonContent` 自定义按钮内容，结合事件实现交互。
- **清空功能**：启用 `enableClear` 快速清除输入内容。
- **标签与提示**：配置 `label`、`placeholder` 提升表单可读性。
- **弹出面板**：通过 `popup` 配置复杂选择界面（如树形选择、表格选择等）。

## 示例与演示

- `{demos/button-edit/basic.vue}`：基础双向绑定示例。
- `{demos/button-edit/inputType.vue}`：切换 `text` 与 `tag` 输入类型。
- `{demos/button-edit/alignment.vue}`：文本对齐方式演示。
- `{demos/button-edit/status.vue}`：禁用、只读等状态展示。
- `{demos/button-edit/button.vue}`：自定义按钮内容与行为。
- `{demos/button-edit/clear.vue}`：启用清空按钮。
- `{demos/button-edit/label.vue}`：标签配置。
- `{demos/button-edit/placeholder.vue}`：占位符与强制显示。
- `{demos/button-edit/range.vue}`：输入长度限制（需结合其他属性实现）。
- `{demos/button-edit/popover.vue}`：弹出面板交互（依赖 `popup` 配置）。

## 事件

- **onBlur**：输入框失去焦点时触发。
- **onClickLinkLabel**：点击链接标签时触发。
- **onClear**：点击清空按钮时触发。

> 注：参考文档中列出的 `click`、`focus`、`keyup` 等事件未在 Schema 中体现，可能由运行时框架自动处理或通过其他机制绑定。Schema 仅显式声明了 `onBlur`、`onClickLinkLabel` 和 `onClear` 三个事件回调字段。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/button-edit.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `object`