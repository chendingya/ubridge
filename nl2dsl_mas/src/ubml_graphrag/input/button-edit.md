# Button Edit 按钮输入框（`button-edit`）

Button Edit 是允许在其编辑器内部嵌入按钮的文本输入框。开发者可以自定义输入框的按钮，以便于实现丰富的录入交互形式。

---

## 属性说明

**id** (`string`)  
- 必填  
- 说明：标记组件的唯一标识

**type** (`string`)  
- 默认值：`"button-edit"`  
- 说明：组件类型字符串，固定为 `"button-edit"`

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含以下子属性：
  - **class** (`string`)：自定义 CSS 类名
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（Schema 中无详细描述）

**disable** (`string`)  
- 默认值：`false`  
- ⚠️ **注意**：Schema 定义为 `string`，但参考文档中应为 `boolean`，实际使用建议传入布尔值

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许在输入框编辑文本；当 `inputType` 为 `"tag"` 时，此属性无效

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接样式的标签（Schema 中无描述，参考文档未提及）

**label** (`string`)  
- 默认值：`""`  
- 说明：输入框左侧标签文本

**lableWidth** (`number`)  
- 说明：标签宽度（像素）  
- 📝 **命名提示**：属性名为 `lableWidth`（拼写错误），常见应为 `labelWidth`

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：输入框提示文本

**forcePlaceholder** (`boolean`)  
- 默认值：`false`  
- 说明：是否始终显示提示文本（即使有内容）

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：将输入框设置为只读状态

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（用于表单校验）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引，控制焦点顺序

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- ⚠️ **注意**：Schema 枚举为 `"middle"`，但参考文档 TypeScript 类型为 `'center'`，存在不一致  
- 说明：文本对齐方式；当 `inputType` 为 `"tag"` 时无效

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该组件

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的回调函数名（事件处理）

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名

**autoComplete** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用自动完成录入功能

**buttonContent** (`string`)  
- 默认值：`""`  
- 说明：按钮显示内容，缺省为点击按钮图标

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用清空按钮（点击可快速置空）

**inputType** (`string`)  
- 默认值：`"text"`  
- 可选值：`"text"` | `"tag"`  
- 说明：输入框类型，`"text"` 为普通文本框，`"tag"` 为标签输入模式

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否支持多选（通常与 `popup` 配合使用）

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选值之间的分隔符

**showButtonWhenDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：禁用状态下是否仍显示按钮

**wrapText** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许文本换行（Schema 中无描述）

**onClear** (`string`)  
- 默认值：`""`  
- 说明：点击清空按钮时触发的回调函数名

---

### 弹出面板配置（`popup`）

**popup** (`object`)  
- 说明：配置弹出选择面板的行为和外观
  - **footerButtons** (`array`)：底部按钮配置，默认 `[]`
  - **height** (`number`)：面板高度，默认 `600`
  - **dataMapping** (`object`）：数据映射规则（Schema 中无默认值）
  - **contents** (`array`)：面板内容组件列表，默认 `[]`
  - **showMaxButton** (`boolean`)：是否显示最大化按钮，默认 `true`
  - **showCloseButton** (`boolean`)：是否显示关闭按钮，默认 `true`
  - **showFooter** (`boolean`)：是否显示底部区域，默认 `true`
  - **title** (`string`)：面板标题，默认 `""`
  - **width** (`number`)：面板宽度，默认 `800`

**popupClass** (`string`)  
- 默认值：`""`  
- 说明：弹出面板的自定义 CSS 类名

---

## 使用场景

**基本用法**  
演示文件：`demos/button-edit/basic.vue`

**输入框类型**  
演示文件：`demos/button-edit/inputType.vue`

**对齐方式**  
演示文件：`demos/button-edit/alignment.vue`

**状态（禁用、只读等）**  
演示文件：`demos/button-edit/status.vue`

**按钮自定义**  
演示文件：`demos/button-edit/button.vue`

**清空按钮**  
演示文件：`demos/button-edit/clear.vue`

**文本标签**  
演示文件：`demos/button-edit/label.vue`

**提示信息（placeholder）**  
演示文件：`demos/button-edit/placeholder.vue`

**输入值长度限制**  
演示文件：`demos/button-edit/range.vue`

**弹出面板交互**  
演示文件：`demos/button-edit/popover.vue`  
> 弹出面板的展开依赖 `popupOnInput` 和 `popupOnFocus` 属性（注：这两个属性在 Schema 中未定义，但参考文档提及）

---

## 事件

> ⚠️ 注意：Schema 中仅定义了 `onBlur` 和 `onClear` 等字符串类型的回调名，而参考文档描述了完整的 EventEmitter 事件。实际使用中应以框架实现为准。

**clickButton**  
- 触发时机：点击内置按钮时  
- 参数：`{ origin: PointerEvent, value: string }`

**clear**  
- 触发时机：点击清空按钮时  
- 参数：无

**blur**  
- 触发时机：输入框失去焦点（`inputType="text"` 时有效）  
- 参数：`FocusEvent`

**focus**  
- 触发时机：输入框获得焦点（`inputType="text"` 时有效）  
- 参数：`FocusEvent`

**input**  
- 触发时机：输入内容变化时  
- 参数：当前输入值（`string`）

**keyup / keydown**  
- 触发时机：键盘按键抬起/按下  
- 参数：`KeyboardEvent`

**mouseEnterIcon / mouseLeaveIcon**  
- 触发时机：鼠标移入/移出按钮区域  
- 参数：`MouseEvent`

**click**  
- 触发时机：点击输入框（`inputType="text"` 时有效）  
- 参数：`MouseEvent`

---

## 重要提示

- 🔒 **属性缺失**：参考文档提到的 `minLength`、`maxLength`、`popupOnInput`、`popupOnFocus`、`popupMinWidth`、`buttonBehavior`、`enableTitle`、`customClass` 等属性**未在 Schema 中定义**，可能属于运行时扩展或文档过时。
- 📝 **命名差异**：Schema 使用 `lableWidth`（拼写错误），实际开发中需注意。
- ⚠️ **类型不一致**：
  - `disable` 在 Schema 中为 `string`，但语义应为 `boolean`
  - `textAlign` 枚举值 Schema 为 `"middle"`，参考文档为 `"center"`
- 🚫 **插槽**：当前版本不支持插槽（参考文档明确说明“暂无内容”）

---

> 技术规范  
> - Schema ID: `https://farris-design.gitee.io/button-edit.schema.json`  
> - 必填字段: `["id", "type"]`  
> - 组件类型: `button-edit`