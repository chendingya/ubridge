# Number Spinner 数字输入框 (number-spinner)

Number Spinner 数字输入框用于展示和录入数字类数据，支持格式化、精度控制、最大最小值限制等功能。

## 属性说明

**id** (`string`)  
- 无默认值 / 非必填  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"number-spinner"`  
- 必填  
- 说明：组件类型字符串，固定为 `"number-spinner"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 非必填  
- 说明：外观相关配置。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 非必填  
- 说明：数据绑定配置（具体结构由框架决定）。

**editable** (`boolean`)  
- 默认值：`true`  
- 非必填  
- 说明：是否可编辑。设为 `false` 时禁止用户修改内容。

**placeholder** (`string`)  
- 默认值：`"请输入数字"`  
- 非必填  
- 说明：输入框为空时显示的提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 非必填  
- 说明：是否只读。设为 `true` 时用户不能修改值，但可聚焦和复制。

**disabled** (`boolean`)  
- 默认值：`false`  
- 非必填  
- 说明：是否禁用。设为 `true` 时组件不可交互且通常显示为灰色。

**required** (`boolean`)  
- 默认值：`false`  
- 非必填  
- 说明：是否为必填项（主要用于表单验证）。

**precision** (`number`)  
- 默认值：`0`  
- 非必填  
- 说明：数值的小数位数精度。

**min** (`number`)  
- 无默认值 / 非必填  
- 说明：允许输入的最小值。

**max** (`number`)  
- 无默认值 / 非必填  
- 说明：允许输入的最大值。

**step** (`number`)  
- 默认值：`1`  
- 非必填  
- 说明：每次增减的步长。

**tabindex** (`number`)  
- 默认值：`-1`  
- 非必填  
- 说明：组件的 tabindex 属性，控制键盘焦点顺序。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 非必填  
- 说明：输入框内文本的对齐方式。

**nullable** (`boolean`)  
- 默认值：`false`  
- 非必填  
- 说明：是否允许值为空（null 或 undefined）。

**showZero** (`boolean`)  
- 默认值：`true`  
- 非必填  
- 说明：当值为 0 时是否显示（若为 `false`，0 值可能显示为空）。

**useThousands** (`boolean`)  
- 默认值：`true`  
- 非必填  
- 说明：是否启用千分位分隔符（如 1,000）。

**keyboard** (`boolean`)  
- 默认值：`true`  
- 非必填  
- 说明：是否启用键盘操作（如方向键、Enter 等）。

**bigNumber** (`boolean`)  
- 默认值：`false`  
- 非必填  
- 说明：是否启用大数支持（如处理超过 JavaScript 安全整数范围的数值）。

**onBlur** (`string`)  
- 默认值：`""`  
- 非必填  
- 说明：失焦事件的回调函数名称（由框架解析执行）。

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 非必填  
- 说明：点击链接标签时的回调函数名称（用途需结合具体业务）。

> ⚠️ 注意：参考文档中提到的 `showButton`、`groupSeparator`、`groupSize`、`prefix`、`suffix`、`decimalSeparator`、`formatter`、`parser` 等属性 **未在 JSON Schema 中定义**，因此不属于当前组件的标准属性，可能为旧版或扩展功能，不建议依赖。

## 使用场景

- **基本用法**：`demos/number-spinner/appearance.vue`
- **禁用状态**：`demos/number-spinner/disabled.vue`
- **只读模式**：`demos/number-spinner/readonly.vue`
- **可编辑控制**：`demos/number-spinner/editable.vue`
- **最大值与最小值限制**：`demos/number-spinner/max-min-value.vue`
- **格式化显示**：`demos/number-spinner/format.vue`
- **空值与零值处理**：`demos/number-spinner/zero-null.vue`

## 示例与演示

所有示例均通过 Vue 单文件组件实现，路径如下：
- 基础样式：`{demos/number-spinner/appearance.vue}`
- 禁用：`{demos/number-spinner/disabled.vue}`
- 只读：`{demos/number-spinner/readonly.vue}`
- 可编辑：`{demos/number-spinner/editable.vue}`
- 最大最小值：`{demos/number-spinner/max-min-value.vue}`
- 格式化：`{demos/number-spinner/format.vue}`
- 零值与空值：`{demos/number-spinner/zero-null.vue}`

## 事件

- **onBlur**：输入框失去焦点时触发，值为回调函数名字符串。
- **onClickLinkLabel**：点击关联链接标签时触发（具体行为由业务逻辑定义）。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/number-spinner.schema.json`
- **必填字段**: `type`
- **组件类型**: `object`
- **忽略字段（非核心配置）**: `id`, `appearance`, `binding`, `visible`