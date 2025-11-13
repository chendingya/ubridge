# 标签页组件 (tab-page)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for a tab-page Item  

**type** (`string`)  
- 默认值：`"tab-page"`  
- 必填  
- 说明：The type string of tab-page Item component  

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：标签页所包含的内容项数组，每一项通常对应一个子组件或内容块。  

**title** (`string`)  
- 默认值：`"标题"`  
- 说明：标签页显示的标题文字，默认为“标题”。  

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用该标签页，禁用后用户无法点击切换。  

**removeable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许用户移除此标签页，通常配合关闭按钮使用。  

**show** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该标签页，隐藏后不参与渲染也不占用布局空间。  

**toolbar** (`object`)  
- 无默认值  
- 说明：标签页关联的工具栏配置对象，用于在标签头或内容区附加操作按钮组。  

**tabWidth** (`number`)  
- 无默认值  
- 说明：单个标签页的宽度（单位：像素），用于控制标签头区域的布局尺寸。  

**toolbarPosition** (`string`)  
- 默认值：`"inHead"`  
- 说明：工具栏的位置，可选值如 'inHead'（默认）表示置于标签头内。  

**customTitleClass** (`string`)  
- 默认值：`""`  
- 说明：自定义标题区域的 CSS 类名，用于覆盖或扩展默认样式。  

**onTabChange** (`string`)  
- 默认值：`"切换标签页事件"`  
- 说明：标签页切换时触发的事件回调函数名称或表达式。  

**onTabRemove** (`string`)  
- 默认值：`"移除标签页事件"`  
- 说明：标签页被移除时触发的事件回调函数名称或表达式。  

## 技术规范
- Schema ID: `https://farris-design.gitee.io/tab-page.schema.json`
- 必填字段: `id`, `type`, `contents`
- 组件类型: `object`