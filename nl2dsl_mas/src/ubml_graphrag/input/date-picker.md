# Date Picker 日期选择组件

Date Picker 组件用于在用户界面中选择日期，支持多种格式、范围限制、高亮与禁用策略等高级功能。

---

## 技术规范（JSON Schema）

- **Schema ID**: `https://farris-design.gitee.io/date-picker.schema.json`
- **组件类型**: `date-picker`
- **必填字段**: `type`
- **忽略字段（非核心配置）**: `id`, `appearance`, `binding`, `visible`

---

## 属性说明

### 基础属性

**type** (`string`)  
- 默认值：`"date-picker"`  
- 说明：组件的类型标识符，必须为 `"date-picker"`

**disabled** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中定义为 `string` 类型，但通常应传入布尔值字符串如 `"true"` / `"false"`，实际使用时建议确认运行时行为。

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许手动编辑输入框内容

**placeholder** (`string`)  
- 默认值：`"请选择日期"`  
- 说明：输入框占位文本

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可交互但可显示）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键导航顺序

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见（该属性被标记为可忽略，通常由布局容器控制）

---

### 外观与绑定（可选）

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：自定义样式配置  
  - `class`: 自定义 CSS 类名（`string`）  
  - `style`: 内联样式字符串（`string`）

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（具体结构由框架决定）

---

### 日期格式

**displayFormat** (`enum` / 实际为 `string`)  
- 默认值：`"yyyy-MM-dd"`  
- 说明：日期在 UI 上的显示格式（如 `"MM/dd/yyyy"`）

**valueFormat** (`enum` / 实际为 `string`)  
- 默认值：`"yyyy-MM-dd"`  
- 说明：组件内部存储或输出的日期格式（通常与后端接口一致）

> ⚠️ 注意：Schema 中将 `displayFormat` 和 `valueFormat` 定义为 `enum`，但未提供枚举值列表，实际应视为 `string` 类型。

---

### 日期范围限制

**minDate** (`string`)  
- 说明：可选的最小日期（格式需与 `valueFormat` 一致，如 `"2020-01-01"`）

**maxDate** (`string`)  
- 说明：可选的最大日期（格式同上）

> 📝 参考文档中还提到了 `minYear`（默认 1）和 `maxYear`（默认 2500），但 Schema 未包含这两个属性。若需年份级限制，请确认是否通过 `minDate`/`maxDate` 实现或为扩展功能。

---

### 时间支持

**showTime** (`boolean`)  
- 默认值：`false`  
- 说明：是否在日期选择器中同时显示时间选择器（时分秒）

---

### 高亮与禁用策略（来自参考文档）

以下属性在参考文档中定义，但 **未出现在 JSON Schema 中**，可能为运行时扩展属性或文档超前：

- **highlightSaturday** (`boolean`, 默认 `false`)：高亮周六
- **highlightSunday** (`boolean`, 默认 `false`)：高亮周日
- **disableWeekends** (`boolean`, 默认 `false`)：禁用周末（周六、周日）
- **disableWeekdays** (`Array<string>`, 默认 `[]`)：禁用特定星期几（如 `["Mon", "Wed"]`）
- **highlightDates** (`Array<DateObject>`, 默认 `[]`)：高亮特定日期
- **nameOfMonths** (`Object`, 默认为英文缩写)：自定义月份名称，例如：
  ```ts
  {
    1: 'Jan', 2: 'Feb', ..., 12: 'Dec'
  }
  ```
- **enableQuickSelect** (`boolean`, 默认 `false`)：启用快捷日期选择（如“今天”、“本周”等）

> 🔍 这些属性虽不在 Schema 中，但在演示示例中广泛使用，建议在实现时予以支持。

---

## 使用场景与演示

以下功能均有对应演示文件，可用于参考实现：

- **基本用法**  
  演示文件：`demos/date-picker/basic.vue`

- **日期格式化**  
  演示文件：`demos/date-picker/date_format.vue`

- **设置最大最小日期边界**  
  演示文件：`demos/date-picker/date_boundary.vue`

- **高亮周六或周日**  
  演示文件：`demos/date-picker/highlight.vue`

- **自定义月份名称**  
  演示文件：`demos/date-picker/name_of_months.vue`

- **高亮特定日期**  
  演示文件：`demos/date-picker/highlight_dates.vue`

- **禁用周末**  
  演示文件：`demos/date-picker/disable_weekends.vue`

- **禁用特定星期几**  
  演示文件：`demos/date-picker/disable_weekdays.vue`

- **月份视图模式**  
  演示文件：`demos/date-picker/month_view.vue`

- **年份视图模式**  
  演示文件：`demos/date-picker/year_view.vue`

- **自定义每周起始日**  
  演示文件：`demos/date-picker/first_day_week.vue`

- **日期范围选择**  
  演示文件：`demos/date-picker/date-range.vue`

- **日期快捷选择**  
  演示文件：`demos/date-picker/date-quick-selector.vue`

---

## 注意事项

1. **类型不一致**：`disabled` 在 Schema 中为 `string`，但语义上应为布尔值，使用时需注意框架如何解析。
2. **扩展属性缺失**：高亮、禁用、快捷选择等功能属性未在 Schema 中声明，可能需通过 `binding` 或额外配置传入。
3. **格式兼容性**：`displayFormat` 与 `valueFormat` 支持的格式取决于底层日期库（如 Day.js 或 date-fns）。
4. **国际化**：月份名称、星期起始日等支持本地化配置。

--- 

> ✅ 建议：在实际项目中，优先以参考文档中的演示代码为准，Schema 可作为基础结构校验，但需补充运行时所需的扩展属性。