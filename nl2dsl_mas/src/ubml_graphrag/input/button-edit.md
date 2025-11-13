# 按钮编辑组件 (button-edit)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Input Group

**type** (`string`)
- 默认值：`button-edit`
- 说明：The type string of Input Group component

**appearance** (`object`)
- 默认值：`{}`
- 说明：组件的外观定制配置，包含自定义 CSS 类名（class）和内联样式（style）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于关联组件值与外部数据模型（具体结构由框架运行时决定）。

**disable** (`string`)
- 默认值：`false`
- 说明：是否禁用组件。禁用状态下，输入框不可编辑且按钮默认不可点击（除非 showButtonWhenDisabled 为 true）。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许在输入框中编辑文本。当 inputType 为 'tag' 时，此属性无效。

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：是否启用链接样式的标签（当前文档未详述具体行为，可能为遗留或特定场景属性）。

**label** (`string`)
- 默认值：`""`
- 说明：输入框左侧显示的标签文本。

**lableWidth** (`number`)
- 无默认值
- 说明：标签区域的宽度（单位：像素）。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框的占位提示文本。

**forcePlaceholder** (`boolean`)
- 默认值：`false`
- 说明：是否始终显示占位提示文本，即使输入框已有内容。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否将输入框设为只读。只读状态下不可编辑，但可复制内容，且按钮默认不可点击。

**require** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项（用于表单校验）。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件的 Tab 键导航顺序索引。

**textAlign** (`string`)
- 默认值：`left`
- 说明：输入框中文本的对齐方式。可选值：'left'（左对齐）、'middle'（居中对齐）、'right'（右对齐）。当 inputType 为 'tag' 时，此属性无效。
- 可选值：`left` | `middle` | `right`

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否显示该组件。

**onBlur** (`string`)
- 默认值：`""`
- 说明：输入框失去焦点时触发的事件回调函数名（字符串形式，指向方法名）。

**onClickLinkLabel** (`string`)
- 默认值：`""`
- 说明：点击链接标签时触发的事件回调函数名（字符串形式）。

**autoComplete** (`boolean`)
- 默认值：`false`
- 说明：是否启用浏览器原生自动完成功能。

**buttonContent** (`string`)
- 默认值：`""`
- 说明：按钮区域显示的内容，支持 HTML 字符串（如图标）。

**enableClear** (`boolean`)
- 默认值：`true`
- 说明：是否显示清空按钮，点击可快速清空输入框内容。

**inputType** (`string`)
- 默认值：`text`
- 说明：输入框类型。'text' 为普通文本输入框，'tag' 为标签输入模式（支持多选等）。
- 可选值：`text` | `tag`

**multiSelect** (`boolean`)
- 默认值：`false`
- 说明：是否支持多选模式（通常与 inputType='tag' 配合使用）。

**popup** (`object`)
- 无默认值
- 说明：弹出面板的配置对象，包含标题、尺寸、内容、页脚按钮等。
- 子属性：
  - **footerButtons** (`array`)  
    默认值：`[]`
  - **height** (`number`)  
    默认值：`600`
  - **dataMapping** (`object`)  
    (Schema 中无描述)
  - **contents** (`array`)  
    默认值：`[]`
  - **showMaxButton** (`boolean`)  
    默认值：`true`
  - **showCloseButton** (`boolean`)  
    默认值：`true`
  - **showFooter** (`boolean`)  
    默认值：`true`
  - **title** (`string`)  
    默认值：`""`
  - **width** (`number`)  
    默认值：`800`

**popupClass** (`string`)
- 默认值：`""`
- 说明：附加到弹出面板根元素的自定义 CSS 类名。

**separator** (`string`)
- 默认值：`,`
- 说明：(Schema 中无描述)

**showButtonWhenDisabled** (`boolean`)
- 默认值：`false`
- 说明：组件禁用时是否仍显示按钮。

**wrapText** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**onClear** (`string`)
- 默认值：`""`
- 说明：点击清空按钮时触发的事件回调函数名（字符串形式）。

## 技术规范
- Schema ID: https://farris-design.gitee.io/button-edit.schema.json
- 必填字段: ["id", "type"]
- 组件类型: object