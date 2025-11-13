# 菜单选择器 (menu-lookup)

## 属性说明

**type** (`string`)  
- 默认值：`"menu-lookup"`  
- 说明：The type string of menu-lookup  

**targetType** (`string`)  
- 默认值：`"menu"`  
- 说明：指定选择目标类型，可选值为 "menu"（菜单）或 "app"（应用），默认为 "menu"。  
- 可选值：`menu` | `app`

**fetchNodeApi** (`function`)  
- 必填  
- 说明：用于获取菜单树或应用树数据的接口函数或 URL 字符串，必填项。

## 技术规范
- Schema ID: https://farris-design.gitee.io/menu-lookup.schema.json
- 必填字段: `type`, `fetchNodeApi`
- 组件类型: object