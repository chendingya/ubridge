# 项集合编辑器 (item-collection-editor)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a item-collection-editor

**type** (`string`)
- 默认值：`"item-collection-editor"`
- 必填
- 说明：The type string of item-collection-editor component

**requiredFields** (`array`)
- 默认值：`[]`
- 说明：指定哪些列是必填项，数组元素为列字段名。

**uniqueFields** (`array`)
- 默认值：`[]`
- 说明：指定哪些列的值必须唯一，数组元素为列字段名。

**dynamicMappingKeys** (`boolean`)
- 默认值：`false`
- 说明：是否启用动态键值映射模式，默认关闭。

**columns** (`array`)
- 默认值：`[]`
- 说明：定义表格列配置，类型为 DataGridColumn 数组。

**modalTitle** (`string`)
- 默认值：`""`
- 说明：弹窗标题，用于自定义模态框头部文字。

**canEmpty** (`boolean`)
- 默认值：`true`
- 说明：是否允许清空所有数据项，默认允许。

**valueField** (`string`)
- 默认值：`"value"`
- 说明：在动态映射模式下，指定数据对象中作为“值”的字段名，默认为 'value'。

**nameField** (`string`)
- 默认值：`"name"`
- 说明：在动态映射模式下，指定数据对象中作为“名称/标签”的字段名，默认为 'name'。

**idField** (`string`)
- 默认值：`"value"`
- 说明：当前假定与 valueField 一致，用于标识数据项的唯一键，默认为 'value'。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否进入只读模式，禁止编辑操作，默认为 false。

**modelValue** (`string`)
- 默认值：`""`
- 说明：组件绑定的数据值，应为对象数组。

**beforeSubmit** (`object`)
- 默认值：`null`
- 说明：提交前钩子函数，可用于数据校验或转换。

**title** (`string`)
- 默认值：`"项编辑器"`
- 说明：备用标题字段，功能与 modalTitle 类似，默认值为“项编辑器”。

**modalWidth** (`number`)
- 默认值：`900`
- 说明：模态框宽度，单位为像素，默认 900。

**modalHeight** (`number`)
- 默认值：`600`
- 说明：模态框高度，单位为像素，默认 600。

## 技术规范
- Schema ID: https://farris-design.gitee.io/radio-group.schema.json
- 必填字段: `["id", "type"]`
- 组件类型: object