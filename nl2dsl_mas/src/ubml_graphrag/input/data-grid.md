# Data Grid 表格组件

Data Grid 是 Farris Design 提供的用于展示和操作结构化数据的表格组件，支持分页、编辑、排序、筛选、分组、合计、自定义模板等丰富功能。

---

## 基础信息

- **组件 ID**：`data-grid`
- **类型标识**：`type: "data-grid"`
- **必填字段**：`id`、`type`、`columns`
- **数据源绑定**：通过 `dataSource` 属性指定（字符串形式，通常为状态路径或变量名）

---

## 属性说明

### 核心配置

**id** (`string`)  
- 必填  
- 说明：组件唯一标识符

**type** (`string`)  
- 默认值：`"data-grid"`  
- 说明：组件类型标识

**dataSource** (`string`)  
- 默认值：`""`  
- 说明：绑定的数据源路径（如 `"state.list"`）

**columns** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：列定义数组，每项为 [DataGridColumn](#datagridcolumn) 结构

**identifyField** (`string`)  
- 说明：行记录的唯一标识字段名（对应参考文档中的 `idField`）

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示组件

---

### 外观与布局

**appearance** (`object`)  
- 默认值：`{}`  
- 包含：
  - `class`: 自定义 CSS 类名
  - `style`: 内联样式字符串

**fit** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动适配父容器尺寸（参考文档中对应“显示滚动条”场景）

**size** (`object`)  
- 默认值：`null`  
- 包含：
  - `width`: 宽度（number）
  - `height`: 高度（number）

**visualization** (`object`)  
- 控制视觉表现：
  - `autoHeight`: 自动高度（默认 `false`）
  - `emptyDataHeight`: 空数据时高度（默认 `36`）
  - `emptyTemplate`: 空数据模板（字符串）
  - `maxHeight`: 最大高度（默认 `300`）
  - `scrollBarShowMode`: 滚动条显示模式（默认 `"auto"`）
  - `showBorder`: 显示边框（默认 `false`）⚠️ 与顶层 `showBorder` 冲突
  - `showScrollArrow`: 显示滚动箭头（默认 `false`）
  - `striped`: 显示条纹（斑马线）（默认 `true`）⚠️ 与顶层 `showStripe` 功能重复
  - `useBlankWhenDataIsEmpty`: 数据为空时使用空白占位（默认 `false`）

> ⚠️ **注意**：顶层属性 `showBorder` 和 `showStripe` 与 `visualization` 中同名属性存在重复定义，建议以顶层为准。

---

### 显示控制

**showStripe** (`boolean`)  
- 默认值：`true`  
- 说明：启用斑马线样式（条纹行）

**showBorder** (`boolean`)  
- 默认值：`false`  
- 说明：显示表格边框

**showSetting** (`boolean`)  
- 默认值：`false`  
- 说明：显示列配置按钮（列显隐、顺序调整等）

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：禁用整个表格（不可交互）

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许编辑（全局开关）

**fieldEditable** (`boolean`)  
- 默认值：`false`  
- 说明：是否可编辑（语义同 `editable`，疑似冗余）

---

### 行号配置（rowNumber）

**enable** (`boolean`)  
- 默认值：`true`

**heading** (`string`)  
- 默认值：`"序号"`

**width** (`number`)  
- 默认值：`36`

**showEllipsis** (`boolean`)  
- 默认值：`true`  
- 说明：内容溢出时显示省略号

---

### 行配置（row）

**height** (`number`)  
- 默认值：`30`

**showHovering** (`boolean`)  
- 默认值：`true`  
- 说明：鼠标悬停高亮效果

**wrapContent** (`boolean`)  
- 默认值：`false`  
- 说明：单元格内容换行

**customRowStyle** (`object`)  
- 说明：自定义行样式（函数形式，参考文档）

---

### 列配置（column）

**fitColumns** (`boolean`)  
- 默认值：`false`  
- 说明：自动填充宽度，避免横向滚动

**fitMode** (`string`)  
- 默认值：`"average"`  
- 可选值：`"average"`（平均分配）等

**groups** (`array`)  
- 默认值：`[]`  
- 说明：表头分组配置

**reorderColumn** (`boolean`)  
- 默认值：`false`  
- 说明：允许拖拽调整列顺序

**resizeColumn** (`boolean`)  
- 默认值：`true`  
- 说明：允许手动调整列宽

**resizeColumnOnDoubleClick** (`boolean`)  
- 默认值：`true`  
- 说明：双击列边界自动适应内容宽度

---

### 编辑配置（edit）

**mode** (`string`)  
- 默认值：`"cell"`  
- 可选值：`"cell"` | `"row"` | `"card"`

**selectOnEditing** (`boolean`)  
- 默认值：`false`  
- 说明：进入编辑时自动选中文本

**onAppendRow** (`string`)  
- 默认值：`""`  
- 说明：追加行时的回调函数名（字符串引用）

**onBeforeEdit** (`string`)  
- 默认值：`""`  
- 说明：编辑前校验回调

---

### 选择配置（selection）

**enable** / **enableSelectRow** (`boolean`)  
- 默认值：`true`  
- 说明：允许行选中

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：启用多选

**showCheckbox** (`boolean`)  
- 默认值：`false`  
- 说明：显示复选框

**showSelectAll** (`boolean`)  
- 默认值：`false`  
- 说明：显示全选复选框

**keepSelectingOnPaging** (`boolean`)  
- 默认值：`true`  
- 说明：分页时保留已选项

**focusSelection** (`string`)  
- 默认值：`"current"`  
- 可选值：`"current"` | `"all"`

**checkOnSelect** / **selectOnCheck** (`boolean`)  
- 默认值：`false`  
- 说明：选中行与勾选框联动

**onSelectionChange** (`string`)  
- 默认值：`""`  
- 说明：选中变化事件回调（与顶层事件同名）

> 📝 **事件冲突提示**：`selection.onSelectionChange` 与顶层 `onSelectionChange` 功能重复，建议统一使用顶层事件。

---

### 分页配置（pagination）

**enable** (`boolean`)  
- 默认值：`false`

**mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`"server"` | `"client"`

**index** (`number`)  
- 默认值：`1`  
- 说明：当前页码

**size** (`number`)  
- 默认值：`20`  
- 说明：每页条数

**sizeLimits** (`array<number>`)  
- 默认值：`[10, 20, 30, 50, 100]`

**showGoto** / **showIndex** / **showLimits** / **showPageInfo** (`boolean`)  
- 控制分页控件各部分显示

**onPageChange** / **onPageSizeChange** (`string`)  
- 分页变化回调函数名

---

### 排序（sort）

**enable** (`boolean`)  
- 默认值：`false`

**mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`"client"` | `"server"`

**multiSort** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多列排序

**fields** (`array<string>`)  
- 默认值：`[]`  
- 说明：默认排序字段

---

### 筛选（filter）

**enable** (`boolean`)  
- 默认值：`false`

**filterStyle** (`string`)  
- 默认值：`"filter-column"`  
- 可选值：`"filter-column"` | `"filter-row"`

**mode** (`string`)  
- 默认值：`"server"`  
- 可选值：`"client"` | `"server"`

**showSummary** (`boolean`)  
- 默认值：`true`  
- 说明：显示筛选摘要

**onFilterChange** (`string`)  
- 筛选变化回调

---

### 合计（summary）

**enable** (`boolean`)  
- 默认值：`false`

**mode** (`string`)  
- 默认值：`"client"`  
- 可选值：`"client"` | `"server"`

**position** (`string`)  
- 默认值：`"bottom"`  
- 可选值：`"bottom"` | `"top"` | `"both"`

**groupFields** (`array<string>`)  
- 默认值：`[]`  
- 说明：参与合计的字段

**customSummaryStyle** (`object`)  
- 自定义合计行样式

---

### 数据分组（group）

**enable** (`boolean`)  
- 默认值：`false`

**groupFields** (`array<string>`)  
- 默认值：`[]`  
- 说明：分组字段

**showGroupPanel** (`boolean`)  
- 默认值：`false`  
- 说明：显示分组面板（拖拽分组）

**showSummary** (`boolean`)  
- 默认值：`false`  
- 说明：显示分组合计

**expandGroupRows** (`boolean`)  
- 默认值：`true`  
- 说明：默认展开分组

**disableGroupOnEditing** (`boolean`)  
- 默认值：`true`  
- 说明：编辑时禁用分组

---

### 操作列（command）

**enable** (`boolean`)  
- 默认值：`false`

**commands** (`array`)  
- 默认值：`[]`  
- 说明：操作按钮配置，每项为 [ColumnCommand](#columncommand)

**commandColumnWidth** (`number`)  
- 默认值：`120`

**onClickDeleteCommand** / **onClickEditCommand** (`string`)  
- 删除/编辑按钮点击回调

---

### 其他功能

**toolbar** (`object`)  
- `enable`: 是否显示工具栏（默认 `false`）

**contextMenu** (`object`)  
- `enable`: 是否启用右键菜单（默认 `false`）

**customizaiton** (`object`)  
- `enableScheme` / `enableSetting`: 启用个性化方案或设置（默认 `false`）

**header.wrapHeadings** (`boolean`)  
- 默认值：`false`  
- 说明：表头文字换行

**footer** (`object`)  
- 底部面板配置，含 `enable`、`footerTemplate`、`footerHeight` 等

---

## 事件

| 事件名 | 触发时机 | 参数说明 |
|--------|--------|--------|
| **onClickRow** | 行点击 | `(index, dataItem)` |
| **onSelectionChange** | 选中行变化 | `(selectedRawList)` |
| **onPageIndexChanged** | 页码切换 | `(pageIndex)` |
| **onPageSizeChanged** | 每页条数变化 | `(pageSize)` |

> 📝 参考文档中还提到 `doubleClickRow`、`endEditCell` 等事件，但 Schema 未定义，可能通过其他方式注册。

---

## 使用场景（演示示例）

以下功能均有对应演示文件：

- **基本用法**：`demos/data-grid/basic.vue`
- **禁用状态**：`demos/data-grid/disable.vue`
- **尺寸调整**：`demos/data-grid/change_size.vue`
- **行号显示**：`demos/data-grid/row_number.vue`
- **分页**：`demos/data-grid/pagination.vue`
- **操作列**：`demos/data-grid/command_option.vue`
- **自定义单元格**：`demos/data-grid/cell_custom.vue`
- **单元格模板**：`demos/data-grid/cell_template.vue`
- **合计行**：`demos/data-grid/summary.vue`
- **固定列**：`demos/data-grid/fixed_column.vue`
- **表头分组**：`demos/data-grid/header-group.vue`
- **数据分组**：`demos/data-grid/group_local_data.vue`
- **行选中**：`demos/data-grid/select_on_click.vue`
- **复选框选择**：`demos/data-grid/select_on_check.vue`
- **多选模式**：`demos/data-grid/selection_mode.vue`
- **设置选中项**：`demos/data-grid/set_selection_values.vue`
- **全选**：`demos/data-grid/show_select_all.vue`
- **边框**：`demos/data-grid/show_border.vue`
- **配置按钮**：`demos/data-grid/show_setting.vue`
- **适配滚动**：`demos/data-grid/fit.vue`
- **条纹样式**：`demos/data-grid/show_stripe.vue`
- **行编辑**：`demos/data-grid/edit_local_data.vue`
- **单元格编辑**：`demos/data-grid/cell_edit.vue`
- **数据绑定**：`demos/data-grid/binding_data.vue`
- **列配置**：`demos/data-grid/column.vue`
- **自适应列宽**：`demos/data-grid/fit_columns.vue`
- **加载状态**：`demos/data-grid/loading.vue`
- **空数据**：`demos/data-grid/empty_content.vue`
- **增删操作**：`demos/data-grid/operation_data.vue`
- **选中控制**：`demos/data-grid/select_and_unselect.vue`

---

## API 方法（组件实例）

可通过 ref 调用以下方法：

- `updateDataSource(data)`：更新数据
- `updateColumns(columns)`：更新列定义
- `selectItemByIds(ids)`：按 ID 选中行
- `unSelectItemByIds(ids)`：取消选中
- `clearSelection()`：清空选中
- `updatePagination(options)`：更新分页
- `endEditCell()`：结束编辑
- `editDataItem(row)`：编辑指定行
- `removeDataItem(index)`：按索引删除
- `removeDataItemById(id)`：按 ID 删除

---

## 插槽

暂不支持插槽。

---

> 💡 **提示**：实际使用时，请优先参考 Schema 定义的属性结构，部分参考文档中的属性（如 `minHeight`、`virtualized`）在 Schema 中未体现，可能已废弃或通过其他方式配置。