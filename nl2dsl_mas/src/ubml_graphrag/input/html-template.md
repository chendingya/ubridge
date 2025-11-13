# HTML 模板组件 (html-template)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a html-template  

**type** (`string`)  
- 默认值：`"html-template"`  
- 必填  
- 说明：The type string of html-template  

**html** (`string`)  
- 默认值：`""`  
- 说明：用于指定组件渲染的原始 HTML 字符串模板。若同时提供 `renderFunction`，优先使用函数渲染；仅当无函数时才渲染此 HTML 字符串。  

**renderFunction** (`function`)  
- 默认值：`null`  
- 说明：用于指定自定义的 Vue 渲染函数，支持动态生成组件内容。该函数接收标准渲染上下文参数，返回 VNode 结构；若未提供，则退化为渲染 `html` 字符串内容。

## 技术规范
- Schema ID: https://farris-design.gitee.io/html-template.schema.json
- 必填字段: `id`, `type`
- 组件类型: object