# Section 组件 (section)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Section

**type** (`string`)
- 默认值：`"section"`
- 必填
- 说明：The type string of Section component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义样式类名（class）和内联样式（style），支持动态主题或布局微调。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**contentClass** (`string`)
- 默认值：`""`
- 说明：为内容区域设置自定义 CSS 类名，用于定制内容区样式。

**contents** (`array`)
- 默认值：`[]`
- 必填
- 说明：内容区域包含的子组件或元素数组，支持动态渲染。

**enableAccordion** (`string`)
- 默认值：`""`
- 说明：是否启用收折功能。支持值：空字符串（不启用）、"default"（默认收折）、"custom"（自定义收折，需配合特定样式类）。

**accordionMode** (`string`)
- 默认值：`"default"`
- 说明：已废弃或冗余字段，实际收折行为由 enableAccordion 控制。建议移除或标记为 deprecated。

**enableMaximize** (`boolean`)
- 默认值：`false`
- 说明：是否启用最大化功能，点击按钮可将面板扩展至全屏或父容器最大区域。

**expanded** (`boolean`)
- 默认值：`true`
- 说明：已废弃字段，功能与 expandStatus 重复。expandStatus 为当前有效控制项。

**fill** (`boolean`)
- 默认值：`false`
- 说明：内容区域是否自动填充父容器剩余空间。设为 true 时，高度将拉伸以占满可用空间。

**headerClass** (`string`)
- 默认值：`""`
- 说明：为头部区域添加自定义 CSS 类名，仅在使用 header 插槽自定义头部模板时生效。

**size** (`object`)
- 默认值：`null`
- 说明：设置组件的固定宽度与高度（数值，单位为 px）。若未设置，则按内容或父容器自动适应。
- 子属性：
  - **width** (`number`)
  - **height** (`number`)

**showHeader** (`string`)
- 默认值：`true`
- 说明：是否显示头部区域（含标题、副标题、工具栏等）。设为 false 将完全隐藏头部。

**mainTitle** (`string`)
- 默认值：`""`
- 说明：面板主标题文本，显示在头部区域左侧。

**subTitle** (`string`)
- 默认值：`""`
- 说明：面板副标题文本，通常显示在主标题下方或右侧，用于辅助说明。

**headerContentClass** (`string`)
- 默认值：`""`
- 说明：为头部中间内容区域添加自定义 CSS 类名，仅在使用 headerContent 插槽时生效。

**extendClass** (`string`)
- 默认值：`""`
- 说明：为头部与内容区之间的扩展区域添加自定义 CSS 类名，仅在使用 extend 插槽时生效。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制组件整体是否可见。设为 false 时组件将从 DOM 中隐藏（display: none）。

**expandStatus** (`boolean`)
- 默认值：`true`
- 说明：组件初始化时的展开状态。true 表示内容区展开，false 表示收起。

**toolbar** (`object`)
- 默认值：`null`
- 说明：配置工具栏对象，包含类型（固定为 "section-toolbar"）、位置（如 "inHead"）及按钮数组。用于在头部或内容区插入操作按钮组。
- 子属性：
  - **type** (`string`)  
    默认值：`"section-toolbar"`
  - **position** (`string`)  
    默认值：`"inHead"`
  - **buttons** (`array`)  
    默认值：`[]`

## 技术规范
- Schema ID: https://farris-design.gitee.io/section.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object