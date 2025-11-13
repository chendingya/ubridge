# 筛选条 (filter-bar)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for filter-bar

**type** (`string`)
- 默认值：`"filter-bar"`
- 必填
- 说明：The type string of filter-bar

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于自定义组件的 CSS 类名（class）和内联样式（style），以控制外观表现。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留绑定配置对象，当前未定义具体结构，通常用于数据或事件绑定扩展。

**disable** (`string`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**editable** (`boolean`)
- 默认值：`true`
- 说明：控制筛选条整体是否可编辑。若为 false，则所有字段进入只读状态（与 mode='display-only' 效果类似）。

**placeholder** (`string`)
- 默认值：`""`
- 说明：当前组件不适用此属性。Filter Bar 由多个子编辑器组成，各编辑器应独立设置 placeholder。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：设置为 true 时，筛选条内容不可更改，但允许聚焦和查看（与 disable 不同，仍保留视觉交互能力）。

**require** (`boolean`)
- 默认值：`false`
- 说明：当前组件不强制校验必填，此属性暂无实际作用。未来可用于标记‘至少选择一个筛选条件’的场景。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：控制组件在页面 Tab 键导航中的顺序。默认 -1 表示不可通过 Tab 聚焦，设为 0 或正整数可参与导航。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制筛选条是否显示。设为 false 时完全隐藏组件，不占用布局空间。

## 技术规范
- Schema ID: https://farris-design.gitee.io/filter-bar.schema.json
- 必填字段: `id`, `type`
- 组件类型: object