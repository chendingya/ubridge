# Tree View 树列表组件

Tree View 组件以树形式展现层级结构数据。

## 概述

`tree-view` 是 Farris Design 提供的用于展示具有层级关系数据的 UI 组件。它支持节点选择、自动勾选子节点、图标显示、连接线样式等功能，并可通过绑定数据动态渲染树结构。

---

## 属性说明

### 基础属性（来自 JSON Schema）

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符  

**type** (`string`)  
- 默认值：`"tree-view"`  
- 说明：组件类型字符串，固定为 `"tree-view"`

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置  
  - **class** (`string`)：自定义 CSS 类名  
  - **style** (`string`)：内联样式字符串  

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定对象（具体结构由业务决定）  

**disable** (`string`)  
- 默认值：`false`  
- ⚠️ 注意：Schema 中定义为 `string` 类型，但通常应为布尔值；实际使用建议传入布尔值或字符串 `'true'/'false'`  

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑  

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位文本  

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读  

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否必填  

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见  

---

### 功能属性（来自参考文档）

**columns** (`Array<DataColumn>`)  
- 默认值：`[{ field: 'name' }]`  
- 说明：定义树列表中显示的列，每列对应一个字段  

**data** (`Object[]`)  
- 默认值：`[]`  
- 说明：绑定的树形数据源，格式需符合层级结构要求  

**treeNodeIconsData** (`[Object, String]`)  
- 默认值：`{}`  
- 说明：节点图标数据集，用于静态或动态图标映射  

**selectable** (`Boolean`)  
- 默认值：`false`  
- 说明：是否启用节点勾选功能  

**autoCheckChildren** (`Boolean`)  
- 默认值：`true`  
- 说明：当父节点被选中时，是否自动选中所有子节点  

**mergeCascadeValues** (`Boolean`)  
- 默认值：`true`  
- 说明：在多选模式下，若多个子节点被选中，则返回其公共父节点而非全部子节点（级联合并）  

**showTreeNodeIcons** (`Boolean`)  
- 默认值：`false`  
- 说明：是否显示节点图标  

**showLines** (`Boolean`)  
- 默认值：`false`  
- 说明：是否显示父子节点之间的连接线  

**newDataItem** (`Function`)  
- 默认值：`() => { }`  
- 说明：新增节点时调用的工厂函数，返回新节点对象  

**lineColor** (`String`)  
- 默认值：`'#9399a0'`  
- 说明：连接线的颜色  

**cellHeight** (`Number`)  
- 默认值：`28`  
- 说明：每个树节点行的高度（单位：px）  

**idField** (`String`)  
- 默认值：`'id'`  
- 说明：数据项中作为唯一标识的字段名  

**displayField** (`String`)  
- 默认值：`'name'`  
- 说明：数据项中用于显示文本的字段名  

**hierarchy** (`Object`)  
- 默认值：
  ```js
  {
    hasChildrenField: 'hasChildren',
    layerField: 'layer',
    parentIdField: 'parent'
  }
  ```
- 说明：定义数据层级关系的字段映射  
  - `hasChildrenField`：标识是否有子节点的字段  
  - `layerField`：表示当前层级深度的字段（可选）  
  - `parentIdField`：父节点 ID 字段  

---

## 事件

**selectionChange**  
- 触发时机：用户选择/取消选择树节点时  
- 参数：无（参考文档未明确参数，实际可能包含选中节点数组等信息，需结合实现确认）  
- 示例场景：监听选中状态变化并获取当前选中值（见 `get-selected-value.vue` 和 `on-selection-change.vue`）

---

## 使用场景与演示

以下功能均有对应示例文件：

- **基本用法**  
  演示文件：`demos/tree-view/basic.vue`

- **勾选树节点**  
  演示文件：`demos/tree-view/selectable.vue`

- **自动勾选节点**（父子联动）  
  演示文件：`demos/tree-view/auto-check.vue`

- **显示图标**（静态图标集）  
  演示文件：`demos/tree-view/show-icon.vue`

- **显示动态图标**（图标来自数据字段，通过 `iconField` 指定）  
  演示文件：`demos/tree-view/show-dynamic-icon.vue`

- **显示连接线**  
  演示文件：`demos/tree-view/show-lines.vue`

- **获取返回值**  
  演示文件：`demos/tree-view/get-selected-value.vue`

- **合并返回值**（级联选择优化）  
  演示文件：`demos/tree-view/merge-cascade-value.vue`

- **动态增删节点**  
  演示文件：`demos/tree-view/add-remove.vue`

- **监听选中变化事件**  
  演示文件：`demos/tree-view/on-selection-change.vue`

---

## 插槽

暂不支持插槽定制。

---

## 技术规范摘要

- **Schema ID**: `https://farris-design.gitee.io/tree-view.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `tree-view`
- **默认可编辑**: 是 (`editable: true`)
- **默认不可见性控制**: 可通过 `visible` 属性控制显隐

> 💡 提示：实际开发中，`data` 结构需满足树形递归格式（如包含 `children` 数组），并通过 `idField`、`parentIdField` 等字段建立层级关系。