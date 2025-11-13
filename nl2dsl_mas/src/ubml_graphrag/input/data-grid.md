# 数据表格组件 (data-grid)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Input Group

**type** (`string`)
- 默认值：`data-grid`
- 必填
- 说明：The type string of Input Group component

**appearance** (`object`)
- 默认值：`{}`
- 说明：组件的外观定制配置，包含自定义 CSS 类名(class)和内联样式(style)。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**fit** (`boolean`)
- 默认值：`false`
- 说明：是否自动适配父容器尺寸。设为 true 时，表格宽度将填满父容器。

**showStripe** (`boolean`)
- 默认值：`true`
- 说明：是否显示斑马线样式（交替行背景色），提升可读性。

**showBorder** (`boolean`)
- 默认值：`false`
- 说明：是否显示表格边框。

**showSetting** (`boolean`)
- 默认值：`false`
- 说明：是否显示列设置按钮，允许用户自定义列的显示/隐藏。

**size** (`object`)
- 默认值：`null`
- 说明：表格的显式尺寸配置，包含 width(宽度) 和 height(高度) 数值。
- 子属性：
  - **width** (`number`)
  - **height** (`number`)

**dataSource** (`string`)
- 默认值：`""`
- 说明：数据源绑定字段名，指定从上下文或模型中获取数据的路径。

**columns** (`array`)
- 默认值：`[]`
- 必填
- 说明：表格列定义数组，每个元素描述一列的配置（字段、标题、宽度等）。

**identifyField** (`string`)
- 无默认值
- 说明：行数据的唯一标识字段名，用于区分不同数据行，默认为 'id'。

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否允许编辑表格数据。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用整个表格组件，禁用时不可交互。

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否显示该表格组件。

**fieldEditable** (`boolean`)
- 默认值：`false`
- 说明：是否可编辑

**cell** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **highlightFocusingCell** (`boolean`)
    - 默认值：`false`
    - 说明：编辑时是否高亮显示当前获得焦点的单元格。
  - **mergeCell** (`boolean`)
    - 默认值：`false`
    - 说明：是否纵向合并相邻且值相同的单元格。
  - **showEditableIcon** (`boolean`)
    - 默认值：`false`
    - 说明：是否在可编辑单元格中显示编辑图标。

**column** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **fitColumns** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用自动列宽调整，使所有列填满表格宽度。
  - **fitMode** (`string`)
    - 默认值：`average`
    - 说明：自动列宽调整模式，可选 'average'(平均分配)、'expand'(扩展最后一列) 等。
  - **groups** (`array`)
    - 默认值：`[]`
    - 说明：列分组配置数组，用于创建多级表头。
  - **reorderColumn** (`boolean`)
    - 默认值：`false`
    - 说明：Enable to drag column to reorder
  - **resizeColumn** (`boolean`)
    - 默认值：`true`
    - 说明：(Schema 中无描述)
  - **resizeColumnOnDoubleClick** (`boolean`)
    - 默认值：`true`
    - 说明：是否允许双击列分隔线自动调整列宽以适应内容。

**command** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用操作列（包含编辑、删除等按钮的特殊列）。
  - **commands** (`array`)
    - 默认值：`[]`
    - 说明：(Schema 中无描述)
  - **commandColumnWidth** (`number`)
    - 默认值：`120`
    - 说明：操作列的固定宽度（像素）。
  - **onClickDeleteCommand** (`string`)
    - 默认值：`""`
    - 说明：点击删除按钮时触发的事件处理函数名。
  - **onClickEditCommand** (`string`)
    - 默认值：`""`
    - 说明：点击编辑按钮时触发的事件处理函数名。

**contextMenu** (`object`)
- 无默认值
- 说明：是否启用表格右键上下文菜单。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用表格右键上下文菜单。

**customizaiton** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enableScheme** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用方案定制功能。
  - **enableSetting** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用设置面板。

**edit** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **mode** (`string`)
    - 默认值：`cell`
    - 说明：编辑模式，可选 'cell'(单元格编辑) 或 'row'(整行编辑)。
    - 可选值：`cell` | `row` | `card`
  - **selectOnEditing** (`boolean`)
    - 默认值：`false`
    - 说明：编辑单元格时是否自动选中其内容。
  - **onAppendRow** (`string`)
    - 默认值：`""`
    - 说明：追加新行时触发的事件处理函数名。
  - **onBeforeEdit** (`string`)
    - 默认值：`""`
    - 说明：开始编辑前触发的事件处理函数名，可用于校验或阻止编辑。

**filter** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用数据筛选功能。
  - **filterStyle** (`string`)
    - 默认值：`filter-column`
    - 说明：筛选控件的显示风格，可选 'filter-column'(列筛选) 或 'filter-row'(行筛选)。
    - 可选值：`filter-column` | `filter-row`
  - **mode** (`string`)
    - 默认值：`server`
    - 说明：筛选处理模式，'client'(前端处理) 或 'server'(后端处理)。
    - 可选值：`client` | `server`
  - **showSummary** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示筛选条件摘要。
  - **onFilterChange** (`string`)
    - 默认值：`""`
    - 说明：筛选条件变更时触发的事件处理函数名。

