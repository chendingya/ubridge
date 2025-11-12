# Number Spinner 数字输入框

Number Spinner 数字输入框用于展示和录入数字类数据，支持精度控制、千分位格式化、最大最小值限制等特性。

---

## 属性说明

**id** (`string`)  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"number-spinner"`  
- 必填  
- 说明：组件类型标识字符串

### 外观与交互配置

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置对象  
  - **class** (`string`)：自定义 CSS 类名  
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（通常由框架自动处理）

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。设为 `false` 时用户无法修改值，但可通过 API 设置

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。设为 `true` 时显示为不可编辑状态，但值仍可被程序修改

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用。设为 `true` 时组件完全不可交互，且通常显示为灰色

**placeholder** (`string`)  
- 默认值：`"请输入数字"`  
- 说明：输入框为空时显示的提示文本

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（影响表单验证）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键导航顺序索引

### 数值范围与步长

**min** (`number`)  
- 说明：允许输入的最小值（无默认值，即不限制下限）

**max** (`number`)  
- 说明：允许输入的最大值（无默认值，即不限制上限）

**step** (`number`)  
- 默认值：`1`  
- 说明：每次点击微调按钮或使用方向键时的增减步长

**precision** (`number`)  
- 默认值：`0`  
- 说明：数值的小数位数精度（例如 `2` 表示保留两位小数）

### 显示格式

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：输入框中文本的对齐方式

**useThousands** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用千分位分隔符（如 `1,000,000`）

**showZero** (`boolean`)  
- 默认值：`true`  
- 说明：当值为 `0` 时是否显示 `0`（若为 `false`，则可能显示为空）

**nullable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许值为空（`null` 或空字符串）

### 高级功能

**keyboard** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用键盘操作（如上下方向键调整数值）

**bigNumber** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用大数支持（适用于超出 JavaScript 安全整数范围的数值）

### 事件回调

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的回调函数名称（通常为方法名字符串）

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击关联标签时触发的回调函数名称

> ⚠️ 注意：参考文档中提到的 `showButton`、`groupSeparator`、`groupSize`、`prefix`、`suffix`、`decimalSeparator`、`formatter`、`parser` 等属性在当前 JSON Schema 中**未定义**，可能属于其他版本或扩展功能，使用时需确认实际组件实现是否支持。

---

## 使用场景

**基本用法**  
演示文件：`demos/number-spinner/appearance.vue`

**禁用状态**  
演示文件：`demos/number-spinner/disabled.vue`

**只读模式**  
演示文件：`demos/number-spinner/readonly.vue`

**可编辑控制**  
演示文件：`demos/number-spinner/editable.vue`

**最大值与最小值限制**  
演示文件：`demos/number-spinner/max-min-value.vue`

**格式化显示（千分位、精度等）**  
演示文件：`demos/number-spinner/format.vue`

**空值与零值处理**  
演示文件：`demos/number-spinner/zero-null.vue`

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/number-spinner.schema.json`
- **必填字段**: `type`
- **组件类型**: `number-spinner`
- **忽略字段（不参与校验或渲染）**: `id`, `appearance`, `binding`, `visible`

> 💡 提示：尽管 `id`、`appearance`、`binding` 被标记为 `ignore`，它们仍可用于运行时配置或框架集成，但不会影响组件的核心行为校验。