# Section 面板 (section)

Section 组件为开发者提供了一个具有标题的组件容器，支持收折、最大化、自定义头部与扩展区域等功能。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：Section 的唯一标识符。

**type** (`string`)  
- 默认值：`"section"`  
- 说明：组件类型字符串，固定为 `"section"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：组件外观配置对象。  
  - **class** (`string`)：自定义 CSS 类名。  
  - **style** (`string`)：内联样式字符串。

**contentClass** (`string`)  
- 默认值：`""`  
- 说明：内容区域的自定义 CSS 类名。

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：Section 内容区域包含的子组件列表。

**enableAccordion** (`string`)  
- 默认值：`""`  
- 说明：是否启用收折功能。  
  - 可选值：`""`（不启用） | `"default"`（默认收折） | `"custom"`（自定义收折）

**accordionMode** (`string`)  
- 默认值：`"default"`  
- 说明：收折模式，通常与 `enableAccordion` 配合使用。

**enableMaximize** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用最大化功能。

**expanded** (`boolean`)  
- 默认值：`true`  
- 说明：内容区域当前是否展开（运行时状态）。

**expandStatus** (`boolean`)  
- 默认值：`true`  
- 说明：组件默认的展开状态（初始化时使用）。

**fill** (`boolean`)  
- 默认值：`false`  
- 说明：内容区域是否占满父容器的剩余空间。

**headerClass** (`string`)  
- 默认值：`""`  
- 说明：头部区域的自定义 CSS 类名，仅在使用 `header` 插槽时生效。

**size** (`object`)  
- 默认值：`null`  
- 说明：组件尺寸配置。  
  - **width** (`number`)：宽度（像素）。  
  - **height** (`number`)：高度（像素）。

**showHeader** (`string`)  
- 默认值：`true`  
- 说明：是否显示头部区域。注意：Schema 中类型为 `string`，但参考文档描述为布尔语义，实际使用建议以布尔值 `"true"` / `"false"` 字符串形式传入。

**mainTitle** (`string`)  
- 默认值：`""`  
- 说明：面板主标题。

**subTitle** (`string`)  
- 默认值：`""`  
- 说明：面板副标题。

**headerContentClass** (`string`)  
- 默认值：`""`  
- 说明：头部中间内容区域的自定义 CSS 类名，配合 `headerContent` 插槽使用。

**extendClass** (`string`)  
- 默认值：`""`  
- 说明：扩展区域（头部与内容之间）的自定义 CSS 类名，配合 `extend` 插槽使用。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。

**toolbar** (`object`)  
- 默认值：`null`  
- 说明：工具栏配置。  
  - **type** (`string`)：默认为 `"section-toolbar"`。  
  - **position** (`string`)：工具栏位置，默认 `"inHead"`（头部内）。  
  - **buttons** (`array`)：工具栏按钮配置数组，默认为空。

## 使用场景

- 基本用法
- 是否显示头部区域
- 是否可见
- 收折内容区域（默认收折 / 自定义收折）
- 默认展开状态
- 最大化
- 按钮（工具栏）
- 填充（内容区域占满父容器）
- 自定义头部模板
- 自定义头部标题模板
- 自定义头部内容区域模板
- 自定义扩展区域模板

## 示例与演示

- `{demos/section/basic.vue}`：基本用法
- `{demos/section/show-header.vue}`：控制头部显示
- `{demos/section/visible.vue}`：控制组件可见性
- `{demos/section/collapse-expand.vue}`：收折内容区域（含自定义收折样式要求）
- `{demos/section/expand-status.vue}`：设置默认展开状态
- `{demos/section/maximize.vue}`：启用最大化功能
- `{demos/section/toolbar.vue}`：配置工具栏按钮
- `{demos/section/fill.vue}`：启用填充模式
- `{demos/section/header-template.vue}`：自定义整个头部（使用 `header` 插槽 + `headerClass`）
- `{demos/section/title-template.vue}`：自定义标题（使用 `headerTitle` 插槽）
- `{demos/section/header-content-template.vue}`：自定义头部中间内容（使用 `headerContent` 插槽 + `headerContentClass`）
- `{demos/section/extend-area-template.vue}`：自定义扩展区域（使用 `extend` 插槽 + `extendClass`）

> **自定义收折实现要求**：  
> 若使用 `enableAccordion="custom"`，需满足以下条件：  
> 1. 为 Section 添加自定义样式类 `f-section-form`；  
> 2. 内容区域外层容器需包含 `f-form-layout` 类；  
> 3. 收折后仍需显示的节点需添加 `f-state-visible` 类。

## 插槽

- **header**：替换整个头部区域。
- **headerTitle**：替换头部标题部分。
- **headerContent**：替换头部中间内容区域。
- **extend**：自定义头部与内容之间的扩展区域。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/section.schema.json`
- 必填字段: `id`, `type`, `contents`
- 组件类型: `object`