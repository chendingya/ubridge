# 属性编辑器 (property-editor)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for property-editor

**type** (`string`)
- 默认值：`property-editor`
- 说明：The type string of property-editor

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件外观样式，包含 class（自定义 CSS 类名）和 style（内联样式字符串）。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：数据绑定配置对象，用于关联组件值与外部数据模型。

**disable** (`string`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许用户编辑内容，默认为 true。

**placeholder** (`string`)
- 默认值：`""`
- 说明：输入框的占位提示文本，当无值时显示。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置为只读模式，禁止用户修改内容，默认为 false。

**require** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，影响表单校验逻辑，默认为 false。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件在 Tab 键导航中的顺序索引，默认为 -1 表示不参与 Tab 导航。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否可见，默认为 true。

**propertyTypes** (`array`)
- 默认值：`[]`
- 说明：支持的属性类型列表，如 ['Const', 'Variable', 'Custom', 'StateMachine', 'Expression']。

**constEnums** (`array`)
- 默认值：`[]`
- 说明：常量属性的可选枚举值列表，用于下拉选择或限制输入范围。

**constType** (`string`)
- 默认值：`""`
- 说明：当前常量属性的数据类型标识，如 'string'、'number'、'boolean' 等。

**variables** (`array`)
- 默认值：`[]`
- 说明：可用变量列表，供用户在表达式或绑定中引用。

**controlName** (`string`)
- 默认值：`""`
- 说明：组件在表单或配置系统中的唯一控件名称，用于数据映射。

**newVariablePrefix** (`string`)
- 默认值：`""`
- 说明：新建变量时自动添加的前缀字符串，用于命名规范化。

**newVariableType** (`string`)
- 默认值：`""`
- 说明：新建变量的默认数据类型，如 'string'、'number' 等。

**stateMachines** (`array`)
- 默认值：`[]`
- 说明：可用的状态机配置列表，供用户选择或绑定状态流转逻辑。

**expressionConfig** (`object`)
- 默认值：`{}`
- 说明：表达式编辑器的配置对象，可能包含语法高亮、函数库、变量作用域等设置。

## 技术规范
- Schema ID: https://farris-design.gitee.io/property-editor.schema.json
- 必填字段: `type`
- 组件类型: object