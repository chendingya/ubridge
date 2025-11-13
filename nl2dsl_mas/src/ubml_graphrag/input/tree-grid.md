# 树形表格组件 (tree-grid)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Input Group

**type** (`string`)
- 默认值：`tree-grid`
- 说明：The type string of Input Group component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义样式类名和内联样式。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**fit** (`boolean`)
- 默认值：`false`
- 说明：是否自适应父容器尺寸，设为 true 时组件宽度/高度将随父容器变化。

**showStripe** (`boolean`)
- 默认值：`true`
- 说明：是否显示斑马纹（交替行背景色），提升可读性。

**showBorder** (`boolean`)
- 默认值：`false`
- 说明：是否显示组件外边框。

**showTreeNodeIcons** (`boolean`)
- 默认值：`false`
- 说明：是否显示树节点前的展开/折叠图标。

**showSetting** (`boolean`)
- 默认值：`false`
- 说明：是否显示列配置按钮（如列显隐、顺序调整等）。

**size** (`object`)
- 默认值：`null`
- 说明：设置组件的固定宽度和高度（单位：像素）。
- 子属性：
  - **width** (`number`)
  - **height** (`number`)

**dataSource** (`string`)
- 默认值：`""`
- 说明：数据源绑定字段名，指向 ViewModel 中的数据集合变量名。

**columns** (`array`)
- 默认值：`[]`
- 必填
- 说明：列定义数组，每项包含 field、title、width、align 等配置，控制列渲染行为。

**identifyField** (`string`)
- 无默认值
- 说明：数据项唯一标识字段名，默认为 'id'，用于节点识别、选中状态管理等。

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否启用单元格或行编辑功能。

**disabled** (`boolean`)
- 默认值：`false`
- 说明：是否禁用整个组件交互（包括选择、展开、编辑等）。

**visible** (`boolean`)
- 默认值：`true`
- 说明：是否显示组件，设为 false 时组件不渲染。

**cell** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **highlightFocusingCell** (`boolean`)
    - 默认值：`false`
    - 说明：是否高亮当前聚焦的单元格（通常加边框或背景色）。
  - **mergeCell** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用单元格合并功能（需配合 colspan/rowspan 使用）。
  - **showEditableIcon** (`boolean`)
    - 默认值：`false`
    - 说明：是否在可编辑单元格旁显示编辑图标（如铅笔图标）。

**column** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **fitColumns** (`boolean`)
    - 默认值：`false`
    - 说明：是否自动调整列宽使表格填满容器，避免横向滚动条。
  - **fitMode** (`string`)
    - 默认值：`average`
    - 说明：自适应列宽模式：'average'（平均分配）、'expand'（扩展最后一列）、'percentage'（按比例）等。
  - **groups** (`array`)
    - 默认值：`[]`
    - 说明：列分组配置，支持多级表头。
  - **reorderColumn** (`boolean`)
    - 默认值：`false`
    - 说明：是否允许拖拽列头调整列顺序。
  - **resizeColumn** (`boolean`)
    - 默认值：`true`
    - 说明：(Schema 中无描述)
  - **resizeColumnOnDoubleClick** (`boolean`)
    - 默认值：`true`
    - 说明：是否支持双击列头自动适配内容宽度。

**command** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用命令列（如编辑、删除按钮列）。
  - **commands** (`array`)
    - 默认值：`[]`
    - 说明：(Schema 中无描述)
  - **commandColumnWidth** (`number`)
    - 默认值：`120`
    - 说明：命令列的固定宽度（单位：像素）。
  - **onClickDeleteCommand** (`string`)
    - 默认值：`""`
    - 说明：删除/编辑命令按钮点击时触发的事件处理器函数名（字符串形式，绑定 ViewModel 方法）。
  - **onClickEditCommand** (`string`)
    - 默认值：`""`
    - 说明：删除/编辑命令按钮点击时触发的事件处理器函数名（字符串形式，绑定 ViewModel 方法）。

**contextMenu** (`object`)
- 无默认值
- 说明：是否启用右键上下文菜单。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用右键上下文菜单。

**customizaiton** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enableScheme** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用主题/方案切换功能。
  - **enableSetting** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用个性化设置面板（如保存列布局）。

**edit** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **mode** (`string`)
    - 默认值：`cell`
    - 可选值：`cell` | `row` | `card`
    - 说明：编辑模式：'cell'（单元格编辑）、'row'（整行编辑）、'card'（卡片编辑）。
  - **selectOnEditing** (`boolean`)
    - 默认值：`false`
    - 说明：编辑时是否自动选中文本内容。
  - **onAppendRow** (`string`)
    - 默认值：`""`
    - 说明：新增行前触发的回调函数名。
  - **onBeforeEdit** (`string`)
    - 默认值：`""`
    - 说明：开始编辑前触发的回调函数名。

