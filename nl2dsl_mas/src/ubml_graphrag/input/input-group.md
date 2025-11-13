# 输入组组件 (input-group)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a Input Group
- 必填：否

**type** (`string`)
- 默认值：`input-group`
- 说明：The type string of Input Group component
- 必填：是

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义 CSS 类名或内联样式，以实现视觉定制。
- 子属性：
  - **class** (`string`)：无描述
  - **style** (`string`)：无描述

**binding** (`object`)
- 默认值：`{}`
- 说明：用于绑定数据模型或指令，具体行为依赖框架实现。通常用于双向绑定或动态值更新。

**formatValidation** (`object`)
- 默认值：`{}`
- 说明：配置格式校验规则对象，用于在输入时验证内容是否符合预设格式（如邮箱、电话等）。

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许用户编辑输入内容。设为 false 时禁止修改，但不同于 readonly，可能仍可聚焦或触发事件。

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：是否启用链接样式的标签（暂无明确上下文，建议结合业务确认用途；若无使用可考虑废弃）

**label** (`string`)
- 默认值：`""`
- 说明：输入框关联的标签文本，用于辅助说明输入内容的含义。

**labelWidth** (`number`)
- 默认值：无
- 说明：标签区域的宽度（单位像素），用于控制布局比例。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框为空时显示的提示文本，引导用户输入内容。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置输入框为只读状态，用户不可修改内容，但仍可选中和复制。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：禁用输入框，使其不可交互（不可聚焦、不可编辑、事件不触发）。

**required** (`boolean`)
- 默认值：`false`
- 说明：标记为必填项，通常配合表单验证使用，提示用户必须填写内容。

**tabIndex** (`number`)
- 默认值：`-1`
- 说明：定义组件在 Tab 键导航中的顺序。-1 表示不可通过 Tab 聚焦，0 表示按文档顺序自动分配。

**maxLength** (`number`)
- 默认值：`""`
- 说明：限制用户可输入的最大字符数，超出部分将被截断或阻止输入。

**textAlign** (`enum`)
- 默认值：`left`
- 说明：设置输入框中文本的水平对齐方式，支持 left（左对齐）、center（居中）、right（右对齐）。
- 可选值：`left` | `middle` | `right`

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否可见。设为 false 时组件不渲染或隐藏。

**onBlur** (`string`)
- 默认值：`""`
- 说明：输入框失去焦点时触发的回调函数名称或表达式。

**onClickLinkLabel** (`string`)
- 默认值：`""`
- 说明：点击链接标签时触发的回调函数名称或表达式（用途待确认，建议结合业务补充或移除）。

**addonDisabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用扩展区域（如右侧按钮或静态文本），设为 true 时扩展内容不可交互。

**addonContent** (`string`)
- 默认值：`""`
- 说明：扩展区域显示的文本内容，常用于附加操作提示或单位说明。

**autoHeight** (`boolean`)
- 默认值：`false`
- 说明：是否根据内容自动调整输入框高度（适用于多行文本场景）。

**enableAddon** (`boolean`)
- 默认值：`false`
- 说明：是否启用扩展区域（右侧按钮或静态文本），设为 true 时显示 addonContent 或相关插槽内容。

**addonType** (`string`)
- 默认值：`button`
- 说明：扩展区域的类型，可选 'button'（可点击按钮）或 'static'（静态文本）。
- 可选值：`button` | `static`

**enableClear** (`boolean`)
- 默认值：`true`
- 说明：是否在输入框有内容时显示清空按钮，点击后清除当前输入值。

**enableViewPassword** (`boolean`)
- 默认值：`false`
- 说明：是否启用“查看密码明文”功能（仅在 inputType 为 password 时生效），通常表现为眼睛图标切换。

**inputType** (`string`)
- 默认值：`input`
- 说明：输入框类型，支持 'input'（普通文本）、'password'（密码掩码）、'text'（多行文本）。
- 可选值：`input` | `password` | `text`

**maxHeight** (`number`)
- 默认值：`500`
- 说明：输入框内容区域的最大高度（单位像素），超出后可能出现滚动条。

**popUp** (`object`)
- 默认值：无
- 说明：配置弹窗相关内容，如标题、尺寸、底部按钮等，通常用于复杂输入场景（如富文本、选择器嵌入等）。
- 子属性：
  - **footerButtons** (`array`)：默认值 `[]`
  - **height** (`number`)：默认值 `600`
  - **dataMapping** (`object`)：(Schema 中无描述)
  - **contents** (`array`)：默认值 `[]`
  - **showMaxButton** (`boolean`)：默认值 `true`
  - **showCloseButton** (`boolean`)：默认值 `true`
  - **showFooter** (`boolean`)：默认值 `true`
  - **title** (`string`)：默认值 `""`
  - **width** (`number`)：默认值 `800`

**groupText** (`string`)
- 默认值：`""`
- 说明：扩展按钮上显示的文本内容，可通过插槽 groupTextTemplate 自定义渲染。

**onClickHandle** (`string`)
- 默认值：`""`
- 说明：点击扩展区域图标或按钮时触发的回调函数名称或表达式。

**showButtonWhenDisabled** (`boolean`)
- 默认值：`false`
- 说明：当组件处于禁用或只读状态时，是否仍然显示扩展按钮（不影响按钮是否可点击）。

**onClear** (`string`)
- 默认值：`""`
- 说明：点击清空按钮时触发的回调函数名称或表达式。

**updateOn** (`string`)
- 默认值：`blur`
- 说明：指定 modelValue 更新的时机，可选 'blur'（失焦时更新）或 'input'（输入时实时更新）。

## 技术规范
- Schema ID: https://farris-design.gitee.io/input-group.schema.json
- 必填字段: ["type"]
- 组件类型: object