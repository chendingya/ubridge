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
- 无  
- 说明：(Schema 中无描述)  

  **class** (`string`)  
  - 无  
  - 说明：(Schema 中无描述)  

  **style** (`string`)  
  - 无  
  - 说明：(Schema 中无描述)  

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
- 说明：点击事件  

## 技术规范
- Schema ID: https://farris-design.gitee.io/section-toolbar-item.schema.json
- 必填字段: `id`, `type`, `text`
- 组件类型: object