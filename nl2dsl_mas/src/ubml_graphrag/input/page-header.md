# Page Header 页头 (page-header)

页头组件用于展示标题、副标题、操作按钮及翻页控件等内容，常用于页面的头部区域。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：Page Header 的唯一标识符。

**type** (`string`)  
- 默认值：`"page-header"`  
- 说明：组件类型字符串，固定为 `"page-header"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：组件外观配置对象。  
  - **class** (`string`)：自定义 CSS 类名。  
  - **style** (`string`)：内联样式字符串。

**showIcon** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示图标。

**icon** (`string`)  
- 默认值：`"f-icon-page-title-record"`  
- 说明：图标名称（使用 Farris 图标库）。

**iconClass** (`string`)  
- 默认值：`"f-text-orna-bill"`  
- 说明：图标的自定义样式类，可用于设置颜色、背景等。

**title** (`string`)  
- 默认值：`""`  
- 说明：主标题文本。

**subTitle** (`string`)  
- 默认值：`""`  
- 说明：副标题文本。

**toolbar** (`object`)  
- 默认值：包含默认结构的对象  
- 说明：响应式工具栏配置。  
  - **appearance.class** (`string`)：默认 `"col-6"`，工具栏容器的栅格类。  
  - **id** (`string`)：工具栏唯一标识。  
  - **type** (`string`)：默认 `"response-toolbar"`，工具栏类型。  
  - **alignment** (`string`)：默认 `"right"`，按钮对齐方式。  
  - **buttons** (`array`)：默认 `[]`，按钮项数组，类型为 `ResponseToolbarItem`。

**buttonClass** (`string`)  
- 默认值：`"col-6"`  
- 说明：按钮区域的自定义样式类（如栅格宽度 `col-5`）。

**titleContentClass** (`string`)  
- 默认值：`""`  
- 说明：左侧标题区域的自定义样式类。

**contentClass** (`string`)  
- 默认值：`""`  
- 说明：中间内容区域的自定义样式类。

**downContentClass** (`string`)  
- 默认值：`""`  
- 说明：下方扩展区域的自定义样式类。

**showPagination** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示翻页图标（向前/向后）。

**prePaginationDisabled** (`boolean`)  
- 默认值：`true`  
- 说明：向前翻页按钮是否禁用。

**nextPaginationDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：向后翻页按钮是否禁用。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：整个页头组件是否可见。

**buttonsVisible** (`boolean`)  
- 默认值：`true`  
- 说明：按钮区域是否可见。

### 按钮项类型（ResponseToolbarItem）

```typescript
interface ResponseToolbarItem {
    id: string;                     // 工具栏项标识
    icon: string;                   // 图标名称
    text: boolean;                  // 是否显示文本（注：参考文档中应为 string，但 Schema 未约束）
    enable: boolean;                // 是否可用
    visible: boolean;               // 是否可见
    onClick: ($event: MouseEvent, itemId: string) => void; // 点击事件处理函数
}
```

> 注：参考文档中 `text` 字段描述为“文本”，但类型标注为 `boolean`，可能存在笔误；实际使用建议以字符串为主。

## 使用场景

- **标题**：展示页面主副标题。
- **图标**：在标题前显示业务相关图标。
- **按钮**：提供操作入口，支持响应式布局。
- **翻页**：适用于单据卡片等需前后切换的场景。
- **是否可见**：动态控制页头或按钮区域的显示状态。
- **自定义模板**：通过插槽灵活定制内容区域。

## 示例与演示

- 标题：`demos/page-header/title.vue`
- 图标：`demos/page-header/icon.vue`
- 按钮：`demos/page-header/buttons.vue`
- 翻页：`demos/page-header/pagination.vue`
- 可见性控制：`demos/page-header/visible.vue`
- 自定义模板：`demos/page-header/template.vue`

## 事件

- **click**：按钮点击时触发，回调函数接收原生鼠标事件和按钮 `id`。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/page-header.schema.json`
- 必填字段: `id`, `type`
- 组件类型: `object`