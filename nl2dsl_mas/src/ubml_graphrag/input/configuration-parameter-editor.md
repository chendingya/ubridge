# 配置参数编辑器 (configuration-parameter-editor)

## 属性说明

**type** (`string`)  
- 默认值：`"configuration-parameter-editor"`  
- 说明：The type string of configuration-parameter-editor  

**parameterDescriptors** (`array`)  
- 默认值：`[]`  
- 说明：定义需要配置的参数列表，每个参数通常包含名称、类型、默认值、校验规则等元信息。  

**formContextData** (`object`)  
- 默认值：`{}`  
- 说明：提供表单上下文数据，用于参数配置过程中的动态计算或条件渲染（如依赖其他字段的值）。  

**beforeOpen** (`function`)  
- 默认值：`null`  
- 说明：在配置对话框打开前执行的回调函数，可用于预加载数据、校验权限或修改参数描述符。  

## 技术规范
- Schema ID: `https://farris-design.gitee.io/configuration-parameter-editor.schema.json`
- 必填字段: 无
- 组件类型: object