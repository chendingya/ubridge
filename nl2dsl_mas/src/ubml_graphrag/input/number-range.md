# 数字区间 (number-range)

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：The unique identifier for a number-range  

**type** (`string`)  
- 默认值：`number-range`  
- 说明：The type string of number-range component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：自定义组件外观样式，包括 CSS 类名与内联样式。  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)  
- 默认值：`{}`  
- 说明：预留的数据绑定配置对象，用于动态绑定组件值或行为（具体实现依赖运行时框架）。  

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：设置组件是否禁用，禁用状态下用户无法交互。  

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：设置组件内容是否可编辑，设为 false 时保留显示但禁止修改。  

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：当组件值为空时显示的提示文本。  

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：设置组件是否只读，只读状态下可聚焦和复制，但不可修改值。  

**required** (`boolean`)  
- 默认值：`false`  
- 说明：标记该字段为必填项，通常用于表单校验。  

**precision** (`number`)  
- 默认值：`0`  
- 说明：设置数值的小数点后保留位数，超出部分将四舍五入。  

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：设置组件在页面 Tab 键导航中的顺序，-1 表示不可通过 Tab 聚焦。  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否渲染显示，设为 false 时组件从 DOM 中隐藏。  

**beginValue** (`number`)  
- 默认值：无  
- 说明：数字区间的下限值，支持数字或字符串类型。  

**endValue** (`number`)  
- 默认值：无  
- 说明：数字区间的上限值，支持数字或字符串类型。  

**nullable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许值为空（null 或 undefined），设为 true 时可清空输入。  

**min** (`string`)  
- 默认值：无  
- 说明：允许输入的最小值，用于限制 beginValue 和 endValue 的合法范围。  

**max** (`string`)  
- 默认值：无  
- 说明：允许输入的最大值，用于限制 beginValue 和 endValue 的合法范围。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/number-range.schema.json
- 必填字段: `type`
- 组件类型: object