**filter** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用筛选功能。
  - **filterStyle** (`string`)
    - 默认值：`filter-column`
    - 可选值：`filter-column` | `filter-row`
    - 说明：筛选控件风格，'filter-column'（列头筛选）或 'filter-row'（专用筛选行）。
  - **mode** (`string`)
    - 默认值：`server`
    - 可选值：`client` | `server`
    - 说明：'client'（前端筛选）或 'server'（后端筛选）。
  - **showSummary** (`boolean`)
    - 默认值：`true`
    - 说明：是否显示筛选条件摘要栏。
  - **onFilterChange** (`string`)
    - 默认值：`""`
    - 说明：筛选条件变更时触发的回调函数名。

**footer** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用页脚区域。
  - **customFooterStyle** (`object`)
    - 无默认值
    - 说明：自定义页脚样式对象。
  - **footerDataCommand** (`string`)
    - 默认值：`""`
    - 说明：获取页脚数据的命令名。
  - **footerDataFrom** (`string`)
    - 默认值：`client`
    - 说明：页脚数据来源（'client' 或 'server'）。
  - **footerHeight** (`number`)
    - 默认值：`29`
    - 说明：页脚高度（像素）。
  - **footerPosition** (`string`)
    - 默认值：`bottom`
    - 说明：页脚位置（如 'bottom'）。
  - **footerTemplate** (`string`)
    - 默认值：`""`
    - 说明：页脚自定义模板字符串。

**group** (`object`)
- 无默认值
- 说明：是否启用数据分组。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用数据分组。
  - **customGroupRow** (`object`)
    - 无默认值
    - 说明：自定义分组行内容与样式。
  - **customGroupRowStyle** (`object`)
    - 无默认值
    - 说明：自定义分组行内容与样式。
  - **customSummaryStyle** (`object`)
    - 无默认值
    - 说明：自定义分组行内容与样式。
  - **groupColSpan** (`number`)
    - 默认值：`1`
    - 说明：分组行合并列数。
  - **groupFields** (`array`)
    - 默认值：`[]`
    - 说明：分组依据字段数组。
  - **showGroupedColumn** (`boolean`)
    - 默认值：`true`
    - 说明：是否在表格中显示被分组的列。
  - **showGroupPanel** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示分组配置面板。
  - **showSummary** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示分组合计行。
  - **summaryPosition** (`string`)
    - 默认值：`separate`
    - 可选值：`separate` | `merge-to-group`
    - 说明：合计行位置（'separate' 独立行 或 'merge-to-group' 合并到分组行）。
  - **disableGroupOnEditing** (`boolean`)
    - 默认值：`true`
    - 说明：编辑时是否禁用分组。
  - **expandGroupRows** (`boolean`)
    - 默认值：`true`
    - 说明：是否默认展开所有分组。

**header** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **wrapHeadings** (`boolean`)
    - 默认值：`false`
    - 说明：是否允许列标题文字折行显示。

**pagination** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用分页。
  - **disablePagination** (`string`)
    - 默认值：`""`
    - 说明：禁用分页的条件表达式（字符串）。
  - **contentTemplate** (`string`)
    - 默认值：`""`
    - 说明：分页区域自定义模板。
  - **index** (`number`)
    - 默认值：`1`
    - 说明：当前页码。
  - **mode** (`string`)
    - 默认值：`server`
    - 可选值：`server` | `client`
    - 说明：'server' 或 'client' 分页模式。
  - **showGoto** (`boolean`)
    - 默认值：`false`
    - 说明：控制分页控件各部分显示。
  - **showIndex** (`boolean`)
    - 默认值：`true`
    - 说明：控制分页控件各部分显示。
  - **showLimits** (`boolean`)
    - 默认值：`false`
    - 说明：控制分页控件各部分显示。
  - **showPageInfo** (`boolean`)
    - 默认值：`true`
    - 说明：控制分页控件各部分显示。
  - **size** (`number`)
    - 默认值：`20`
    - 说明：每页记录数。
  - **sizeLimits** (`array`)
    - 默认值：`[10, 20, 30, 50, 100]`
    - 说明：可选每页记录数数组。
  - **onPageChange** (`string`)
    - 默认值：`""`
    - 说明：页码/页大小变更回调函数名。
  - **onPageSizeChange** (`string`)
    - 默认值：`""`
    - 说明：页码/页大小变更回调函数名。

**row** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **customRowStyle** (`object`)
    - 无默认值
    - 说明：自定义行样式函数。
  - **disable** (`object`)
    - 无默认值
    - 说明：禁用行选中的判断函数。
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
    - 默认值：`false`
    - 说明：是否显示行号列。
  - **heading** (`string`)
    - 默认值：`序号`
    - 说明：行号列标题。
  - **width** (`number`)
    - 默认值：`36`
    - 说明：行号列宽度。
  - **onClickRow** (`string`)
    - 默认值：`""`
    - 说明：行号列点击/双击事件回调函数名。
  - **onDoubleClickRow** (`string`)
    - 默认值：`""`
    - 说明：行号列点击/双击事件回调函数名。

