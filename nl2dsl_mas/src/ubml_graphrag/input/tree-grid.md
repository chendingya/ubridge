# Tree Grid 树列表组件 (tree-grid)

Tree Grid 组件用于以树形结构展示具有层级关系的数据，支持展开/折叠、选择、编辑、分页、排序、筛选等丰富功能。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`tree-grid`  
- 说明：组件类型字符串，固定为 `tree-grid`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置。
  - **class** (`string`)：附加 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**fit** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动适应容器高度（显示滚动条）。

**showStripe** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示斑马纹（条纹行）。

**showBorder** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示表格边框。

**showTreeNodeIcons** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示树节点图标（折叠/展开/叶子节点图标）。

**showSetting** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示配置按钮（如列设置等）。

**size** (`object`)  
- 默认值：`null`  
- 说明：组件尺寸。
  - **width** (`number`)：宽度（像素）。
  - **height** (`number`)：高度（像素）。

**dataSource** (`string`)  
- 默认值：`""`  
- 说明：数据源绑定表达式（如变量名或路径）。

**columns** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：列定义数组，结构同 Data Grid 组件的 `columns` 属性。

**identifyField** (`string`)  
- 无默认值  
- 说明：数据项的唯一标识字段名（对应参考文档中的 `idField`）。

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用编辑功能。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个组件。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

### 单元格配置（cell）
**cell.highlightFocusingCell** (`boolean`)  
- 默认值：`false`  
- 说明：是否高亮当前聚焦单元格。

**cell.mergeCell** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用单元格合并。

**cell.showEditableIcon** (`boolean`)  
- 默认值：`false`  
- 说明：是否在可编辑单元格显示编辑图标。

### 列配置（column）
**column.fitColumns** (`boolean`)  
- 默认值：`false`  
- 说明：是否自适应列宽。

**column.fitMode** (`string`)  
- 默认值：`"average"`  
- 说明：列宽自适应模式。

**column.groups** (`array`)  
- 默认值：`[]`  
- 说明：列分组配置。

**column.reorderColumn** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许拖拽列重排序。

**column.resizeColumn** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许调整列宽。

**column.resizeColumnOnDoubleClick** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许双击列边界自动调整列宽。

### 命令列（command）
**command.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用命令列（如编辑、删除按钮）。

**command.commands** (`array`)  
- 默认值：`[]`  
- 说明：自定义命令按钮配置。

**command.commandColumnWidth** (`number`)  
- 默认值：`120`  
- 说明：命令列宽度（像素）。

**command.onClickDeleteCommand** (`string`)  
- 默认值：`""`  
- 说明：点击删除命令时触发的回调函数名。

**command.onClickEditCommand** (`string`)  
- 默认值：`""`  
- 说明：点击编辑命令时触发的回调函数名。

### 上下文菜单（contextMenu）
**contextMenu.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用右键上下文菜单。

### 自定义（customizaiton）
> 注意：属性名拼写为 `customizaiton`（含拼写错误），应为 `customization`。
**customizaiton.enableScheme** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用方案定制。

**customizaiton.enableSetting** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用设置面板。

### 编辑（edit）
**edit.mode** (`string`)  
- 默认值：`"cell"`  
- 可选值：`cell` | `row` | `card`  
- 说明：编辑模式。

**edit.selectOnEditing** (`boolean`)  
- 默认值：`false`  
- 说明：编辑时是否自动选中行。

**edit.onAppendRow** (`string`)  
- 默认值：`""`  
- 说明：追加新行时触发的回调函数名。

**edit.onBeforeEdit** (`string`)  
- 默认值：`""`  
- 说明：开始编辑前触发的回调函数名。

### 筛选（filter）
**filter.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用筛选功能。

**filter.filterStyle** (`string`)  
- 默认值：`"filter-column"`  
- 可选值：`filter-column` | `filter-row`  
- 说明：筛选控件位置样式。

**filter.mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`client` | `server`  
- 说明：筛选执行模式。

**filter.showSummary** (`boolean`)  
- 默认值：`true`  
- 说明：是否在筛选区域显示汇总信息。

**filter.onFilterChange** (`string`)  
- 默认值：`""`  
- 说明：筛选条件变化时触发的回调函数名。

### 页脚（footer）
**footer.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用页脚。

**footer.customFooterStyle** (`object`)  
- 无默认值  
- 说明：自定义页脚样式对象。

**footer.footerDataCommand** (`string`)  
- 默认值：`""`  
- 说明：获取页脚数据的命令。

**footer.footerDataFrom** (`string`)  
- 默认值：`"client"`  
- 说明：页脚数据来源。

**footer.footerHeight** (`number`)  
- 默认值：`29`  
- 说明：页脚高度（像素）。

**footer.footerPosition** (`string`)  
- 默认值：`"bottom"`  
- 说明：页脚位置。

**footer.footerTemplate** (`string`)  
- 默认值：`""`  
- 说明：页脚模板。

### 分组（group）
**group.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用分组功能。

**group.customGroupRow** (`object`)  
- 无默认值  
- 说明：自定义分组行渲染。

