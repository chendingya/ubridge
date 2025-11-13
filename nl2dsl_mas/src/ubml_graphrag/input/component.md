# 组件 (component)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a component  

**type** (`string`)  
- 默认值：`"component"`  
- 必填  
- 说明：The type string of component  

**componentType** (`string`)  
- 无默认值  
- 说明：The type string of component  

**viewModel** (`string`)  
- 无默认值  
- 说明：The viewModel string of component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：(Schema 中无描述)  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：(Schema 中无描述)  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：(Schema 中无描述)  

**onInit** (`string`)  
- 默认值：`""`  
- 说明：初始化事件  

**onAfterViewInit** (`string`)  
- 默认值：`""`  
- 说明：视图初始化后事件  

## 技术规范
- Schema ID: https://farris-design.gitee.io/component.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object