# 标签页容器 (tab-page)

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
- 说明：(Schema 中无描述)  

**title** (`string`)  
- 默认值：`"标题"`  
- 说明：(Schema 中无描述)  

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：(Schema 中无描述)  

**removeable** (`boolean`)  
- 默认值：`false`  
- 说明：(Schema 中无描述)  

**show** (`boolean`)  
- 默认值：`true`  
- 说明：(Schema 中无描述)  

**toolbar** (`object`)  
- 说明：(Schema 中无描述)  

**tabWidth** (`number`)  
- 说明：(Schema 中无描述)  

**toolbarPosition** (`string`)  
- 默认值：`"inHead"`  
- 说明：(Schema 中无描述)  

**customTitleClass** (`string`)  
- 默认值：`""`  
- 说明：(Schema 中无描述)  

**onTabChange** (`string`)  
- 默认值：`"切换标签页事件"`  
- 说明：(Schema 中无描述)  

**onTabRemove** (`string`)  
- 默认值：`"移除标签页事件"`  
- 说明：(Schema 中无描述)  

## 技术规范
- Schema ID: `https://farris-design.gitee.io/tab-page.schema.json`
- 必填字段: `id`, `type`, `contents`
- 组件类型: `object`