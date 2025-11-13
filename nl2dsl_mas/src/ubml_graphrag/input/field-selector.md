# 字段选择器 (field-selector)

## 属性说明

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个字段选择器组件，禁用后用户无法打开弹窗或进行任何交互。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否设为只读模式，只读状态下可查看当前值但不可更改或打开选择弹窗。

**modelValue** (`object`)  
- 默认值：`null`  
- 说明：组件当前选中的值，支持字符串或数组类型（取决于 multiSelect 设置），作为 v-model 绑定值使用。

**data** (`array`)  
- 默认值：`[]`  
- 说明：弹窗内展示的主数据源，数组结构，每一项为对象，用于渲染字段列表。

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：数据项中用作唯一标识的字段名，默认为 'id'，用于内部匹配与选中状态管理。

**columns** (`array`)  
- 默认值：`[]`  
- 说明：弹窗表格列配置，数组结构，每项定义 field（字段名）与 title（列标题），默认显示 code/name/fieldType 三列。

**title** (`string`)  
- 默认值：`"字段选择器"`  
- 说明：弹窗标题文字，默认为“字段选择器”，可自定义以适配不同业务场景。

**modalWidth** (`number`)  
- 默认值：`800`  
- 说明：弹窗宽度，单位为像素，默认 800。注意：reference 中误标为 600，应以 props/schema 为准。

**modalHeight** (`number`)  
- 默认值：`600`  
- 说明：弹窗高度，单位为像素，默认 600。注意：reference 中误标为 500，应以 props/schema 为准。

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选，默认 false。开启后支持选择多个字段，结果以数组形式返回。

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选模式下，modelValue 为字符串时使用的分隔符，默认为英文逗号 ','。

**bindingData** (`array`)  
- 默认值：`[]`  
- 说明：用于绑定的辅助数据源，通常配合 bindingType 使用，提供额外选项或上下文数据。

**textField** (`string`)  
- 默认值：`"code"`  
- 说明：用于显示文本内容的字段名，默认为 'code'，决定弹窗列表中显示的字段值。

**beforeOpenDialog** (`object`)  
- 默认值：`null`  
- 说明：弹窗打开前的钩子函数，可用于动态加载数据或权限校验，返回 false 可阻止弹窗打开。

**editorParams** (`object`)  
- 默认值：`null`  
- 说明：传递给弹窗编辑器的额外参数对象，用于定制弹窗行为或数据过滤条件。

**onSubmitModal** (`object`)  
- 默认值：`null`  
- 说明：弹窗确认提交时的回调函数，可用于处理选中结果或执行后续逻辑。

**onFieldSelected** (`object`)  
- 默认值：`null`  
- 说明：字段被选中时的回调函数，实时响应用户选择操作，参数为当前选中项或数组。

**repositoryToken** (`object`)  
- 默认值：`null`  
- 说明：用于依赖注入的服务标识符，指向 FieldSelectorService 实现，支持自定义数据获取逻辑。

## 技术规范
- Schema ID: `https://farris-design.gitee.io/field-selector.schema.json`
- 必填字段: 无
- 组件类型: `object`