# Page Header 页头

页头组件用于展示标题、图标、操作按钮及翻页控件等内容，常用于页面的头部区域。支持自定义模板插槽和响应式工具栏。

---

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件唯一标识符

**type** (`string`)  
- 默认值：`"page-header"`  
- 说明：组件类型字符串

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个页头组件是否可见

**showIcon** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示左侧图标

**icon** (`string`)  
- 默认值：`"f-icon-page-title-record"`  
- 说明：图标样式名称（使用 Farris 图标库）

**iconClass** (`string`)  
- 默认值：`"f-text-orna-bill"`  
- 说明：图标的自定义 CSS 类名，可用于设置颜色、背景等样式

**title** (`string`)  
- 默认值：`""`  
- 说明：主标题文本内容

**subTitle** (`string`)  
- 默认值：`""`  
- 说明：副标题文本内容

**showPagination** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示翻页图标按钮（向前/向后）

**prePaginationDisabled** (`boolean`)  
- 默认值：`true`  
- 说明：向前翻页按钮是否禁用

**nextPaginationDisabled** (`boolean`)  
- 默认值：`false`  
- 说明：向后翻页按钮是否禁用

**buttonsVisible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示按钮区域（响应式工具栏）

### 外观配置 (appearance)

**class** (`string`)  
- 说明：组件根元素的自定义 CSS 类名

**style** (`string`)  
- 说明：组件根元素的内联样式字符串

### 按钮区域配置 (toolbar)

**toolbar.id** (`string`)  
- 说明：工具栏唯一标识

**toolbar.type** (`string`)  
- 默认值：`"response-toolbar"`  
- 说明：工具栏类型

**toolbar.alignment** (`string`)  
- 默认值：`"right"`  
- 说明：响应式工具栏按钮的对齐方式

**toolbar.buttons** (`Array<ResponseToolbarItem>`)  
- 默认值：`[]`  
- 说明：工具栏按钮项数组

**toolbar.appearance.class** (`string`)  
- 默认值：`"col-6"`  
- 说明：工具栏容器的 CSS 类名

### 自定义区域样式类

**buttonClass** (`string`)  
- 默认值：`"col-6"`  
- 说明：按钮区域（响应式工具栏）的自定义样式类，常用于设置宽度占比（如 `col-5`）

**titleContentClass** (`string`)  
- 默认值：`""`  
- 说明：左侧标题区域的自定义 CSS 类名

**contentClass** (`string`)  
- 默认值：`""`  
- 说明：中间内容区域的自定义 CSS 类名

**downContentClass** (`string`)  
- 默认值：`""`  
- 说明：下方扩展区域的自定义 CSS 类名

---

## 按钮项类型定义

```typescript
interface ResponseToolbarItem {
    /** 工具栏项标识 */
    id: string
    /** 图标 */
    icon: string
    /** 文本 */
    text: boolean
    /** 是否可用 */
    enable: boolean
    /** 是否可见 */
    visible: boolean
    /** 点击事件
     * $event: 鼠标点击事件对象
     * itemId: 当前点击的按钮标识 */
    onClick: ($event: MouseEvent, itemId: string) => void = () => {}
}
```

---

## 插槽（Slots）

组件提供以下三个自定义内容区域的插槽：

- **`titleContent`**：左侧标题区域，对应样式属性 `titleContentClass`
- **`content`**：中间内容区域，对应样式属性 `contentClass`
- **`downContent`**：下方扩展区域，对应样式属性 `downContentClass`

---

## 事件

**click**  
- 触发时机：工具栏中的按钮被点击时
- 参数：  
  - `$event`: 原生鼠标点击事件对象  
  - `itemId`: 被点击按钮的 `id` 值

---

## 使用场景

### 标题  
演示文件：`demos/page-header/title.vue`

### 图标  
演示文件：`demos/page-header/icon.vue`

### 按钮（响应式工具栏）  
演示文件：`demos/page-header/buttons.vue`  
- 支持根据屏幕尺寸自动调整显示按钮数量
- 可通过 `buttonClass` 设置按钮区样式（如 `col-5` 控制宽度）

### 翻页  
演示文件：`demos/page-header/pagination.vue`  
- 适用于卡片类单据页面的前后翻页操作
- 可分别控制前后翻页按钮的禁用状态

### 可见性控制  
演示文件：`demos/page-header/visible.vue`  
- `visible` 控制整个页头显示/隐藏
- `buttonsVisible` 单独控制按钮区域显示/隐藏

### 自定义模板  
演示文件：`demos/page-header/template.vue`  
- 通过插槽自定义标题、内容、扩展区域
- 配合 `titleContentClass` / `contentClass` / `downContentClass` 设置样式

--- 

> 💡 **提示**：  
> - 所有样式类（如 `col-6`）基于 Farris Design 的栅格系统  
> - 图标使用 Farris 内置图标库，可通过 `icon` 和 `iconClass` 灵活定制  
> - 响应式工具栏在小屏设备上会自动折叠多余按钮至下拉菜单