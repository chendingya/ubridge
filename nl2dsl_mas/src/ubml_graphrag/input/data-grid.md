# Data Grid 表格 (data-grid)

Data Grid 是展示数据的表格组件，提供分页展示数据、在单元格中编辑数据等功能。

## 属性说明

**id** (`string`)
- 必填
- 说明：组件唯一标识符

**type** (`string`)
- 默认值：`"data-grid"`
- 说明：组件类型字符串

**appearance** (`object`)
- 默认值：`{}`
- 说明：外观配置
  - **class** (`string`)：CSS 类名
  - **style** (`string`)：内联样式

**fit** (`boolean`)
- 默认值：`false`
- 说明：是否适配父容器尺寸

**showStripe** (`boolean`)
- 默认值：`true`
- 说明：是否显示条纹（斑马线样式）

**showBorder** (`boolean`)
- 默认值：`false`
- 说明：是否显示边框

**showSetting** (`boolean`)
- 默认值：`false`
- 说明：是否显示列设置按钮

**size** (`object`)
- 默认值：`null`
- 说明：尺寸配置
  - **width** (`number`)：宽度
  - **height** (`number`)：高度

**dataSource** (`string`)
- 默认值：`""`
- 说明：数据源绑定字段

**columns** (`array`)
- 默认值：`[]`
- 必填
- 说明：列定义集合

**identifyField** (`string`)
- 无默认值
- 说明：行记录的标识属性名

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否允许编辑

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用组件

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否可见

**fieldEditable** (`boolean`)
- 默认值：`false`
- 说明：是否可编辑

### 单元格配置 (cell)

**highlightFocusingCell** (`boolean`)
- 默认值：`false`
- 说明：是否高亮聚焦单元格

**mergeCell** (`boolean`)
- 默认值：`false`
- 说明：是否纵向合并相同值的单元格

**showEditableIcon** (`boolean`)
- 默认值：`false`
- 说明：是否显示可编辑图标

### 列配置 (column)

**fitColumns** (`boolean`)
- 默认值：`false`
- 说明：是否自动调整列宽以填满表格

**fitMode** (`string`)
- 默认值：`"average"`
- 说明：自动适配列宽模式

**groups** (`array`)
- 默认值：`[]`
- 说明：表头分组配置

**reorderColumn** (`boolean`)
- 默认值：`false`
- 说明：是否允许拖动表头改变列顺序

**resizeColumn** (`boolean`)
- 默认值：`true`
- 说明：是否允许调整列宽

**resizeColumnOnDoubleClick** (`boolean`)
- 默认值：`true`
- 说明：是否允许双击调整列宽

### 操作列配置 (command)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用操作列

**commands** (`array`)
- 默认值：`[]`
- 说明：操作命令集合

**commandColumnWidth** (`number`)
- 默认值：`120`
- 说明：操作列宽度

**onClickDeleteCommand** (`string`)
- 默认值：`""`
- 说明：删除命令点击事件处理函数名

**onClickEditCommand** (`string`)
- 默认值：`""`
- 说明：编辑命令点击事件处理函数名

### 上下文菜单 (contextMenu)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用上下文菜单

### 自定义配置 (customizaiton)

**enableScheme** (`boolean`)
- 默认值：`false`
- 说明：是否启用方案

**enableSetting** (`boolean`)
- 默认值：`false`
- 说明：是否启用设置

### 编辑配置 (edit)

**mode** (`string`)
- 默认值：`"cell"`
- 可选值：`cell` | `row` | `card`
- 说明：编辑模式

**selectOnEditing** (`boolean`)
- 默认值：`false`
- 说明：编辑时是否选中文本

**onAppendRow** (`string`)
- 默认值：`""`
- 说明：追加行事件处理函数名

**onBeforeEdit** (`string`)
- 默认值：`""`
- 说明：编辑前事件处理函数名

### 筛选配置 (filter)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用筛选

**filterStyle** (`string`)
- 默认值：`"filter-column"`
- 可选值：`filter-column` | `filter-row`
- 说明：筛选样式

**mode** (`string`)
- 默认值：`"server"`
- 可选值：`client` | `server`
- 说明：筛选模式

**showSummary** (`boolean`)
- 默认值：`true`
- 说明：是否显示汇总

**onFilterChange** (`string`)
- 默认值：`""`
- 说明：筛选变化事件处理函数名

### 底部面板 (footer)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用底部面板

**customFooterStyle** (`object`)
- 无默认值
- 说明：自定义底部样式

**footerDataCommand** (`string`)
- 默认值：`""`
- 说明：底部数据命令

**footerDataFrom** (`string`)
- 默认值：`"client"`
- 说明：底部数据来源

**footerHeight** (`number`)
- 默认值：`29`
- 说明：底部高度

**footerPosition** (`string`)
- 默认值：`"bottom"`
- 说明：底部位置

**footerTemplate** (`string`)
- 默认值：`""`
- 说明：底部模板

### 数据分组 (group)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用数据分组

