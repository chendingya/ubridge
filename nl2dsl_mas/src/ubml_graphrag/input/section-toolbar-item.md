# 区段工具栏项 (section-toolbar-item)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Response Toolbar  

**type** (`string`)  
- 默认值：`"section-toolbar-item"`  
- 必填  
- 说明：The type string of Response Toolbar  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于自定义组件外观，包含 CSS 类名和行内样式配置。  

  **class** (`string`)  
  - 无  
  - 说明：附加到组件根元素的自定义 CSS 类名，用于扩展或覆盖默认样式。  

  **style** (`string`)  
  - 无  
  - 说明：附加到组件根元素的行内样式字符串（如 "color: red; margin: 10px"），优先级高于 class。  

**text** (`string`)  
- 默认值：`"按钮"`  
- 必填  
- 说明：按钮  

**icon** (`string`)  
- 默认值：`""`  
- 无  
- 说明：图标  

**disabled** (`boolean`)  
- 默认值：`false`  
- 无  
- 说明：禁用  

**onClick** (`string`)  
- 默认值：`""`  
- 无  
- 说明：点击时触发的事件处理函数名称或表达式，通常绑定至父组件方法。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/section-toolbar-item.schema.json
- 必填字段: `id`, `type`, `text`
- 组件类型: object