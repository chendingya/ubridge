# 列表导航组件 (list-nav)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a list-nav  

**type** (`string`)  
- 默认值：`"list-nav"`  
- 必填  
- 说明：The type string of list-nav component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于设置组件的自定义 CSS 类名和内联样式。  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：导航内容项数组，用于配置导航条目或子组件结构。

**size** (`object`)  
- 默认值：`null`  
- 说明：组件尺寸对象，width 与 height 分别控制宽高；若导航位于左侧或右侧，实际生效的是 width；若位于顶部或底部，实际生效的是 height。  
- 子属性：
  - **width** (`number`)
  - **height** (`number`)

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否可见，true 表示显示，false 表示隐藏。

## 技术规范
- Schema ID: https://farris-design.gitee.io/list-nav.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object