**customGroupRow** (`object`)
- 无默认值
- 说明：自定义分组行内容

**customGroupRowStyle** (`object`)
- 无默认值
- 说明：自定义分组行样式

**customSummaryStyle** (`object`)
- 无默认值
- 说明：自定义分组合计样式

**groupColSpan** (`number`)
- 默认值：`1`
- 说明：分组列跨度

**groupFields** (`array`)
- 默认值：`[]`
- 说明：分组字段

**showGroupedColumn** (`boolean`)
- 默认值：`true`
- 说明：是否显示被分组的列

**showGroupPanel** (`boolean`)
- 默认值：`false`
- 说明：是否显示分组面板

**showSummary** (`boolean`)
- 默认值：`false`
- 说明：是否显示分组合计

**summaryPosition** (`string`)
- 默认值：`"separate"`
- 可选值：`separate` | `merge-to-group`
- 说明：分组合计位置

**disableGroupOnEditing** (`boolean`)
- 默认值：`true`
- 说明：编辑时是否禁用分组

**expandGroupRows** (`boolean`)
- 默认值：`true`
- 说明：是否展开分组行

### 表头配置 (header)

**wrapHeadings** (`boolean`)
- 默认值：`false`
- 说明：是否换行表头

### 分页配置 (pagination)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用分页

**disablePagination** (`string`)
- 默认值：`""`
- 说明：禁用分页条件

**contentTemplate** (`string`)
- 默认值：`""`
- 说明：分页内容模板

**index** (`number`)
- 默认值：`1`
- 说明：当前页码

**mode** (`string`)
- 默认值：`"server"`
- 可选值：`server` | `client`
- 说明：分页模式

**showGoto** (`boolean`)
- 默认值：`false`
- 说明：是否显示页码输入框

**showIndex** (`boolean`)
- 默认值：`true`
- 说明：是否显示页码

**showLimits** (`boolean`)
- 默认值：`false`
- 说明：是否显示每页记录数选择

**showPageInfo** (`boolean`)
- 默认值：`true`
- 说明：是否显示分页汇总信息

**size** (`number`)
- 默认值：`20`
- 说明：每页记录数

**sizeLimits** (`array`)
- 默认值：`[10, 20, 30, 50, 100]`
- 说明：可选择的每页记录数

**onPageChange** (`string`)
- 默认值：`""`
- 说明：页码变化事件处理函数名

**onPageSizeChange** (`string`)
- 默认值：`""`
- 说明：每页记录数变化事件处理函数名

### 行配置 (row)

**customRowStyle** (`object`)
- 无默认值
- 说明：自定义行样式

**disable** (`object`)
- 无默认值
- 说明：行禁用配置

**height** (`number`)
- 默认值：`30`
- 说明：行高

**showHovering** (`boolean`)
- 默认值：`true`
- 说明：是否显示悬停效果

**wrapContent** (`boolean`)
- 默认值：`false`
- 说明：是否换行内容

### 行号配置 (rowNumber)

**enable** (`boolean`)
- 默认值：`true`
- 说明：是否启用行号

**heading** (`string`)
- 默认值：`"序号"`
- 说明：行号标题

**width** (`number`)
- 默认值：`36`
- 说明：行号宽度

**showEllipsis** (`boolean`)
- 默认值：`true`
- 说明：是否显示省略号

### 行选择配置 (selection)

**enableSelectRow** (`boolean`)
- 默认值：`true`
- 说明：是否允许选中行

**enable** (`boolean`)
- 默认值：`true`
- 说明：是否启用选择

**checkOnSelect** (`boolean`)
- 默认值：`false`
- 说明：选中行时是否勾选复选框

**clearSelectionOnEmpty** (`boolean`)
- 默认值：`true`
- 说明：数据为空时是否清空选择

**customSelectionItem** (`object`)
- 无默认值
- 说明：自定义选择项

**focusSelection** (`string`)
- 默认值：`"current"`
- 可选值：`current` | `all`
- 说明：聚焦选择范围

**keepSelectingOnClick** (`boolean`)
- 默认值：`true`
- 说明：重复点击是否保留选择状态

**keepSelectingOnPaging** (`boolean`)
- 默认值：`true`
- 说明：分页时是否保留选择状态

**multiSelect** (`boolean`)
- 默认值：`false`
- 说明：是否启用多选

**selectionMode** (`string`)
- 默认值：`"default"`
- 说明：选择模式

**selectOnCheck** (`boolean`)
- 默认值：`false`
- 说明：勾选复选框时是否选中行

**selectOnEditing** (`boolean`)
- 默认值：`false`
- 说明：编辑时是否选中行

**showCheckbox** (`boolean`)
- 默认值：`false`
- 说明：是否显示复选框

**showSelectAll** (`boolean`)
- 默认值：`false`
- 说明：是否显示全选复选框

**showSelection** (`boolean`)
- 默认值：`false`
- 说明：是否显示选择

**onBeforeSelect** (`string`)
- 默认值：`""`
- 说明：选择前行事件处理函数名