**footer** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用表格底部区域。
  - **customFooterStyle** (`object`)
    - 无默认值
    - 说明：自定义底部区域样式的配置对象。
  - **footerDataCommand** (`string`)
    - 默认值：`""`
    - 说明：获取底部数据的命令名称。
  - **footerDataFrom** (`string`)
    - 默认值：`client`
    - 说明：底部数据来源，'client' 或 'server'。
  - **footerHeight** (`number`)
    - 默认值：`29`
    - 说明：底部区域高度（像素）。
  - **footerPosition** (`string`)
    - 默认值：`bottom`
    - 说明：底部区域位置。
  - **footerTemplate** (`string`)
    - 默认值：`""`
    - 说明：底部区域自定义模板。

**group** (`object`)
- 无默认值
- 说明：是否启用数据分组功能。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用数据分组功能。
  - **customGroupRow** (`object`)
    - 无默认值
    - 说明：自定义分组行内容的渲染函数。
  - **customGroupRowStyle** (`object`)
    - 无默认值
    - 说明：自定义分组行样式的函数。
  - **customSummaryStyle** (`object`)
    - 无默认值
    - 说明：自定义分组合计行样式的函数。
  - **groupColSpan** (`number`)
    - 默认值：`1`
    - 说明：分组行跨列数量。
  - **groupFields** (`array`)
    - 默认值：`[]`
    - 说明：用于分组的字段名数组。
  - **showGroupedColumn** (`boolean`)
    - 默认值：`true`
    - 说明：是否在表格中显示已被用于分组的列。
  - **showGroupPanel** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示分组面板（允许用户拖拽列进行分组）。
  - **showSummary** (`boolean`)
    - 默认值：`false`
    - 说明：是否在分组后显示合计信息。
  - **summaryPosition** (`string`)
    - 默认值：`separate`
    - 说明：分组合计行的显示位置，'separate'(独立行) 或 'merge-to-group'(合并到分组行)。
    - 可选值：`separate` | `merge-to-group`
  - **disableGroupOnEditing** (`boolean`)
    - 默认值：`true`
    - 说明：编辑状态下是否禁用分组功能。
  - **expandGroupRows** (`boolean`)
    - 默认值：`true`
    - 说明：是否默认展开所有分组。

**header** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **wrapHeadings** (`boolean`)
    - 默认值：`false`
    - 说明：是否允许表头文字自动换行。

**pagination** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用分页功能。
  - **disablePagination** (`string`)
    - 默认值：`""`
    - 说明：禁用分页的条件表达式。
  - **contentTemplate** (`string`)
    - 默认值：`""`
    - 说明：分页内容自定义模板。
  - **index** (`number`)
    - 默认值：`1`
    - 说明：当前页码。
  - **mode** (`string`)
    - 默认值：`server`
    - 说明：分页模式，'server'(服务端分页) 或 'client'(客户端分页)。
    - 可选值：`server` | `client`
  - **showGoto** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示跳转到指定页码的输入框。
  - **showIndex** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示页码索引。
  - **showLimits** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示每页显示数量的选择器。
  - **showPageInfo** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示分页统计信息（如"共XX条"）。
  - **size** (`number`)
    - 默认值：`20`
    - 说明：每页显示的记录数。
  - **sizeLimits** (`array`)
    - 默认值：`[10, 20, 30, 50, 100]`
    - 说明：每页显示数量的可选项数组。
  - **onPageChange** (`string`)
    - 默认值：`""`
    - 说明：页码变更时触发的事件处理函数名。
  - **onPageSizeChange** (`string`)
    - 默认值：`""`
    - 说明：每页显示数量变更时触发的事件处理函数名。

**row** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **customRowStyle** (`object`)
    - 无默认值
    - 说明：自定义行样式的函数，根据行数据返回样式对象。
  - **disable** (`object`)
    - 无默认值
    - 说明：行禁用条件的配置对象。
  - **height** (`number`)
    - 默认值：`30`
    - 说明：行高（像素）。
  - **showHovering** (`boolean`)
    - 默认值：`true`
    - 说明：(Schema 中无描述)
  - **wrapContent** (`boolean`)
    - 默认值：`false`
    - 说明：(Schema 中无描述)

**rowNumber** (`object`)
- 无默认值
- 说明：是否显示行号列。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示行号列。
  - **heading** (`string`)
    - 默认值：`序号`
    - 说明：行号列的表头标题。
  - **width** (`number`)
    - 默认值：`36`
    - 说明：行号列的宽度（像素）。
  - **showEllipsis** (`boolean`)
    - 默认值：`true`
    - 说明：行号列内容过长时是否显示省略号。

**onClickRow** (`string`)
- 默认值：`""`
- 说明：行点击事件

**onSelectionChange** (`string`)
- 默认值：`""`
- 说明：行切换事件

**onPageIndexChanged** (`string`)
- 默认值：`""`
- 说明：切换页码事件

**onPageSizeChanged** (`string`)
- 默认值：`""`
- 说明：分页条数变化事件

