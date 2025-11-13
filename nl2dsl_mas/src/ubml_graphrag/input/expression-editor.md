# 表达式编辑器 (expression-editor)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Expression Editor  

**type** (`string`)  
- 默认值：`"expression-editor"`  
- 必填  
- 说明：The type string of Expression Editor component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：(Schema 中无描述)  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**beforeOpen** (`object`)  
- 默认值：`null`  
- 说明：(Schema 中无描述)  

**modelValue** (`string`)  
- 默认值：`""`  
- 说明：The value of Expression Editor  

**variables** (`array`)  
- 默认值：`[]`  
- 说明：The variables of Expression Editor  

**entities** (`array`)  
- 默认值：`[]`  
- 说明：The entities of Expression Editor  

**onSubmitModal** (`function`)  
- 默认值：`null`  
- 说明：The event of Expression Editor  

**onExpressionChanged** (`function`)  
- 默认值：`null`  
- 说明：The event of Expression Editor  

**esprimaPath** (`string`)  
- 默认值：`"assets/esprima-config.json"`  
- 说明：The path of esprima  

**singleExpand** (`boolean`)  
- 默认值：`true`  
- 说明：The singleExpand of Expression Editor  

**showMessage** (`boolean`)  
- 默认值：`false`  
- 说明：The showMessage of Expression Editor  

**dialogTitle** (`string`)  
- 默认值：`"表达式编辑器"`  
- 说明：The dialogTitle of Expression Editor  

**dialogWidth** (`string`)  
- 默认值：`975`  
- 说明：The dialogWidth of Expression Editor  

**dialogHeight** (`string`)  
- 默认值：`600`  
- 说明：The dialogHeight of Expression Editor  

**beforeSubmit** (`function`)  
- 默认值：`null`  
- 说明：The beforeSubmit of Expression Editor  

**showMessageType** (`boolean`)  
- 默认值：`false`  
- 说明：The showMessageType of Expression Editor  

## 技术规范
- Schema ID: https://farris-design.gitee.io/expression-editor.schema.json
- 必填字段: `id`, `type`
- 组件类型: object