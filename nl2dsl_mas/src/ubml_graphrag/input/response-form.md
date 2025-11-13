# 响应表单 (response-form)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a form group  

**type** (`string`)  
- 默认值：`"response-form"`  
- 必填  
- 说明：The type string of form group component  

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

**labelAutoOverflow** (`boolean`)  
- 默认值：`false`  
- 说明：(Schema 中无描述)  

## 技术规范
- Schema ID: https://farris-design.gitee.io/response-form.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object