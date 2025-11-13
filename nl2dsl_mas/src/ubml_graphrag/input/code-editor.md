# 代码编辑器组件 (code-editor)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Code Editor  

**type** (`string`)  
- 默认值：`code-editor`  
- 必填  
- 说明：The type string of Code Editor component  

**language** (`string`)  
- 默认值：`json`  
- 说明：指定编辑器中代码的语言类型（如 'json'、'javascript'、'html' 等），用于启用对应语言的语法高亮与智能提示。  

**theme** (`string`)  
- 默认值：`vs-dark`  
- 说明：设置编辑器的主题样式，可选值包括 'vs'（浅色）、'vs-dark'（深色）等 Monaco Editor 内置主题。  

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否将编辑器设为只读模式，禁止用户修改内容。  

**monacoEditorOptions** (`object`)  
- 默认值：`{}`  
- 说明：传递给 Monaco Editor 的额外配置选项对象，用于自定义编辑器行为（如自动缩进、行号显示等）。  

**configPath** (`string`)  
- 默认值：`assets/monaco-editor.config.json`  
- 说明：Monaco Editor 资源加载配置文件的路径，用于指定编辑器所需 Web Worker 及语言包等静态资源的位置。  

**modalTitle** (`string`)  
- 默认值：`""`  
- 说明：当编辑器以模态框形式打开时，显示在模态框顶部的标题文本。  

**onSubmitModal** (`function`)  
- 默认值：`null`  
- 说明：模态框中点击“确定”或“提交”按钮时触发的回调函数，用于处理用户编辑后的内容。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/code-editor.schema.json
- 必填字段: `id`, `type`
- 组件类型: object