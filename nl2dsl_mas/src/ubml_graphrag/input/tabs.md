# 标签页容器 (tabs)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Tabs  

**type** (`string`)  
- 默认值：`"tabs"`  
- 必填  
- 说明：The type string of Tabs component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于自定义组件的 CSS 类名和内联样式。  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：标签页内容数组，每个元素代表一个子标签页（TabPage），包含 id、title、selected、disabled 等配置。

**autoTitleWidth** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动调整标题宽度；设为 true 时标题完整显示，false 时最多显示 titleLength 个字符。

**titleWidth** (`number`)  
- 无默认值  
- 说明：指定每个标签标题的固定宽度（单位：像素），若未设置则由 autoTitleWidth 和 titleLength 共同控制宽度行为。

**titleLength** (`number`)  
- 默认值：`7`  
- 说明：当 autoTitleWidth 为 false 时，标题最多显示的字符数，默认为 7。

**fill** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用填充模式，使内容区域占满外层容器宽度，默认为 false。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个 Tabs 组件是否可见，默认为 true。

## 技术规范
- Schema ID: `https://farris-design.gitee.io/tabs.schema.json`
- 必填字段: `["id", "type", "contents"]`
- 组件类型: `object`