**group.customGroupRowStyle** (`object`)  
- 无默认值  
- 说明：自定义分组行样式。

**group.customSummaryStyle** (`object`)  
- 无默认值  
- 说明：自定义分组汇总样式。

**group.groupColSpan** (`number`)  
- 默认值：`1`  
- 说明：分组行跨列数。

**group.groupFields** (`array`)  
- 默认值：`[]`  
- 说明：分组字段列表。

**group.showGroupedColumn** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示已分组的列。

**group.showGroupPanel** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示分组面板。

**group.showSummary** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示分组汇总。

**group.summaryPosition** (`string`)  
- 默认值：`"separate"`  
- 可选值：`separate` | `merge-to-group`  
- 说明：汇总位置。

**group.disableGroupOnEditing** (`boolean`)  
- 默认值：`true`  
- 说明：编辑时是否禁用分组。

**group.expandGroupRows** (`boolean`)  
- 默认值：`true`  
- 说明：是否默认展开分组行。

### 表头（header）
**header.wrapHeadings** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许表头文字换行。

### 分页（pagination）
**pagination.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用分页。

**pagination.disablePagination** (`string`)  
- 默认值：`""`  
- 说明：禁用分页的条件表达式。

**pagination.contentTemplate** (`string`)  
- 默认值：`""`  
- 说明：分页内容模板。

**pagination.index** (`number`)  
- 默认值：`1`  
- 说明：当前页码。

**pagination.mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`server` | `client`  
- 说明：分页模式。

**pagination.showGoto** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示跳转输入框。

**pagination.showIndex** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示页码索引。

**pagination.showLimits** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示每页条数选择器。

**pagination.showPageInfo** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示分页信息（如“共 X 条”）。

**pagination.size** (`number`)  
- 默认值：`20`  
- 说明：每页条数。

**pagination.sizeLimits** (`array`)  
- 默认值：`[10, 20, 30, 50, 100]`  
- 说明：每页条数选项。

**pagination.onPageChange** (`string`)  
- 默认值：`""`  
- 说明：页码变化时触发的回调函数名。

**pagination.onPageSizeChange** (`string`)  
- 默认值：`""`  
- 说明：每页条数变化时触发的回调函数名。

### 行配置（row）
**row.customRowStyle** (`object`)  
- 无默认值  
- 说明：自定义行样式。

**row.disable** (`object`)  
- 无默认值  
- 说明：行禁用条件。

**row.height** (`number`)  
- 默认值：`30`  
- 说明：行高（像素）。

**row.showHovering** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示悬停效果。

**row.wrapContent** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许行内容换行。

### 行号（rowNumber）
**rowNumber.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用行号列。

**rowNumber.heading** (`string`)  
- 默认值：`"序号"`  
- 说明：行号列标题。

**rowNumber.width** (`number`)  
- 默认值：`36`  
- 说明：行号列宽度（像素）。

**rowNumber.onClickRow** (`string`)  
- 默认值：`""`  
- 说明：点击行号时触发的回调函数名。

**rowNumber.onDoubleClickRow** (`string`)  
- 默认值：`""`  
- 说明：双击行号时触发的回调函数名。

### 选择（selection）
**selection.enableSelectRow** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许选中行。

**selection.enable** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用选择功能。

**selection.checkOnSelect** (`boolean`)  
- 默认值：`false`  
- 说明：选中行时是否自动勾选复选框。

**selection.clearSelectionOnEmpty** (`boolean`)  
- 默认值：`true`  
- 说明：无数据时是否清空选择。

**selection.customSelectionItem** (`object`)  
- 无默认值  
- 说明：自定义选择项。

**selection.focusSelection** (`string`)  
- 默认值：`"current"`  
- 可选值：`current` | `all`  
- 说明：聚焦选择范围。

**selection.keepSelectingOnClick** (`boolean`)  
- 默认值：`true`  
- 说明：点击时是否保持已选项。

**selection.keepSelectingOnPaging** (`boolean`)  
- 默认值：`true`  
- 说明：分页时是否保持已选项。

**selection.multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选。

**selection.selectionMode** (`string`)  
- 默认值：`"default"`  
- 说明：选择模式。

**selection.selectOnCheck** (`boolean`)  
- 默认值：`false`  
- 说明：勾选复选框时是否选中行。

**selection.selectOnEditing** (`boolean`)  
- 默认值：`false`  
- 说明：编辑时是否自动选中行。

**selection.showCheckbox** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示复选框。

**selection.showCheckAll** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示全选复选框。

**selection.showSelection** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示选择状态。

**selection.onBeforeSelect** (`string`)  
- 默认值：`""`  
- 说明：选中前行前触发的回调函数名。

**selection.onBeforeUnCheck** (`string`)  
- 默认值：`""`  
- 说明：取消勾选前行前触发的回调函数名。

**selection.onBeforeUnSelect** (`string`)  
- 默认值：`""`  
- 说明：取消选中前行前触发的回调函数名。

**selection.onCheckAll** (`string`)  
- 默认值：`""`  
- 说明：全选时触发的回调函数名。

