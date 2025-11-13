# 外部容器组件 (external-container)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a external-container  

**type** (`string`)  
- 默认值：`external-container`  
- 必填  
- 说明：The type string of external-container  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：(Schema 中无描述)  
- 子属性：
  - **class** (`string`)
    - 说明：(Schema 中无描述)
  - **style** (`string`)
    - 默认值：`""`
    - 说明：(Schema 中无描述)

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：(Schema 中无描述)  

**url** (`string`)  
- 无默认值  
- 说明：The url that load the schema from  

**externalComponent** (`ojbect`)  
- 默认值：`{}`  
- 必填  
- 说明：The unique identifier for component  

## 技术规范
- Schema ID: https://farris-design.gitee.io/external-container.schema.json
- 必填字段: `id`, `type`, `externalComponent`
- 组件类型: object