# Tab 工具栏项 (tab-toolbar-item)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Response Toolbar  

**type** (`string`)  
- 默认值：`tab-toolbar-item`  
- 必填  
- 说明：The type string of Response Toolbar  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于自定义组件外观的样式配置对象，目前支持通过 class 属性传入自定义 CSS 类名。  

  - **class** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)  

**text** (`string`)  
- 默认值：`按钮`  
- 必填  
- 说明：按钮显示的文本内容，默认值为“按钮”，用于在工具栏中标识该操作项。  

**icon** (`string`)  
- 默认值：`""`  
- 说明：按钮左侧显示的图标类名（如 Iconfont 或 SVG 图标类），留空则不显示图标。  

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用该工具栏项，设为 true 时不可点击且通常呈现灰色样式。  

**onClick** (`string`)  
- 默认值：`""`  
- 说明：点击该工具栏项时触发的事件回调函数名或表达式，通常绑定业务逻辑方法。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/tab-toolbar-item.schema.json
- 必填字段: id, type, text
- 组件类型: object