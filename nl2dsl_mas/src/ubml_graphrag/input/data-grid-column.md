# 数据表格列 (data-grid-column)

## 属性说明

**id** (`string`)  
- 默认值：`""`  
- 说明：The unique identifier for a data-grid-column  
- 必填  

**type** (`string`)  
- 默认值：`"data-grid-column"`  
- 说明：The type string of data-grid-column component  
- 必填  

**allowGrouping** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许该列参与分组，默认为 true。  

**colspan** (`number`)  
- 默认值：无  
- 说明：当前列在表头中横向合并的单元格数量，默认为 1。  

**dataType** (`string`)  
- 默认值：无  
- 说明：列对应数据的类型（如 string、number、date 等），用于格式化与编辑器选择。  

**editor** (`object`)  
- 默认值：`{}`  
- 说明：配置该列使用的编辑器，类型为 EditorConfig 对象，默认为空对象。  

**field** (`string`)  
- 默认值：无  
- 说明：绑定的数据字段名，用于从数据源中读取/写入值。  

**filterable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许对该列启用筛选功能，默认为 true。  

**fixed** (`string`)  
- 默认值：无  
- 说明：是否固定列位置，可选值为 'left'（左固定）或 'right'（右固定）。  
- 可选值：`left` | `right`  

**align** (`string`)  
- 默认值：`"left"`  
- 说明：单元格内文本的水平对齐方式，默认为 'left'，可选 'center'、'right'。  
- 可选值：`left` | `center` | `right`  

**halign** (`string`)  
- 默认值：`"left"`  
- 说明：列标题的水平对齐方式，默认为 'left'，可选 'center'、'right'。  
- 可选值：`left` | `center` | `right`  

**title** (`string`)  
- 默认值：无  
- 说明：列的显示标题文本。  

**readonly** (`boolean`)  
- 默认值：`true`  
- 说明：该列是否为只读状态，默认为 true（注意：此默认值可能需根据业务调整）。  

**resizable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许用户调整该列宽度，默认为 true。  

**rowspan** (`number`)  
- 默认值：无  
- 说明：当前列在表头中纵向合并的单元格数量（注：props 中类型误写为 Boolean，应为 Number；schema 正确为 number）。  

**showTips** (`boolean`)  
- 默认值：`true`  
- 说明：鼠标悬停时是否显示单元格内容提示，默认为 true。  

**sort** (`string`)  
- 默认值：`"none"`  
- 说明：当前列的排序方向，可选 'asc'（升序）、'desc'（降序）或 'none'（无排序），默认为 'none'。  
- 可选值：`asc` | `desc` | `none`  

**sortable** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许对该列进行排序，默认为 true。  

**sortOrder** (`number`)  
- 默认值：无  
- 说明：排序优先级数值，数值越小排序越靠前，用于多列排序场景。  

**tipMode** (`string`)  
- 默认值：无  
- 说明：单元格提示显示模式：'allways' 表示始终显示提示，'auto' 表示仅当内容溢出时显示。  
- 可选值：`allways` | `auto`  

**valign** (`string`)  
- 默认值：`"middle"`  
- 说明：单元格内容的垂直对齐方式，默认为 'middle'，可选 'top'、'bottom'。  
- 可选值：`top` | `middle` | `bottom`  

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：该列是否可见，默认为 true。  

**width** (`number`)  
- 默认值：`120`  
- 说明：列的初始宽度（单位：像素），默认为 120。  

## 技术规范
- Schema ID: https://farris-design.gitee.io/data-grid-column.schema.json
- 必填字段: `id`, `type`
- 组件类型: object