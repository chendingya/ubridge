# 响应式布局编辑器设置 (response-layout-editor-setting)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for response layout editor  

**type** (`string`)  
- 默认值：`"response-layout-editor-setting"`  
- 必填  
- 说明：The type string of response layout editor component  

**initialState** (`object`)  
- 默认值：`{}`  
- 说明：传入组件的初始状态对象，用于恢复或预设布局编辑器的原始数据结构。  

**height** (`number`)  
- 默认值：`0`  
- 说明：设置组件容器的高度，单位为像素，默认值为 0 表示自适应或未显式指定。  

**width** (`number`)  
- 默认值：`0`  
- 说明：设置组件容器的宽度，单位为像素，默认值为 0 表示自适应或未显式指定。  

**beforeOpen** (`function`)  
- 无默认值  
- 说明：在弹窗或编辑器打开前触发的校验函数，应返回一个符合 InitialState 类型的状态对象，可用于动态调整初始状态或阻止打开操作。

## 技术规范
- Schema ID: `https://farris-design.gitee.io/response-layout-editor-setting.schema.json`
- 必填字段: `id`, `type`
- 组件类型: `object`