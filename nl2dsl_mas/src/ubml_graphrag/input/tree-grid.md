# Tree Grid 树列表组件

Tree Grid 组件以树形结构展现层级数据，支持展开/折叠、选择、编辑、分页、排序、筛选等丰富功能，适用于需要展示具有父子关系的数据场景。

---

## 属性说明

### 基础属性

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"tree-grid"`  
- 说明：组件类型字符串

**columns** (`array`)  
- 必填  
- 默认值：`[]`  
- 说明：列定义数组，同 Data Grid 组件的 columns 属性

**dataSource** (`string`)  
- 默认值：`""`  
- 说明：绑定的数据源路径（通常用于绑定 ViewModel 中的数据）

**identifyField** (`string`)  
- 说明：标识字段名，默认为 `'id'`。用于识别每行数据的唯一性

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个组件

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用编辑功能

---

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

---

### 尺寸与布局

**fit** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动适应容器高度（显示滚动条）

**size** (`object`)  
- 默认值：`null`  
- 包含：
  - `width` (`number`)：宽度
  - `height` (`number`)：高度

**visualization.autoHeight** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动调整高度

**visualization.maxHeight** (`number`)  
- 默认值：`300`  
- 说明：最大高度（px）

**visualization.emptyDataHeight** (`number`)  
- 默认值：`36`  
- 说明：空数据时占位高度

**row.height** (`number`)  
- 默认值：`30`  
- 说明：行高

**footer.footerHeight** (`number`)  
- 默认值：`29`  
- 说明：页脚高度

---

### 样式控制

**showStripe** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示斑马纹（条纹）

**showBorder** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示边框

**visualization.striped** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用条纹样式（与 `showStripe` 功能一致）

**visualization.showBorder** (`boolean`)  
- 默认值：`false`  
- 说明：可视化区域是否显示边框（与顶层 `showBorder` 重复，建议统一使用顶层）

**showTreeNodeIcons** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示树节点图标（折叠/展开/叶子图标）

**showSetting** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示右上角“配置”按钮（列设置等）

**header.wrapHeadings** (`boolean`)  
- 默认值：`false`  
- 说明：表头文字是否换行

**row.wrapContent** (`boolean`)  
- 默认值：`false`  
- 说明：单元格内容是否换行

**row.showHovering** (`boolean`)  
- 默认值：`true`  
- 说明：悬停行是否高亮

---

### 行号 (rowNumber)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用行号列

**heading** (`string`)  
- 默认值：`"序号"`  
- 说明：行号列标题

**width** (`number`)  
- 默认值：`36`  
- 说明：行号列宽度

**onClickRow** (`string`)  
- 默认值：`""`  
- 说明：点击行号时触发的命令（绑定方法名）

**onDoubleClickRow** (`string`)  
- 默认值：`""`  
- 说明：双击行号时触发的命令

---

### 选择 (selection)

**enable** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用选择功能

**enableSelectRow** (`boolean`)  
- 默认值：`true`  
- 说明：允许选中行

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选

**showCheckbox** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示复选框

**showCheckAll** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示全选复选框

**showSelection** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示选择区域（通常配合复选框使用）

**checkOnSelect** (`boolean`)  
- 默认值：`false`  
- 说明：选中行时是否自动勾选复选框

**selectOnCheck** (`boolean`)  
- 默认值：`false`  
- 说明：勾选复选框时是否自动选中行

**keepSelectingOnClick** (`boolean`)  
- 默认值：`true`  
- 说明：点击已选行是否保持选中状态

**keepSelectingOnPaging** (`boolean`)  
- 默认值：`true`  
- 说明：翻页时是否保持已选项

**clearSelectionOnEmpty** (`boolean`)  
- 默认值：`true`  
- 说明：无数据时是否清空选择

**focusSelection** (`string`)  
- 默认值：`"current"`  
- 可选值：`"current"` | `"all"`  
- 说明：聚焦范围（当前页 or 所有数据）

**selectionMode** (`string`)  
- 默认值：`"default"`  
- 说明：选择模式（具体值需参考实现）

**onBeforeSelect** / **onBeforeUnSelect** / **onBeforeUnCheck** (`string`)  
- 默认值：`""`  
- 说明：选择/取消选择前的回调命令

**onChecked** / **onUnChecked** / **onCheckAll** / **onUnCheckAll** (`string`)  
- 默认值：`""`  
- 说明：复选框状态变化事件

**onSelectionChange** (`string`)  
- 默认值：`""`  
- 说明：行切换事件（与顶层 `onSelectionChange` 重复）

> ⚠️ 注意：顶层 `onSelectionChange` 与 `selection.onSelectionChange` 功能重复，建议统一使用顶层属性。

---

### 编辑 (edit)

**mode** (`string`)  
- 默认值：`"cell"`  
- 可选值：`"cell"` | `"row"` | `"card"`  
- 说明：编辑模式

**selectOnEditing** (`boolean`)  
- 默认值：`false`  
- 说明：编辑时是否自动选中行

**onAppendRow** (`string`)  
- 默认值：`""`  
- 说明：新增行时触发的命令

**onBeforeEdit** (`string`)  
- 默认值：`""`  
- 说明：开始编辑前的回调命令

---

### 单元格 (cell)

**highlightFocusingCell** (`boolean`)  
- 默认值：`false`  
- 说明：是否高亮聚焦单元格

**mergeCell** (`boolean`)  
- 默认值：`false`  
- 说明：是否合并单元格（需配合列配置）

**showEditableIcon** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示可编辑图标

---

### 列 (column)

**fitColumns** (`boolean`)  
- 默认值：`false`  
- 说明：是否自适应列宽

**fitMode** (`string`)  
- 默认值：`"average"`  
- 说明：自适应模式（如平均分配）

**reorderColumn** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许拖拽列重排序

**resizeColumn** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许调整列宽

**resizeColumnOnDoubleClick** (`boolean`)  
- 默认值：`true`  
- 说明：是否支持双击自动调整列宽

**groups** (`array`)  
- 默认值：`[]`  
- 说明：列分组配置

---

### 命令列 (command)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用命令列（操作列）

**commands** (`array`)  
- 默认值：`[]`  
- 说明：自定义命令按钮配置

**commandColumnWidth** (`number`)  
- 默认值：`120`  
- 说明：命令列宽度

**onClickDeleteCommand** / **onClickEditCommand** (`string`)  
- 默认值：`""`  
- 说明：点击删除/编辑按钮时触发的命令

---

### 分页 (pagination)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用分页

**mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`"server"` | `"client"`  
- 说明：分页模式

**index** (`number`)  
- 默认值：`1`  
- 说明：当前页码

**size** (`number`)  
- 默认值：`20`  
- 说明：每页条数

**sizeLimits** (`array`)  
- 默认值：`[10, 20, 30, 50, 100]`  
- 说明：每页条数选项

**showIndex** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示页码索引

**showPageInfo** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示总页数等信息

**showGoto** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示跳转输入框

**showLimits** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示每页条数选择器

**onPageChange** / **onPageSizeChange** (`string`)  
- 默认值：`""`  
- 说明：页码/每页条数变更时的回调命令

---

### 排序 (sort)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用排序

**mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`"client"` | `"server"`  
- 说明：排序模式

**multiSort** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多字段排序

**fields** (`array`)  
- 默认值：`[]`  
- 说明：排序字段配置

---

### 筛选 (filter)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用筛选

**filterStyle** (`string`)  
- 默认值：`"filter-column"`  
- 可选值：`"filter-column"` | `"filter-row"`  
- 说明：筛选控件位置

**mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`"client"` | `"server"`  
- 说明：筛选模式

**showSummary** (`boolean`)  
- 默认值：`true`  
- 说明：是否在筛选区显示汇总信息

**onFilterChange** (`string`)  
- 默认值：`""`  
- 说明：筛选条件变更时的回调命令

---

### 分组 (group)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用分组

**showGroupPanel** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示分组面板（拖拽列分组）

**groupFields** (`array`)  
- 默认值：`[]`  
- 说明：分组字段

**showGroupedColumn** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示已被分组的列

**expandGroupRows** (`boolean`)  
- 默认值：`true`  
- 说明：是否默认展开分组行

**showSummary** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示分组汇总

**summaryPosition** (`string`)  
- 默认值：`"separate"`  
- 可选值：`"separate"` | `"merge-to-group"`  
- 说明：汇总位置

**disableGroupOnEditing** (`boolean`)  
- 默认值：`true`  
- 说明：编辑时是否禁用分组

**groupColSpan** (`number`)  
- 默认值：`1`  
- 说明：分组行跨列数

---

### 汇总 (summary)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用汇总

**mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`"client"` | `"server"`  
- 说明：汇总计算模式

**position** (`string`)  
- 默认值：`"bottom"`  
- 可选值：`"bottom"` | `"top"` | `"both"`  
- 说明：汇总行位置

**groupFields** (`array`)  
- 默认值：`[]`  
- 说明：汇总字段配置

---

### 页脚 (footer)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用页脚

**footerPosition** (`string`)  
- 默认值：`"bottom"`  
- 说明：页脚位置

**footerDataFrom** (`string`)  
- 默认值：`"client"`  
- 说明：页脚数据来源

**footerTemplate** (`string`)  
- 默认值：`""`  
- 说明：自定义页脚模板

**footerDataCommand** (`string`)  
- 默认值：`""`  
- 说明：获取页脚数据的命令

---

### 工具栏 (toolbar)

**enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用工具栏

---

### 自定义与扩展

**customizaiton.enableScheme** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用方案定制

**customizaiton.enableSetting** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用设置面板

**contextMenu.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用右键菜单

**emptyTemplate** (`string`)  
- 默认值：`""`  
- 说明：空数据时的自定义模板

**useBlankWhenDataIsEmpty** (`boolean`)  
- 默认值：`false`  
- 说明：数据为空时是否显示空白而非提示

---

## 事件

**onSelectionChange** (`string`)  
- 触发时机：已选数据发生变化时  
- 参数：`selectedRawList`（选中的原始数据列表）  
- 绑定方式：填写 ViewModel 中的方法名（字符串）

> 其他事件（如点击行、双击节点等）通过 `onClickRow`、`onDoubleClickRow` 等命令属性间接支持。

---

## 使用场景

**基本用法**  
演示文件：`demos/tree-grid/basic.vue`

**绑定树结构数据**  
演示文件：`demos/tree-grid/tree_node_data.vue`

**禁用状态**  
演示文件：`demos/tree-grid/disable.vue`

**尺寸调整**  
演示文件：`demos/tree-grid/change_size.vue`

**自定义行样式**  
演示文件：`demos/tree-grid/custom_row_class.vue`

**行号显示**  
演示文件：`demos/tree-grid/row_number.vue`

**点击选择行**  
演示文件：`demos/tree-grid/select_on_click.vue`

**复选框选择**  
演示文件：`demos/tree-grid/select_on_check.vue`

**多选模式**  
演示文件：`demos/tree-grid/multi_select.vue`

**自动勾选（级联）**  
演示文件：`demos/tree-grid/auto_check.vue`

**选择范围控制**  
演示文件：`demos/tree-grid/selection_range.vue`

**编程设置选中项**  
演示文件：`demos/tree-grid/set_selection_values.vue`

**显示全选复选框**  
演示文件：`demos/tree-grid/show_select_all.vue`

**显示边框**  
演示文件：`demos/tree-grid/show_border.vue`

**显示配置按钮**  
演示文件：`demos/tree-grid/show_setting.vue`

**自适应高度（滚动条）**  
演示文件：`demos/tree-grid/fit.vue`

**显示条纹**  
演示文件：`demos/tree-grid/show_stripe.vue`

**显示树节点图标**  
演示文件：`demos/tree-grid/show_icon.vue`

**显示连接线**  
> 📝 注意：Schema 中未定义 `showLines` 属性，但参考文档提及。实际使用需确认组件是否支持。

**新增/删除行**  
演示文件：`demos/tree-grid/add_remove.vue`

**行编辑**  
演示文件：`demos/tree-grid/edit_local_data.vue`

**数据绑定**  
演示文件：`demos/tree-grid/binding_data.vue`

**列配置**  
演示文件：`demos/tree-grid/column.vue`

**自适应列宽**  
演示文件：`demos/tree-grid/fit_columns.vue`

**空数据模板**  
演示文件：`demos/tree-grid/empty.vue`

**异步加载子节点**  
演示文件：`demos/tree-grid/load_children.vue`

---

## 重要提示

- ⚠️ **属性命名差异**：参考文档中的 `data`、`hierarchy`、`treeNodeIconsData` 等属性在 Schema 中未体现，可能通过 `dataSource` 和其他配置间接支持。
- 📝 **TreeNode 结构**：数据应包含 `id`、`children`、`hasChildren` 等字段以支持树形结构。
- 🔒 **编辑限制**：编辑模式下部分功能（如分组）可能被禁用。
- 🔄 **事件绑定**：所有 `onXxx` 属性均填写方法名（字符串），由框架自动调用 ViewModel 中对应方法。

---

**技术规范**  
- Schema ID: `https://farris-design.gitee.io/tree-grid.schema.json`  
- 必填字段: `id`, `type`, `columns`  
- 组件类型: `tree-grid`