<!-- Source: references/data-grid/index.md -->

# 参考文档：index

# Data Grid 表格

Data Grid 是展示数据的表格组件，提供分页展示数据，在单元格中编辑数据的功能。

## 基本用法

:::vdemo

```vue
{demos/data-grid/basic.vue}
```

:::

## 禁用

:::vdemo

```vue
{demos/data-grid/disable.vue}
```

:::

## 尺寸

:::vdemo

```vue
{demos/data-grid/change_size.vue}
```

:::

## 行号

:::vdemo

```vue
{demos/data-grid/row_number.vue}
```

:::

## 分页

:::vdemo

```vue
{demos/data-grid/pagination.vue}
```

:::


## 按钮操作列

:::vdemo

```vue
{demos/data-grid/command_option.vue}
```

:::

## 自定义行列

:::vdemo

```vue
{demos/data-grid/cell_custom.vue}
```

:::

## 单元格模板

:::vdemo

```vue
{demos/data-grid/cell_template.vue}
```

:::

## 合计行

:::vdemo

```vue
{demos/data-grid/summary.vue}
```

:::

## 固定列

:::vdemo

```vue
{demos/data-grid/fixed_column.vue}
```

:::

## 表头分组

:::vdemo

```vue
{demos/data-grid/header-group.vue}
```

:::

## 数据分组

:::vdemo

```vue
{demos/data-grid/group_local_data.vue}
```

:::


## 启用选择行

:::vdemo

```vue
{demos/data-grid/select_on_click.vue}
```

:::

## 勾选复选框选择行

:::vdemo

```vue
{demos/data-grid/select_on_check.vue}
```

:::

## 多选模式

:::vdemo

```vue
{demos/data-grid/selection_mode.vue}
```

:::

## 设置选中数据

:::vdemo

```vue
{demos/data-grid/set_selection_values.vue}
```

:::

## 显示全选

:::vdemo

```vue
{demos/data-grid/show_select_all.vue}
```

:::


## 显示边框

:::vdemo

```vue
{demos/data-grid/show_border.vue}
```

:::

## 显示配置按钮

:::vdemo

```vue
{demos/data-grid/show_setting.vue}
```

:::

## 显示滚动条

:::vdemo

```vue
{demos/data-grid/fit.vue}
```

:::

## 显示条纹

:::vdemo

```vue
{demos/data-grid/show_stripe.vue}
```

:::

## 行编辑

:::vdemo

```vue
{demos/data-grid/edit_local_data.vue}
```

:::

## 单元格编辑

:::vdemo

```vue
{demos/data-grid/cell_edit.vue}
```

:::

## 绑定数据

:::vdemo

```vue
{demos/data-grid/binding_data.vue}
```

:::

## 设置列

:::vdemo

```vue
{demos/data-grid/column.vue}
```

:::

## 自适应列宽

:::vdemo

```vue
{demos/data-grid/fit_columns.vue}
```

:::

## 加载中

:::vdemo

```vue
{demos/data-grid/loading.vue}
```

:::

## 空数据

:::vdemo

```vue
{demos/data-grid/empty_content.vue}
```

:::

## 增加和删除操作

:::vdemo

```vue
{demos/data-grid/operation_data.vue}
```

:::

## 选中和取消选中行操作

:::vdemo

```vue
{demos/data-grid/select_and_unselect.vue}
```

:::


## DataGrid

