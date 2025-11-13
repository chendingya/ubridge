# 响应式表单布局设置 (response-form-layout-setting)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Input Group  

**type** (`string`)  
- 默认值：`"response-form-layout-setting"`  
- 必填  
- 说明：The type string of Input Group component  

**initialState** (`object`)  
- 默认值：无  
- 说明：定义表单在不同屏幕断点（SM/MD/LG/EL）下的默认列宽配置，控制响应式布局行为。该对象结构需符合 FormUnifiedColumnLayout 类型定义，若未显式传入，则自动应用默认栅格配置（如：{ uniqueColClassInSM: 12, uniqueColClassInMD: 6, uniqueColClassInLG: 3, uniqueColClassInEL: 2 }）。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/grid-field-editor.schema.json
- 必填字段: `id`, `type`
- 组件类型: object