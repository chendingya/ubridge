# 组件 (component)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a component  

**type** (`string`)  
- 默认值：`"component"`  
- 必填  
- 说明：The type string of component  

**componentType** (`string`)  
- 无  
- 说明：The type string of component  

**viewModel** (`string`)  
- 无  
- 说明：The viewModel string of component  

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：组件的外观定制配置，包含自定义 CSS 类名和内联样式。  

  - **class** (`string`)  
    - 无  
    - 说明：附加到组件根元素的自定义 CSS 类名，多个类名以空格分隔。  

  - **style** (`string`)  
    - 无  
    - 说明：附加到组件根元素的内联样式字符串，格式如 "color: red; font-size: 14px"。  

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：组件包含的子组件列表，每个子项为一个符合 schema 规范的组件对象。  

**visible** (`boolean`)  
- 默认值：`true`  
- 无  
- 说明：控制组件是否可见，设为 false 时组件将不渲染或隐藏。  

**onInit** (`string`)  
- 默认值：`""`  
- 无  
- 说明：初始化事件  

**onAfterViewInit** (`string`)  
- 默认值：`""`  
- 无  
- 说明：视图初始化后事件  

## 技术规范
- Schema ID: https://farris-design.gitee.io/component.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object