# 事件编辑器 (events-editor)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for events-editor  

**type** (`events`)  
- 默认值：`events-editor`  
- 必填  
- 说明：The type events of events-editor  

**initialData** (`object`)  
- 默认值：`{}`  
- 说明：用于初始化事件编辑器的数据对象，类型为 InternalCommand，包含预设的命令或事件结构；默认值为空对象（实际由模块提供初始结构）。该数据将作为编辑器启动时的初始状态。

## 技术规范
- Schema ID: https://farris-design.gitee.io/events-editor.schema.json
- 必填字段: id, type
- 组件类型: object