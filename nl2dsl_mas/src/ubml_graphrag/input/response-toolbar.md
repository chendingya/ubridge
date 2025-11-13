# 响应式工具条 (response-toolbar)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a Response Toolbar  

**type** (`string`)  
- 默认值：`"response-toolbar"`  
- 必填  
- 说明：The type string of Response Toolbar  

**appearance** (`object`)  
- 默认值：无  
- 说明：用于配置组件的自定义样式类名，通过 class 属性传入 CSS 类名字符串以实现样式覆盖或扩展。  
- 子属性：
  - **class** (`string`)
    - 默认值：`""`
    - 说明：(Schema 中无描述)

**alignment** (`string`)  
- 默认值：`"right"`  
- 说明：The alignment of Response Toolbar Button.  

**buttons** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：工具条内包含的按钮项数组，每一项需符合 ResponseToolbarItem 接口，包含 id、text、icon、onClick 等关键属性。  

**buttonSize** (`string`)  
- 默认值：`""`  
- 说明：(Schema 中无描述)  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制工具条整体是否可见，默认为 true（可见）。设置为 false 时将完全隐藏组件。

## 技术规范
- Schema ID: https://farris-design.gitee.io/response-toolbar.schema.json
- 必填字段: `id`, `type`, `buttons`
- 组件类型: object