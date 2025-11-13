# 查询方案配置 (query-solution-config)

## 属性说明

**fieldsConfig** (`array`)  
- 默认值：无  
- 说明：所有字段（树结构）  

**flatAllFields** (`array`)  
- 默认值：无  
- 说明：所有字段（扁平化）  

**designViewModel** (`object`)  
- 默认值：无  
- 说明：提供设计时视图模型的操作工具集，用于支持字段绑定与状态管理。  

**pageSchema** (`object`)  
- 默认值：无  
- 说明：(Schema 中无描述)  

**metadataService** (`object`)  
- 默认值：无  
- 说明：提供元数据服务接口，用于获取或操作字段的元信息（如类型、约束、显示名等）。  

**viewModelId** (`array`)  
- 默认值：无  
- 说明：指定当前绑定的视图模型唯一标识符，用于关联数据上下文。（注：schema 定义为 array，但 props 为 string，建议核查一致性）  

**eventEditor** (`object`)  
- 默认值：无  
- 说明：提供事件编辑器工具集，用于配置字段交互事件（如点击、变更等）。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/query-solution-config.schema.json
- 必填字段: []
- 组件类型: object