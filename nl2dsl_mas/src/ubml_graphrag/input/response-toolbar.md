# Response Toolbar 响应式工具条 (`response-toolbar`)

Response Toolbar 是一个可以根据屏幕尺寸自定义调整显示按钮个数的工具条组件。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：响应式工具条的唯一标识符。

**type** (`string`)  
- 默认值：`"response-toolbar"`  
- 说明：组件类型字符串，固定为 `"response-toolbar"`。

**appearance.class** (`string`)  
- 默认值：`""`  
- 说明：工具条的自定义 CSS 类名，用于扩展样式。

**alignment** (`string`)  
- 默认值：`"right"`  
- 说明：工具条内按钮的对齐方式。  
- 可选值：`"left"` | `"right"` | `"center"`

**buttons** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：工具条中包含的按钮项列表。每个按钮项需符合 `ResponseToolbarItem` 接口定义：
  - **id** (`string`)：按钮唯一标识。
  - **icon** (`string`)：按钮图标（可选）。
  - **text** (`string`)：按钮文本（可选）。
  - **enable** (`boolean`)：按钮是否启用（默认 `true`）。
  - **visible** (`boolean`)：按钮是否可见（默认 `true`）。
  - **onClick** (`function`)：点击事件回调，接收原生 `MouseEvent` 和 `itemId`。
  - **tipsEnable** (`boolean`, 可选)：是否启用提示。
  - **tipsText** (`string`, 可选)：提示文本内容。

**buttonSize** (`string`)  
- 默认值：`""`  
- 说明：按钮尺寸（具体支持值由底层 UI 框架决定，Schema 中未枚举）。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个工具条是否可见。

## 使用场景

- **基本用法**：展示一组响应式按钮。
- **显示图标**：按钮仅显示图标或图文结合。
- **显示提示**：为按钮添加悬停提示（tooltip）。
- **动态可见性**：通过 `visible` 控制工具条整体显隐。
- **对齐方式调整**：支持左、中、右对齐。
- **自定义样式**：通过 `appearance.class` 注入自定义 CSS 类。

## 示例与演示

- `{demos/response-toolbar/basic.vue}`：基础用法
- `{demos/response-toolbar/useicon.vue}`：显示图标
- `{demos/response-toolbar/tips.vue}`：显示提示
- `{demos/response-toolbar/visible.vue}`：控制可见性
- `{demos/response-toolbar/alignment.vue}`：设置对齐方式
- `{demos/response-toolbar/custom-class.vue}`：自定义样式类

## 事件

- **onClick**：当用户点击任一按钮时触发，回调函数接收原生鼠标事件和按钮 `id`。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/response-toolbar.schema.json`
- 必填字段: `id`, `type`, `buttons`
- 组件类型: `object`