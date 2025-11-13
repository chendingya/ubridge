# 树形视图组件 (tree-view)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for tree-view

**type** (`string`)
- 默认值：`"tree-view"`
- 必填
- 说明：The type string of tree-view

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名（class）和内联样式（style），以便进行视觉定制。
- 子属性：
  - **class** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)
  - **style** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留数据绑定配置对象，当前版本暂未启用具体绑定逻辑，保持默认空对象即可。

**disable** (`string`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**editable** (`boolean`)
- 默认值：`true`
- 说明：是否允许对树节点内容进行编辑。开启后可通过双击或特定操作修改节点文本。

**placeholder** (`string`)
- 默认值：`""`
- 说明：当树视图无数据时显示的占位提示文本。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设为 true 时，禁止用户修改节点内容或选中状态，但允许浏览。

**require** (`boolean`)
- 默认值：`false`
- 说明：标记该树视图是否为必填项，在表单验证场景下使用。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：控制组件在页面 Tab 键导航中的顺序，-1 表示不可通过 Tab 聚焦。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件是否可见。设为 false 时，组件从界面隐藏但仍存在于 DOM 中。

## 技术规范
- Schema ID: https://farris-design.gitee.io/tree-view.schema.json
- 必填字段: `id`, `type`
- 组件类型: object