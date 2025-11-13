# 日期选择器（date-picker）

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：日期选择器的唯一标识符。

**type** (`string`)  
- 默认值：`"date-picker"`  
- 必填  
- 说明：组件类型字符串，固定为 `"date-picker"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件外观样式的对象。  
  - **class** (`string`)：CSS 类名。  
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置对象。

**disabled** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中类型为 `string`，但语义上应为布尔值，实际使用时建议传入 `"true"` 或 `"false"` 字符串。

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许用户直接编辑输入框内容。

**placeholder** (`string`)  
- 默认值：`"请选择日期"`  
- 说明：输入框占位提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读，禁止用户交互。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，控制键盘焦点顺序。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。

**displayFormat** (`enum`)  
- 默认值：`"yyyy-MM-dd"`  
- 说明：日期在 UI 上的显示格式。

**valueFormat** (`enum`)  
- 默认值：`"yyyy-MM-dd"`  
- 说明：组件内部存储或输出的日期格式。

**maxDate** (`string`)  
- 默认值：无  
- 说明：可选的最大日期，格式需与 `valueFormat` 一致。

**minDate** (`string`)  
- 默认值：无  
- 说明：可选的最小日期，格式需与 `valueFormat` 一致。

**showTime** (`boolean`)  
- 默认值：`false`  
- 说明：是否在日期选择器中显示时间选择部分。

> ⚠️ 注意：参考文档中提到的属性如 `highlightSaturday`、`highlightSunday`、`maxYear`、`minYear`、`nameOfMonths`、`disableWeekends`、`highlightDates`、`enalbeQuickSelect` 等，在当前 JSON Schema 中未定义，可能属于扩展功能或旧版 API，不在本技术规范覆盖范围内。

## 使用场景

- 基本日期选择
- 自定义日期格式显示与存储
- 限制可选日期范围（通过 `minDate` / `maxDate`）
- 启用时间选择（`showTime: true`）
- 控制组件交互状态（禁用、只读、必填等）

## 示例与演示

- [基本用法](demos/date-picker/basic.vue)
- [日期格式化](demos/date-picker/date_format.vue)
- [设置最大最小日期边界](demos/date-picker/date_boundary.vue)
- [日期范围选择](demos/date-picker/date-range.vue)
- [快捷日期选择](demos/date-picker/date-quick-selector.vue)

> 注：部分高级功能（如高亮特定日期、禁用周末、自定义月份名称、年/月视图等）在当前 Schema 中未体现，若需使用，请确认运行时是否支持扩展属性。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/date-picker.schema.json`
- **必填字段**: `type`
- **忽略字段（非核心配置）**: `id`, `appearance`, `binding`, `visible`
- **组件类型**: `object`