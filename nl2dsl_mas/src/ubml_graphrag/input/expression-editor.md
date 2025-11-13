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
- 说明：用于自定义组件的 CSS 类名（class）和内联样式（style），以控制外观表现。  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**beforeOpen** (`object`)  
- 默认值：`null`  
- 说明：模态框打开前触发的回调函数，可用于异步数据准备或权限校验，返回 false 可阻止弹窗打开。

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
- 说明：用户在模态框中点击“提交”时触发的回调函数，参数为当前表达式值，可用于校验或保存。

**onExpressionChanged** (`function`)  
- 默认值：`null`  
- 说明：表达式内容发生变化时触发的回调函数，参数为最新表达式字符串，适用于实时预览或联动更新。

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
- 说明：表达式编辑器弹窗的标题，默认为“表达式编辑器”，支持自定义本地化文本。

**dialogWidth** (`string`)  
- 默认值：`975`  
- 说明：表达式编辑器弹窗的宽度，单位为像素或 CSS 长度值（如 '975px' 或 '80%'），默认 975。

**dialogHeight** (`string`)  
- 默认值：`600`  
- 说明：表达式编辑器弹窗的高度，单位为像素或 CSS 长度值（如 '600px'），默认 600。

**beforeSubmit** (`function`)  
- 默认值：`null`  
- 说明：在表达式提交前触发的钩子函数，可进行最终校验，返回 false 将阻止提交。

**showMessageType** (`boolean`)  
- 默认值：`false`  
- 说明：The showMessageType of Expression Editor  

## 技术规范
- Schema ID: https://farris-design.gitee.io/expression-editor.schema.json
- 必填字段: `id`, `type`
- 组件类型: object