**onBeforeUnCheck** (`string`)
- 默认值：`""`
- 说明：取消勾选前行事件处理函数名

**onBeforeUnSelect** (`string`)
- 默认值：`""`
- 说明：取消选择前行事件处理函数名

**onCheckAll** (`string`)
- 默认值：`""`
- 说明：全选事件处理函数名

**onChecked** (`string`)
- 默认值：`""`
- 说明：勾选事件处理函数名

**onSelectionChange** (`string`)
- 默认值：`""`
- 说明：选择变化事件处理函数名

**onUnCheckAll** (`string`)
- 默认值：`""`
- 说明：取消全选事件处理函数名

**onUnChecked** (`string`)
- 默认值：`""`
- 说明：取消勾选事件处理函数名

**onCheckedChange** (`string`)
- 无默认值
- 说明：勾选变化事件处理函数名

### 排序配置 (sort)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用排序

**fields** (`array`)
- 默认值：`[]`
- 说明：排序字段

**mode** (`string`)
- 默认值：`"client"`
- 可选值：`client` | `server`
- 说明：排序模式

**multiSort** (`boolean`)
- 默认值：`false`
- 说明：是否启用多列排序

### 合计配置 (summary)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用合计

**customSummaryStyle** (`object`)
- 无默认值
- 说明：自定义合计样式

**groupFields** (`array`)
- 默认值：`[]`
- 说明：分组合计字段

**mode** (`string`)
- 默认值：`"client"`
- 可选值：`client` | `server`
- 说明：合计模式

**position** (`string`)
- 默认值：`"bottom"`
- 可选值：`bottom` | `top` | `both`
- 说明：合计行位置

### 工具栏配置 (toolbar)

**enable** (`boolean`)
- 默认值：`false`
- 说明：是否启用工具栏

### 可视化配置 (visualization)

**autoHeight** (`boolean`)
- 默认值：`false`
- 说明：是否自动高度

**emptyDataHeight** (`number`)
- 默认值：`36`
- 说明：空数据高度

**emptyTemplate** (`string`)
- 默认值：`""`
- 说明：空数据模板

**maxHeight** (`number`)
- 默认值：`300`
- 说明：最大高度

**scrollBarShowMode** (`string`)
- 默认值：`"auto"`
- 说明：滚动条显示模式

**showBorder** (`boolean`)
- 默认值：`false`
- 说明：是否显示边框

**showScrollArrow** (`boolean`)
- 默认值：`false`
- 说明：是否显示滚动箭头

**striped** (`boolean`)
- 默认值：`true`
- 说明：是否显示条纹

**useBlankWhenDataIsEmpty** (`boolean`)
- 默认值：`false`
- 说明：数据为空时是否使用空白

## 使用场景

- 基本用法
- 禁用状态
- 尺寸调整
- 行号显示
- 分页功能
- 按钮操作列
- 自定义行列
- 单元格模板
- 合计行
- 固定列
- 表头分组
- 数据分组
- 行选择
- 复选框选择
- 多选模式
- 设置选中数据
- 显示全选
- 显示边框
- 显示配置按钮
- 显示滚动条
- 显示条纹
- 行编辑
- 单元格编辑
- 数据绑定
- 列设置
- 自适应列宽
- 加载状态
- 空数据处理
- 增删操作
- 选中/取消选中操作

## 示例与演示

- demos/data-grid/basic.vue
- demos/data-grid/disable.vue
- demos/data-grid/change_size.vue
- demos/data-grid/row_number.vue
- demos/data-grid/pagination.vue
- demos/data-grid/command_option.vue
- demos/data-grid/cell_custom.vue
- demos/data-grid/cell_template.vue
- demos/data-grid/summary.vue
- demos/data-grid/fixed_column.vue
- demos/data-grid/header-group.vue
- demos/data-grid/group_local_data.vue
- demos/data-grid/select_on_click.vue
- demos/data-grid/select_on_check.vue
- demos/data-grid/selection_mode.vue
- demos/data-grid/set_selection_values.vue
- demos/data-grid/show_select_all.vue
- demos/data-grid/show_border.vue
- demos/data-grid/show_setting.vue
- demos/data-grid/fit.vue
- demos/data-grid/show_stripe.vue
- demos/data-grid/edit_local_data.vue
- demos/data-grid/cell_edit.vue
- demos/data-grid/binding_data.vue
- demos/data-grid/column.vue
- demos/data-grid/fit_columns.vue
- demos/data-grid/loading.vue
- demos/data-grid/empty_content.vue
- demos/data-grid/operation_data.vue
- demos/data-grid/select_and_unselect.vue

## 事件

- **onClickRow**：行点击事件
- **onSelectionChange**：行切换事件
- **onPageIndexChanged**：切换页码事件
- **onPageSizeChanged**：分页条数变化事件

## 技术规范

- Schema ID: https://farris-design.gitee.io/data-grid.schema.json
- 必填字段: id, type, columns
- 组件类型: object