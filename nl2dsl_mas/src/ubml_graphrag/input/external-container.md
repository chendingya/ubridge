# 外部容器组件 (external-container)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a external-container  

**type** (`string`)  
- 默认值：`"external-container"`  
- 必填  
- 说明：The type string of external-container  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于自定义组件的 CSS 类名和内联样式。  
- 子属性：
  - **class** (`string`)
    - 无默认值
    - 说明：(Schema 中无描述)
  - **style** (`string`)
    - 默认值：`""`
    - 说明：(Schema 中无描述)

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否显示，默认为 true。  

**url** (`string`)  
- 无默认值  
- 说明：The url that load the schema from  

**externalComponent** (`object`)  
- 默认值：`{}`  
- 必填  
- 说明：外部组件的唯一标识对象，用于指定或传递被加载组件的元数据或实例信息。

## 技术规范
- Schema ID: https://farris-design.gitee.io/external-container.schema.json
- 必填字段: `id`, `type`, `externalComponent`
- 组件类型: object