**selection.onChecked** (`string`)  
- 默认值：`""`  
- 说明：勾选时触发的回调函数名。

**selection.onSelectionChange** (`string`)  
- 默认值：`""`  
- 说明：选择变化时触发的回调函数名。

**selection.onUnCheckAll** (`string`)  
- 默认值：`""`  
- 说明：取消全选时触发的回调函数名。

**selection.onUnChecked** (`string`)  
- 默认值：`""`  
- 说明：取消勾选时触发的回调函数名。

**selection.onCheckedChange** (`string`)  
- 无默认值  
- 说明：勾选状态变化时触发的回调函数名。

### 排序（sort）
**sort.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用排序。

**sort.fields** (`array`)  
- 默认值：`[]`  
- 说明：排序字段列表。

**sort.mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`client` | `server`  
- 说明：排序执行模式。

**sort.multiSort** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多字段排序。

### 汇总（summary）
**summary.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用汇总。

**summary.customSummaryStyle** (`object`)  
- 无默认值  
- 说明：自定义汇总样式。

**summary.groupFields** (`array`)  
- 默认值：`[]`  
- 说明：汇总分组字段。

**summary.mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`client` | `server`  
- 说明：汇总执行模式。

**summary.position** (`string`)  
- 默认值：`"bottom"`  
- 可选值：`bottom` | `top` | `both`  
- 说明：汇总显示位置。

### 工具栏（toolbar）
**toolbar.enable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用工具栏。

### 可视化（visualization）
**visualization.autoHeight** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动调整高度。

**visualization.emptyDataHeight** (`number`)  
- 默认值：`36`  
- 说明：空数据时占位高度（像素）。

**visualization.emptyTemplate** (`string`)  
- 默认值：`""`  
- 说明：空数据模板。

**visualization.maxHeight** (`number`)  
- 默认值：`300`  
- 说明：最大高度（像素）。

**visualization.scrollBarShowMode** (`string`)  
- 默认值：`"auto"`  
- 说明：滚动条显示模式。

**visualization.showBorder** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示边框（与顶层 `showBorder` 属性重复，以顶层为准）。

**visualization.showScrollArrow** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示滚动箭头。

**visualization.striped** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示斑马纹（与顶层 `showStripe` 属性重复，以顶层为准）。

**visualization.useBlankWhenDataIsEmpty** (`boolean`)  
- 默认值：`false`  
- 说明：数据为空时是否使用空白占位。

### 事件
**onSelectionChange** (`string`)  
- 默认值：`""`  
- 说明：行切换事件（与 `selection.onSelectionChange` 功能重复，建议统一使用后者）。

## 使用场景
- 基本用法
- 绑定树结构数据
- 禁用状态
- 尺寸调整
- 自定义样式
- 行号显示
- 启用选择行
- 勾选复选框选择行
- 勾选树节点
- 自动勾选节点
- 多选模式
- 选择数据范围
- 设置选中数据
- 显示全选
- 显示边框
- 显示配置按钮
- 显示滚动条
- 显示条纹
- 显示图标
- 显示连接线（参考文档提及，但 Schema 中无 `showLines` 属性）
- 新建和删除
- 行编辑
- 绑定数据
- 设置列
- 自适应列宽
- 空数据模板
- 异步加载数据

## 示例与演示
- `{demos/tree-grid/basic.vue}`
- `{demos/tree-grid/tree_node_data.vue}`
- `{demos/tree-grid/disable.vue}`
- `{demos/tree-grid/change_size.vue}`
- `{demos/tree-grid/custom_row_class.vue}`
- `{demos/tree-grid/row_number.vue}`
- `{demos/tree-grid/select_on_click.vue}`
- `{demos/tree-grid/select_on_check.vue}`
- `{demos/tree-grid/multi_select.vue}`
- `{demos/tree-grid/auto_check.vue}`
- `{demos/tree-grid/selection_mode.vue}`
- `{demos/tree-grid/selection_range.vue}`
- `{demos/tree-grid/set_selection_values.vue}`
- `{demos/tree-grid/show_select_all.vue}`
- `{demos/tree-grid/show_border.vue}`
- `{demos/tree-grid/show_setting.vue}`
- `{demos/tree-grid/fit.vue}`
- `{demos/tree-grid/show_stripe.vue}`
- `{demos/tree-grid/show_icon.vue}`
- `{demos/tree-grid/show_lines.vue}`
- `{demos/tree-grid/add_remove.vue}`
- `{demos/tree-grid/edit_local_data.vue}`
- `{demos/tree-grid/binding_data.vue}`
- `{demos/tree-grid/column.vue}`
- `{demos/tree-grid/fit_columns.vue}`
- `{demos/tree-grid/empty.vue}`
- `{demos/tree-grid/load_children.vue}`

## 事件
- **selectionChange**：已选数据切换事件。
- **clickRow**：点击行事件。
- **unSelectItem**：取消选中行事件。
- **dblclickNode**：双击节点事件。

## 技术规范
- Schema ID: `https://farris-design.gitee.io/tree-grid.schema.json`
- 必填字段: `id`, `type`, `columns`
- 组件类型: `object`