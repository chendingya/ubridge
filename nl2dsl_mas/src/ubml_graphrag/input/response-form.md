# 响应式表单 (response-form)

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
- 说明：用于自定义组件的 CSS 类名与内联样式。  
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：表单内部包含的子控件或内容项数组，用于结构化组织表单元素。默认值为空数组 []。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个表单组是否可见。默认值 true。

**labelAutoOverflow** (`boolean`)  
- 默认值：`false`  
- 说明：控制标签文字是否自动溢出隐藏（如省略号处理），适用于空间受限场景。默认为 false，即不启用自动溢出。

## 技术规范
- Schema ID: https://farris-design.gitee.io/response-form.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object