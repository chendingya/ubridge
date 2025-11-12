# Number Range 数字区间输入框

Number Range 数字区间输入框用来展示和录入数字区间类数据。

---

## 属性说明

**id** (`string`)  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"number-range"`  
- 说明：组件类型字符串，用于标识该组件为数字区间输入框  
- 必填

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个组件

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（用户不能修改值，但可以聚焦）

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑（控制输入框是否允许用户输入）

**precision** (`number`)  
- 默认值：`0`  
- 说明：数值精度（小数位数）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，用于控制键盘焦点顺序

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见

**beginValue** (`number`)  
- 说明：区间的下限值（起始值）

**endValue** (`number`)  
- 说明：区间的上限值（结束值）

**nullable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许值为空（null 或 undefined）

**min** (`string`)  
- 说明：允许输入的最小值（注意：Schema 中定义为 string，但参考文档中为 number）

**max** (`string`)  
- 说明：允许输入的最大值（注意：Schema 中定义为 string，但参考文档中为 number）

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

### 绑定配置 (binding)

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（Schema 中未详细定义）

### 占位符 (placeholder)

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位提示文本（注意：参考文档中分别定义了 `beginPlaceholder` 和 `endPlaceholder`，但 Schema 中只有统一的 `placeholder`）

---

## 扩展属性（仅在参考文档中提及）

以下属性在参考文档中有定义，但在提供的 JSON Schema 中**未包含**：

- **beginPlaceholder** (`string`)：下限空白提示文本，默认为“请输入开始数字”
- **endPlaceholder** (`string`)：上限空白提示文本，默认为“请输入结束数字”
- **showButton** (`boolean`)：是否显示微调按钮，默认 `true`
- **textAlign** (`string`)：文本对齐方式，可选 `left` / `center` / `right`，默认 `left`
- **useThousands** (`boolean`)：是否使用千分位分隔符，默认 `true`
- **groupSeparator** (`string`)：千分位符号，默认 `,`
- **groupSize** (`number`)：千分位每组字符数，默认 `3`
- **prefix** (`string`)：数值前缀
- **suffix** (`string`)：数值后缀
- **decimalSeparator** (`string`)：小数点符号，默认 `.`
- **showZero** (`boolean`)：是否显示 0 值，默认 `true`
- **formatter** (`Function`)：自定义格式化函数 `(val: number) => string`
- **parser** (`Function`)：自定义反格式化函数 `(val: string | number) => number`

> ⚠️ 注意：上述扩展属性在当前 JSON Schema 中未定义，如需使用请确认运行时组件是否支持。

---

## 事件

**beginValueChange**  
- 触发时机：当下限值（beginValue）发生变化时  
- 参数：`string | number` —— 新的下限值

**endValueChange**  
- 触发时机：当上限值（endValue）发生变化时  
- 参数：`string | number` —— 新的上限值

---

## 使用场景

### 基本用法  
演示文件：`demos/number-range/appearance.vue`

### 禁用状态  
演示文件：`demos/number-range/disabled.vue`

### 只读模式  
演示文件：`demos/number-range/readonly.vue`

### 可编辑控制  
演示文件：`demos/number-range/editable.vue`

### 最大值与最小值限制  
演示文件：`demos/number-range/max-min-value.vue`

### 格式化显示（千分位、前缀后缀等）  
演示文件：`demos/number-range/format.vue`

### 空值与零值处理  
演示文件：`demos/number-range/zero-null.vue`

---

## 重要提示

- **类型不一致**：Schema 中 `min` 和 `max` 定义为 `string`，但参考文档中为 `number`，实际使用时建议以组件实现为准（通常应为数值类型）。
- **占位符差异**：Schema 仅提供统一的 `placeholder`，而参考文档支持分别设置起止占位符（`beginPlaceholder` / `endPlaceholder`），可能存在版本差异或 Schema 未同步更新。
- **扩展功能缺失**：格式化相关属性（如 `useThousands`, `formatter` 等）在 Schema 中未体现，若需使用，请确保目标组件版本支持。

---

**技术规范**  
- Schema ID: `https://farris-design.gitee.io/number-range.schema.json`  
- 必填字段: `["type"]`  
- 组件类型: `"number-range"`