**selection** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enableSelectRow** (`boolean`)
    - 默认值：`true`
    - 说明：允许选中行
  - **enable** (`boolean`)
    - 默认值：`true`
    - 说明：是否启用行选择功能。
  - **checkOnSelect** (`boolean`)
    - 默认值：`false`
    - 说明：多选模式下，选中行时是否自动勾选对应的复选框。
  - **clearSelectionOnEmpty** (`boolean`)
    - 默认值：`true`
    - 说明：数据为空时是否自动清空已选中的行。
  - **customSelectionItem** (`object`)
    - 无默认值
    - 说明：自定义已选项目显示内容的函数。
  - **focusSelection** (`string`)
    - 默认值：`current`
    - 说明：聚焦选择模式，'current'(仅当前页) 或 'all'(所有页)。
    - 可选值：`current` | `all`
  - **keepSelectingOnClick** (`boolean`)
    - 默认值：`true`
    - 说明：重复点击已选中行时是否保持选中状态。
  - **keepSelectingOnPaging** (`boolean`)
    - 默认值：`true`
    - 说明：分页切换时是否保持已选中的行。
  - **multiSelect** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用多行选择。
  - **selectionMode** (`string`)
    - 默认值：`default`
    - 说明：选择模式的具体类型。
  - **selectOnCheck** (`boolean`)
    - 默认值：`false`
    - 说明：勾选复选框时是否自动选中对应行。
  - **selectOnEditing** (`boolean`)
    - 默认值：`false`
    - 说明：编辑行时是否自动选中该行。
  - **showCheckbox** (`boolean`)
    - 默认值：`false`
    - 说明：是否在每行前显示复选框。
  - **showSelectAll** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示全选复选框。
  - **showSelection** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示已选中项目列表。
  - **onBeforeSelect** (`string`)
    - 默认值：`""`
    - 说明：行选中前触发的事件处理函数名。
  - **onBeforeUnCheck** (`string`)
    - 默认值：`""`
    - 说明：取消勾选前触发的事件处理函数名。
  - **onBeforeUnSelect** (`string`)
    - 默认值：`""`
    - 说明：行取消选中前触发的事件处理函数名。
  - **onCheckAll** (`string`)
    - 默认值：`""`
    - 说明：全选时触发的事件处理函数名。
  - **onChecked** (`string`)
    - 默认值：`""`
    - 说明：行被勾选时触发的事件处理函数名。
  - **onSelectionChange** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时触发的事件处理函数名。
  - **onUnCheckAll** (`string`)
    - 默认值：`""`
    - 说明：取消全选时触发的事件处理函数名。
  - **onUnChecked** (`string`)
    - 默认值：`""`
    - 说明：行取消勾选时触发的事件处理函数名。
  - **onCheckedChange** (`string`)
    - 无默认值
    - 说明：勾选状态变更时触发的事件处理函数名。

**sort** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用排序功能。
  - **fields** (`array`)
    - 默认值：`[]`
    - 说明：排序字段配置数组。
  - **mode** (`string`)
    - 默认值：`client`
    - 说明：排序处理模式，'client'(前端排序) 或 'server'(后端排序)。
    - 可选值：`client` | `server`
  - **multiSort** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用多列排序。

**summary** (`object`)
- 无默认值
- 说明：是否启用合计行功能。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用合计行功能。
  - **customSummaryStyle** (`object`)
    - 无默认值
    - 说明：自定义合计行样式的函数。
  - **groupFields** (`array`)
    - 默认值：`[]`
    - 说明：用于分组合计的字段名数组。
  - **mode** (`string`)
    - 默认值：`client`
    - 说明：合计处理模式，'client' 或 'server'。
    - 可选值：`client` | `server`
  - **position** (`string`)
    - 默认值：`bottom`
    - 说明：合计行显示位置，'bottom'(底部)、'top'(顶部) 或 'both'(两端)。
    - 可选值：`bottom` | `top` | `both`

**toolbar** (`object`)
- 无默认值
- 说明：是否启用表格工具栏。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用表格工具栏。

**visualization** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **autoHeight** (`boolean`)
    - 默认值：`false`
    - 说明：是否根据内容自动调整表格高度。
  - **emptyDataHeight** (`number`)
    - 默认值：`36`
    - 说明：空数据状态下的表格高度（像素）。
  - **emptyTemplate** (`string`)
    - 默认值：`""`
    - 说明：空数据状态下的自定义模板。
  - **maxHeight** (`number`)
    - 默认值：`300`
    - 说明：表格最大高度（像素）。
  - **scrollBarShowMode** (`string`)
    - 默认值：`auto`
    - 说明：滚动条显示模式。
  - **showBorder** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示表格边框。
  - **showScrollArrow** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示滚动箭头。
  - **striped** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示斑马线样式（同 showStripe）。
  - **useBlankWhenDataIsEmpty** (`boolean`)
    - 默认值：`false`
    - 说明：数据为空时是否显示空白占位符。

## 技术规范
- Schema ID: https://farris-design.gitee.io/data-grid.schema.json
- 必填字段: ["id", "type", "columns"]
- 组件类型: object