**selection** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enableSelectRow** (`boolean`)
    - 默认值：`true`
    - 说明：允许选中行
  - **enable** (`boolean`)
    - 默认值：`true`
    - 说明：是否启用选择功能（总开关）。
  - **checkOnSelect** (`boolean`)
    - 默认值：`false`
    - 说明：控制勾选框与行选中的联动行为。
  - **clearSelectionOnEmpty** (`boolean`)
    - 默认值：`true`
    - 说明：空白处点击是否清空选中。
  - **customSelectionItem** (`object`)
    - 无默认值
    - 说明：自定义选中项渲染。
  - **focusSelection** (`string`)
    - 默认值：`current`
    - 可选值：`current` | `all`
    - 说明：选中范围（'current' 当前页 或 'all' 全部数据）。
  - **keepSelectingOnClick** (`boolean`)
    - 默认值：`true`
    - 说明：点击/翻页时是否保持选中状态。
  - **keepSelectingOnPaging** (`boolean`)
    - 默认值：`true`
    - 说明：点击/翻页时是否保持选中状态。
  - **multiSelect** (`boolean`)
    - 默认值：`false`
    - 说明：是否允许多选。
  - **selectionMode** (`string`)
    - 默认值：`default`
    - 说明：选择模式（如 'default'）。
  - **selectOnCheck** (`boolean`)
    - 默认值：`false`
    - 说明：控制勾选框与行选中的联动行为。
  - **selectOnEditing** (`boolean`)
    - 默认值：`false`
    - 说明：编辑时是否自动选中行。
  - **showCheckbox** (`boolean`)
    - 默认值：`false`
    - 说明：控制复选框、全选框、选中状态列的显示。
  - **showCheckAll** (`boolean`)
    - 默认值：`false`
    - 说明：控制复选框、全选框、选中状态列的显示。
  - **showSelection** (`boolean`)
    - 默认值：`false`
    - 说明：控制复选框、全选框、选中状态列的显示。
  - **onBeforeSelect** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onBeforeUnCheck** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onBeforeUnSelect** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onCheckAll** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onChecked** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onSelectionChange** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onUnCheckAll** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onUnChecked** (`string`)
    - 默认值：`""`
    - 说明：选中状态变更时的回调函数名。
  - **onCheckedChange** (`string`)
    - 无默认值
    - 说明：选中状态变更时的回调函数名。

**sort** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用排序。
  - **fields** (`array`)
    - 默认值：`[]`
    - 说明：默认排序字段数组。
  - **mode** (`string`)
    - 默认值：`client`
    - 可选值：`client` | `server`
    - 说明：'client' 或 'server' 排序模式。
  - **multiSort** (`boolean`)
    - 默认值：`false`
    - 说明：是否允许多列排序。

**summary** (`object`)
- 无默认值
- 说明：是否启用合计行。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用合计行。
  - **customSummaryStyle** (`object`)
    - 无默认值
    - 说明：自定义合计行样式。
  - **groupFields** (`array`)
    - 默认值：`[]`
    - 说明：合计依据字段。
  - **mode** (`string`)
    - 默认值：`client`
    - 可选值：`client` | `server`
    - 说明：合计计算模式（'client' 或 'server'）。
  - **position** (`string`)
    - 默认值：`bottom`
    - 可选值：`bottom` | `top` | `both`
    - 说明：合计行位置（'bottom', 'top', 'both'）。

**toolbar** (`object`)
- 无默认值
- 说明：是否启用工具栏区域（通常位于表格顶部，放置新增、导出等按钮）。
- 子属性：
  - **enable** (`boolean`)
    - 默认值：`false`
    - 说明：是否启用工具栏区域（通常位于表格顶部，放置新增、导出等按钮）。

**visualization** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **autoHeight** (`boolean`)
    - 默认值：`false`
    - 说明：是否根据内容自动调整高度。
  - **emptyDataHeight** (`number`)
    - 默认值：`36`
    - 说明：空数据时占位高度。
  - **emptyTemplate** (`string`)
    - 默认值：`""`
    - 说明：空数据时显示的模板。
  - **maxHeight** (`number`)
    - 默认值：`300`
    - 说明：最大高度（超出则出现滚动条）。
  - **scrollBarShowMode** (`string`)
    - 默认值：`auto`
    - 说明：滚动条显示模式（如 'auto'）。
  - **showBorder** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示组件外边框。
  - **showScrollArrow** (`boolean`)
    - 默认值：`false`
    - 说明：是否显示滚动箭头。
  - **striped** (`boolean`)
    - 默认值：`true`
    - 说明：是否启用斑马纹（同 showStripe，可能存在冗余）。
  - **useBlankWhenDataIsEmpty** (`boolean`)
    - 默认值：`false`
    - 说明：数据为空时是否显示空白而非提示。

**onSelectionChange** (`string`)
- 默认值：`""`
- 说明：行切换事件

## 技术规范
- Schema ID: https://farris-design.gitee.io/tree-grid.schema.json
- 必填字段: ["id", "type", "columns"]
- 组件类型: object