# Tree View 树列表组件 (tree-view)

Tree View 组件以树形式展现层级结构数据。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：The unique identifier for tree-view

**type** (`string`)  
- 默认值：`"tree-view"`  
- 必填  
- 说明：The type string of tree-view

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含 class 和 style  
  - **class** (`string`)：CSS 类名  
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定配置（具体结构由运行时决定）

**disable** (`string`)  
- 默认值：`false`  
- 说明：组件禁用状态（注意：Schema 中类型为 string，但语义上应为 boolean）

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位提示文本

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见

### 扩展属性（来自参考文档）
以下属性未在 JSON Schema 中定义，但参考文档中提及，可能通过 `binding` 或其他机制传入：

- **columns** (`Array<DataColumn>`)  
  - 默认值：`[{field:'name'}]`  
  - 说明：显示列配置

- **data** (`Object`)  
  - 默认值：`[]`  
  - 说明：绑定的树形数据

- **treeNodeIconsData** (`[Object, String]`)  
  - 默认值：`{}`  
  - 说明：节点图标数据源

- **selectable** (`Boolean`)  
  - 默认值：`false`  
  - 说明：是否支持勾选节点

- **autoCheckChildren** (`Boolean`)  
  - 默认值：`true`  
  - 说明：选中父节点时自动选中子节点

- **mergeCascadeValues** (`Boolean`)  
  - 默认值：`true`  
  - 说明：返回值是否合并级联（仅返回共有父节点）

- **showTreeNodeIcons** (`Boolean`)  
  - 默认值：`false`  
  - 说明：是否显示节点图标

- **showLines** (`Boolean`)  
  - 默认值：`false`  
  - 说明：是否显示连接线

- **newDataItem** (`Function`)  
  - 默认值：`() => { }`  
  - 说明：新增节点的数据构造函数

- **lineColor** (`String`)  
  - 默认值：`'#9399a0'`  
  - 说明：连接线颜色

- **cellHeight** (`Number`)  
  - 默认值：`28`  
  - 说明：单元格高度（px）

- **idField** (`String`)  
  - 默认值：`'id'`  
  - 说明：节点唯一标识字段名

- **displayField** (`String`)  
  - 默认值：`'name'`  
  - 说明：节点显示文本字段名

- **hierarchy** (`Object`)  
  - 默认值：`{ hasChildrenField: 'hasChildren', layerField: 'layer', parentIdField: 'parent' }`  
  - 说明：层级关系字段映射

## 使用场景

- 基本用法
- 勾选树节点
- 自动勾选节点
- 显示图标
- 显示动态图标
- 显示连接线
- 获取返回值
- 合并返回值
- 增加和删除树节点
- 选中数据变化事件

## 示例与演示

- `{demos/tree-view/basic.vue}`：基本用法
- `{demos/tree-view/selectable.vue}`：勾选树节点
- `{demos/tree-view/auto-check.vue}`：自动勾选节点
- `{demos/tree-view/show-icon.vue}`：显示图标
- `{demos/tree-view/show-dynamic-icon.vue}`：显示动态图标
- `{demos/tree-view/show-lines.vue}`：显示连接线
- `{demos/tree-view/get-selected-value.vue}`：获取返回值
- `{demos/tree-view/merge-cascade-value.vue}`：合并返回值
- `{demos/tree-view/add-remove.vue}`：增加和删除树节点
- `{demos/tree-view/on-selection-change.vue}`：选中数据变化事件

## 事件

- **selectionChange**：选中数据切换时触发

## 技术规范

- Schema ID: `https://farris-design.gitee.io/tree-view.schema.json`
- 必填字段: `["id", "type"]`
- 组件类型: `object`