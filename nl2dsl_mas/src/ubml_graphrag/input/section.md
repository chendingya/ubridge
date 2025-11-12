# Section 面板（`section`）

Section 组件为开发者提供了一个具有标题的组件容器，支持收折、最大化、自定义头部与扩展区域等高级功能，适用于构建结构清晰、交互丰富的表单或布局界面。

---

## 属性说明

**`id`** (`string`)  
- 必填  
- 说明：Section 的唯一标识符。

**`type`** (`string`)  
- 默认值：`"section"`  
- 说明：组件类型字符串，固定为 `"section"`。

**`appearance`** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，用于设置组件的样式类和内联样式。
  - **`class`** (`string`)：自定义 CSS 类名。
  - **`style`** (`string`)：内联样式字符串。

**`contentClass`** (`string`)  
- 默认值：`""`  
- 说明：内容区域的自定义 CSS 类名。

**`contents`** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：Section 内容区域所包含的子组件列表（UBML 节点数组）。

**`enableAccordion`** (`string`)  
- 默认值：`""`  
- 说明：是否启用收折功能。可选值：
  - `""`：不启用收折
  - `"default"`：默认收折（点击按钮隐藏全部内容）
  - `"custom"`：自定义收折（需配合特定 CSS 类实现部分节点可见）

**`accordionMode`** (`string`)  
- 默认值：`"default"`  
- 说明：收折模式，当前仅支持 `"default"`。

**`enableMaximize`** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用最大化功能。启用后将在头部显示最大化/还原按钮。

**`expanded`** (`boolean`)  
- 默认值：`true`  
- 说明：（Schema 中定义）控制内容区域是否展开。但参考文档中使用的是 `expandStatus`，可能存在命名差异。

**`expandStatus`** (`boolean`)  
- 默认值：`true`  
- 说明：组件默认的展开状态。`true` 表示初始展开，`false` 表示初始收起。

> ⚠️ **注意**：`expanded` 与 `expandStatus` 同时存在于 Schema 中，但参考文档仅提及 `expandStatus`。建议以 `expandStatus` 为准。

**`fill`** (`boolean`)  
- 默认值：`false`  
- 说明：内容区域是否占满父容器的剩余空间。

**`headerClass`** (`string`)  
- 默认值：`""`  
- 说明：头部区域的自定义 CSS 类名。仅在使用 `header` 插槽自定义头部模板时生效。

**`size`** (`object`)  
- 默认值：`null`  
- 说明：显式设置组件尺寸。
  - **`width`** (`number`)：宽度（像素）
  - **`height`** (`number`)：高度（像素）

**`showHeader`** (`string`)  
- 默认值：`true`  
- 说明：是否显示头部区域。  
> 📝 **类型不一致**：Schema 定义为 `string`，但参考文档描述为 `boolean`，且默认值为 `true`。实际使用中应传入布尔值（如 `"true"` 或 `"false"` 字符串？），但更可能是 Schema 定义错误，**建议按 `boolean` 使用**。

**`mainTitle`** (`string`)  
- 默认值：`""`  
- 说明：面板主标题文本。

**`subTitle`** (`string`)  
- 默认值：`""`  
- 说明：面板副标题文本。

**`headerContentClass`** (`string`)  
- 默认值：`""`  
- 说明：头部中间内容区域的自定义 CSS 类名。仅在使用 `headerContent` 插槽时生效。

**`extendClass`** (`string`)  
- 默认值：`""`  
- 说明：扩展区域（位于头部与内容之间）的自定义 CSS 类名。仅在使用 `extend` 插槽时生效。

**`visible`** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。`false` 时整个 Section 将被隐藏。

**`toolbar`** (`object`)  
- 默认值：`null`  
- 说明：工具栏配置。
  - **`type`** (`string`)：固定为 `"section-toolbar"`
  - **`position`** (`string`)：工具栏位置，默认 `"inHead"`（位于头部内）
  - **`buttons`** (`array`)：工具栏按钮配置数组（参考文档未给出按钮结构，但示例中使用）

---

## 插槽（Slots）

| 插槽名           | 说明                         |
|------------------|------------------------------|
| `header`         | 自定义整个头部区域模板       |
| `headerTitle`    | 自定义头部标题部分模板       |
| `headerContent`  | 自定义头部中间内容区域模板   |
| `extend`         | 自定义头部与内容之间的扩展区域模板 |

> 💡 使用对应插槽时，可通过 `headerClass`、`headerContentClass`、`extendClass` 分别为各区域添加样式。

---

## 使用场景与演示

### 基本用法  
演示文件：`demos/section/basic.vue`

### 是否显示头部区域  
演示文件：`demos/section/show-header.vue`

### 是否可见  
演示文件：`demos/section/visible.vue`

### 收折内容区域  
- **默认收折**：隐藏全部内容  
- **自定义收折**：需满足以下条件：
  1. Section 添加样式类 `f-section-form`
  2. 内容区域外层包裹容器，并添加 `f-form-layout` 类
  3. 需在收折后仍显示的节点上添加 `f-state-visible` 类  
演示文件：`demos/section/collapse-expand.vue`

### 默认展开状态  
演示文件：`demos/section/expand-status.vue`

### 最大化功能  
演示文件：`demos/section/maximize.vue`

### 工具栏按钮  
演示文件：`demos/section/toolbar.vue`

### 填充父容器剩余空间  
演示文件：`demos/section/fill.vue`

### 自定义头部模板  
- 使用 `header` 插槽  
- 可通过 `headerClass` 添加样式  
演示文件：`demos/section/header-template.vue`

### 自定义头部标题模板  
- 使用 `headerTitle` 插槽  
演示文件：`demos/section/title-template.vue`

### 自定义头部内容区域模板  
- 使用 `headerContent` 插槽  
- 可通过 `headerContentClass` 添加样式  
演示文件：`demos/section/header-content-template.vue`

### 自定义扩展区域模板  
- 使用 `extend` 插槽  
- 可通过 `extendClass` 添加样式  
演示文件：`demos/section/extend-area-template.vue`

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/section.schema.json`
- **必填字段**: `id`, `type`, `contents`
- **组件类型**: `section`
- **默认展开**: `true`
- **默认可见**: `true`
- **收折模式**: 支持默认收折与自定义收折（需样式配合）
- **工具栏位置**: 默认 `inHead`（嵌入头部）

> 🔔 **重要提示**：  
> - `showHeader` 在 Schema 中定义为 `string`，但语义和默认值均为布尔型，**实际使用建议传入布尔值**（框架内部可能做类型转换）。  
> - `expanded` 与 `expandStatus` 功能重复，**优先使用 `expandStatus`**。  
> - 自定义收折功能依赖特定 CSS 类，务必按文档要求添加样式类以确保行为正确。