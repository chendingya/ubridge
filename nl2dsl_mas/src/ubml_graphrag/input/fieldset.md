# Fieldset 容器组件 (fieldset)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a fieldset  

**type** (`string`)  
- 默认值：`"fieldset"`  
- 必填  
- 说明：The type string of fieldset component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件的外观表现，包括自定义 CSS 类名和行内样式。  

  **class** (`string`)  
  - 无  
  - 说明：指定应用到组件根元素的自定义 CSS 类名，支持多个类名空格分隔。  

  **style** (`string`)  
  - 无  
  - 说明：指定应用到组件根元素的行内 CSS 样式字符串，如 "color: red; margin: 10px"。  

**title** (`string`)  
- 无  
- 说明：The title for a fieldset  

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：定义 fieldset 容器内包含的子组件或内容项数组，每个元素应符合动态组件 schema 结构。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/fieldset.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object