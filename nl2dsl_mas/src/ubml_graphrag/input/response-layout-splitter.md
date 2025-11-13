# 响应式布局分割器 (response-layout-splitter)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for response layout splitter editor  

**type** (`string`)  
- 默认值：`"response-layout-splitter"`  
- 必填  
- 说明：The type string of response layout splitter editor component  

**layout** (`object`)  
- 默认值：`{}`  
- 说明：定义响应式布局中各分割区域的配置数组，每个元素为一个区域对象，包含尺寸、最小尺寸、可拖拽等配置项。

## 技术规范
- Schema ID: https://farris-design.gitee.io/response-layout-splitter.schema.json
- 必填字段: `id`, `type`
- 组件类型: object