| 属性名     | <div style="width:200px">类型</div>                 | 默认值    | 说明                 |
| :---------------------- | :------------------------------- | :--------: | :------------------- |
| data         | `array`               | --        | 绑定的数据源   |
| columns      | array<[DataGridColumn](#datagridcolumn)>               | --        | 列集合        |
| disabled    | `boolean`              | false     | 禁用 |
| editable       | `boolean`   | false   | 允许编辑             |
| fit       | `boolean`   | false   | 适配父组件尺寸             |
| height       | `number`   | -   | 高度             |
| width       | `number`   | -   | 宽度             |
| minHeight       | `number`   | 300   | 最小高度             |
| minWidth       | `number`   | 400   | 最小宽度             |
| idField       | `string`   | id   | 行记录的标识属性名             |
| mergeCell       | `boolean`   | false   | 纵向合并具有相同值的单元格    |
| showFooter       | `boolean`   | false   | 显示底部面板             |
| showHeader       | `boolean`   | true   | 显示顶部面板             |
| showScrollBar       | `boolean`   | auto   | 显示滚动条             |
| showSetting       | `boolean`   | false   | 显示列设置按钮             |
| showBorder       | `boolean`   | false   | 显示边框             |
| showStripe       | `boolean`   | false   | 显示条纹，也叫斑马线样式             |
| virtualized       | `boolean`   | true   | 启用虚拟渲染             |
| columnOption  | [ColumnOptions](#columnoptions)   | `{fitColumns: false,fitMode: 'none'}`         |      列布局配置         |
| commandOption  | [CommandOptions](#commandoptions)   | `{enable: false,commands: []}`         |      列配置         |
| editOption  | [EditOptions](#editoptions)   | `{ selectOnEditing: false, editMode:'cell' }`         |      编辑配置
| pagination       | [PaginatonOptions](#paginatonoptions)   | `{enable:false,size:20}`   | 分页配置            |
| rowNumber       | [RowNumberOptions](#rownumberoptions)   | `{enable: true,width: 32,heading:'序号'}`   | 行号配置  |
| rowOption       | [RowOptions](#rowoptions)   | `{wrapContent: false, height: 28}`   | 行配置，height和wrapContent属性暂不生效      |
| selection       | [SelectionOptions](#selectionoptions)   | `{enableSelectRow: true,multiSelect: false,multiSelectMode: 'DependOnCheck',showCheckbox: false,showSelectAll: false}`   | 选中行配置             |
| summary       | [SummaryOptions](#summaryoptions)   | {enable: true, groupFields: ['numericField1', 'numericField2']}   | 合计配置     |
| group       | [GroupOptions](#groupoptions)   |  {enable: false, groupFields: [],showGroupPanel: false, showSummary: false}  | 数据分组     |
| newDataItem        | `Object`          | `() => { }`   | 新增值,是个无参数函数，返回值是一个对象，该对象结构与data的每一项结构一致，但是不能是TreeNode类


## DataGridColumn

| 属性名     | 类型                   | 默认值    | 说明                 |
| :---------------------- | :------------- | :-------------------- | :------------------- |
| dataType         | `string`               | string        | 数据类型   |
| editor      | `EditorConfig`               | `{type: 'input-group'}`        | 编辑器配置        |
| field    | `string`              | --     | 列标识 |
| title       | `string`   | --   | 列标题             |
| width       | `number,string`   | 120   | 列宽度             |
| align       | `string`   | left   | 文本水平对齐方式，分为left,center,right三种            |
| valign       | `string`   | top   | 文本垂直对齐方式，分为top,middle,bottom三种             |
| fixed       | `string`   | false   | 是否固定列，分为left和right两种             |
| visible       | `boolean`   | true   | 是否显示             |
| readonly       | `boolean`   | false   | 是否只读             |
| showTips       | `boolean`   | false   | 鼠标移动至单元格后，显示悬浮消息             |
| sortable       | `boolean`   | false   | 是否排序             |
| resizable       | `boolean`   | true   | 是否伸缩             |
| filterable       | `boolean`   | false   | 是否筛选             |
| formatter(cell: VisualDataCell, visualDataRow: VisualData)     | `function`   | 无默认值，可选属性   | 格式化函数,函数返回值为VNode 或者string类型            |


## PaginatonOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:-------------------------- |
| enable  | `boolean` | false | 启用分页 |
| index  | `number` | 1 | 当前页码 |
| mode  | `string` | 'server' | 分页模式,'server'和'client'两种 |
| showGoto  | `boolean` | false | 显示页码输入框 |
| showIndex  | `boolean` | true | 显示页码 |
| showLimits  | `boolean` | false | 显示每页记录数 |
| showPageInfo  | `boolean` | false | 显示分页汇总信息 |
| size  | `number` | 20 | 默认每页记录数 |
| sizeLimits  | `array<number>` | [10, 20, 30, 50, 100] | 可选择的每页记录数据 |
| total  | `number` | 0 | 总记录数 |


## RowOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| customRowStyle(data:any)  | `function` | 空函数 | 自定义行样式函数，参数为行数据 |
| showHovering  | `boolean` | true | 鼠标滑过行效果 |

## ColumnOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| fitColumns  | `boolean` | false | 自动列宽。设为true后，所有列将填满表格并不会出现横向滚动条。 |
| fitMode  | `string` | average | 自动适配列宽度模式,'none'或'average'或'expand'或'percentage' |
| groups  | `array<ColumnGroupItem>` | [] | 分组, ColumnGroupItem结构是field（列标识）,title（标题）和group（ColumnGroupItem结构）|
| reorderColumn  | `boolean` | false | 允许拖动表头改变列显示顺序 |


## SelectionOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| checkOnSelect  | `boolean` | false | 用多选且显示checkbox, 选中行后勾选前面的checkbox |
| clearSelectionOnEmpty  | `boolean` | true | 当数据源为空时，清空已选记录 |
| keepSelectingOnClick  | `boolean` | true | 允许重复点击行是保留选中状态 |
| selectOnCheck  | `boolean` | false | 启用多选且显示checkbox, 勾选后并且选中行 |
| enableSelectRow  | `boolean` | true | 允许选中行 |
| multiSelect  | `boolean` | false | 启用多选 |
| showCheckbox  | `boolean` | false | 每行前边显示复选框 |
| showSelectAll  | `boolean` | false | 显示全选复选框 |

## SummaryOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| enable  | `boolean` | false | 启用合计行 |
| customSummaryStyle  | `function` | () => {} | 合计行自定义样式，对启用合计行模板无效 |
| groupFields  | `array<string>` | [] | 分组合计字段 |
| mode  | `string` | client | 合计交互模式，可以选择client和server两个值 |
| position  | `string` | false | 合计行显示位置，可以选择bottom、top和both三个值 |

## CommandOptions
| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| enable  | `boolean` | false | 启用操作列 |
| commands  | `array<ColumnCommand>` | - | 操作列命令集合 |

## ColumnCommand
| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| type  | `string` | - | 类型，与button组件type一致 |
| text  | `string` | - | 名称 |
| command  | `string` | - | 四种类型，编辑（edit）、删除（remove）、确定（accept）、取消（cancel） |
| hidden  | `boolean` | false | 是否隐藏 |
| icon  | `string` | - | 图标类选择器名称， 如f-icon |
| onClick  | `function` | - | 触发事件 |

 
<!-- ## SortOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| enable  | `boolean` | false | 启用排序 |
| fields  | `array<string>` | - | 排序字段集合 |
| mode  | `string` | client | 合计交互模式，可以选择client和server两个值 |
| multiSort  | `boolean` | false | 多列排序 | -->


## RowNumberOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| enable  | `boolean` | false | 启用行号 |
| heading  | `string`  | 序号 | 双击行事件 |
| width  | `number` | 36 | 行号宽度 |

## EditOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| selectOnEditing  | `boolean` | false | 编辑时选中文本 |
| editMode  | `string`  | cell | 单元格编辑cell或者行编辑row |


## GroupOptions

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| enable  | `boolean` | false | 启用数据分组 |
| groupFields  | `array<string>`  | [] | 行数据分组字段；多字段分组以英文逗号分隔 |
| showGroupedColumn  | `boolean`  | true | 在DataGrid中显示被分组的列 |
| showGroupPanel  | `boolean`  | false | 显示分组面板 |
| showSummary  | `boolean`  | false | 启用合计行 |
| customSummaryStyle  | `function`  | () => {} | 自行分组合计行样式 |
| customGroupRowStyle  | `function`  | () => {} | 自定义分组行样式 |
| customGroupRow  | `function`  | () => {} | 自定义分组合计内容 |

## DataGrid Event

| 事件名 | 参数                | 说明         |
| :----- | :------------------ | :----------- |
| clickRow  | `Function(index,dataItem)` | 点击行事件 |
| doubleClickRow  | `Function(index,dataItem)` | 双击行事件 |
| selectionChange  | `Function(selectedRawList)` | 已选数据切换事件 |
| unSelectItem  | `Function(unSelectedData)` | 取消选中行事件 |
| endEditCell  | `Function({editingCell,editingRow,newValue,oldValue,column,editorContext})` | 结束编辑事件 |
| enterUpInLastCell  | `Function()` | 进入最后一个单元格事件 |
| changed  | `Function({pageIndex,pageSize})` | 表格变化事件，目前仅支持分页变化回调 |


## DataGrid API
有些场景下，需要主动触发组件API来实现数据或模板的更新，比如更新数据、更新列对象等，以下是data grid组件实例的方法
| 方法名 | 参数                | 说明         |
| :----- | :------------------ | :----------- |
| updateDataSource  | `data: Record<string, any>[]` | 更新数据 |
| updateColumns  | `columns: DataColumn[]` | 更新列 |
| selectItemByIds  | `dataItemIds: string[]` | 选中行 |
| unSelectItemByIds  | `dataItemIds: string[]` | 取消选中行 |
| clearSelection  | `无` | 清空选中行 |
| updatePagination  | pageOptions: Partial<[PaginatonOptions](#pagination)> | 更新分页信息，多用于服务端分页 |
| endEditCell  | `无` | 结束单元格编辑 |
| editDataItem  | `visualDataRow: VisualData` | 编辑行 |
| removeDataItem  | `dataIndex: number` | 根据索引删除行 |
| removeDataItemById  | `dataItemId: string` | 根据标识删除行 |

## 插槽

::: tip
暂无内容
:::



