# Lookup 参照数据选择组件 (lookup)

Lookup 组件用于帮助用户从已有数据中进行选择，支持多种展示模式（如列表、树表、双列表等）、单选/多选、搜索、分页等功能。

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"lookup"`  
- 必填  
- 说明：组件类型字符串，固定为 `"lookup"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置。
  - **class** (`string`)：CSS 类名
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置。

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许编辑输入框内容。

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接标签。

**label** (`string`)  
- 默认值：`"帮助"`  
- 说明：组件标签文本。

**lableWidth** (`number`)  
- 默认值：无  
- 说明：标签宽度（单位：px）。

**placeholder** (`string`)  
- 默认值：`"请选择"`  
- 说明：输入框占位提示文本。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否必填。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：Tab 键索引。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`left` | `middle` | `right`  
- 说明：文本对齐方式。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

**textField** (`string`)  
- 默认值：`""`  
- 说明：用于显示的文本字段名。

**mappingFields** (`object`)  
- 默认值：`{}`  
- 说明：字段映射关系对象。

**uri** (`string`)  
- 默认值：`""`  
- 说明：数据源 URI 地址。

**dataSource** (`object`)  
- 默认值：`null`  
- 说明：本地或远程数据源配置。

**displayType** (`string`)  
- 默认值：`"list"`  
- 说明：数据显示类型。常见值包括：
  - `"list"`：普通列表
  - `"treelist"`：树形列表
  - `"navlist"`：双列表（导航+列表）
  - `"navtreelist"`：左树右列表

**onUpdate:dataMapping** (`object`)  
- 默认值：`null`  
- 说明：数据映射更新回调配置。

**onClear** (`object`)  
- 默认值：`null`  
- 说明：清除操作回调配置。

**context** (`object`)  
- 默认值：`null`  
- 说明：上下文数据。

**enableToSelect** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用选择功能。

**idValue** (`string`)  
- 默认值：`""`  
- 说明：当前选中项的 ID 值。

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选。

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选时多个值之间的分隔符。

**fitColumns** (`boolean`)  
- 默认值：`true`  
- 说明：是否自动调整列宽。

**enableFavorite** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用收藏功能。

**enableUserData** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用用户数据功能。

**showSelections** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示已选项。

**treeToList** (`boolean`)  
- 默认值：`false`  
- 说明：是否将树结构扁平化为列表。

**navTreeToList** (`boolean`)  
- 默认值：`false`  
- 说明：导航树是否转为列表。

**showNavigation** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示导航区域。

**dictPicking** (`object`)  
- 默认值：`null`  
- 说明：打开参照窗口前触发的事件处理器。

**dictPicked** (`object`)  
- 默认值：`null`  
- 说明：确认选择后触发的事件处理器。

**enableSearchBar** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示搜索栏。

**searchAnyField** (`boolean`)  
- 默认值：`true`  
- 说明：是否在任意字段中搜索。

**dialog** (`object`)  
- 默认值：`null`  
- 说明：弹窗配置项，参考 Dialog 组件属性。

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：标识字段名称。

**pagination** (`object`)  
- 默认值：`null`  
- 说明：分页配置，参考表格组件的 pagination 属性。

**allowFreeInput** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许自由输入（非下拉选项内容）。

**loadTreeDataType** (`string`)  
- 默认值：`"default"`  
- 说明：树形数据加载类型。

**onlySelectLeaf** (`boolean`)  
- 默认值：`"default"`（注意：此处 Schema 中默认值为字符串 `"default"`，实际应为布尔值）  
- 说明：是否仅允许选择叶子节点。

**enableFullTree** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用完整树结构加载。

**beforeLoadData** (`object`)  
- 默认值：`null`  
- 说明：数据加载前触发的事件处理器。

**beforeSelectData** (`object`)  
- 默认值：`null`  
- 说明：数据选择确认前触发的事件处理器。

**enableCascade** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用级联选择。

**showCascadeControl** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示级联控制按钮。

**cascadeItems** (`object`)  
- 默认值：`{ "both": true, "up": true, "down": true, "disable": true }`  
- 说明：级联项配置。

**cascadeStatus** (`string`)  
- 默认值：`"both"`  
- 说明：级联状态。

**expandLevel** (`number`)  
- 默认值：`0`  
- 说明：默认展开层级。

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示清除按钮。

**enableTitle** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用标题。

## 使用场景

- **基本用法**：标准参照选择
- **树表模式**：适用于具有层级结构的数据选择
- **多选**：支持一次选择多个条目
- **双列表**：左侧导航 + 右侧详情列表
- **左树右列表**：左侧树形导航 + 右侧平铺列表
- **打开隐藏帮助**：通过代码主动触发参照弹窗

## 示例与演示

- `{demos/lookup/basic.vue}`
- `{demos/lookup/lookup-tree.vue}`
- `{demos/lookup/multi-select.vue}`
- `{demos/lookup/list-list.vue}`
- `{demos/lookup/tree-list.vue}`
- `{demos/lookup/open-hidden-lookup.vue}`

## 事件

- **dictPicking**：帮助窗口打开前事件
- **dictPicked**：帮助窗口选择完成后事件
- **beforeSelectData**：数据选择确认前事件
- **beforeLoadData**：数据加载前事件

> 注：参考文档中还提到了以下事件，但未在 Schema 中定义，可能由运行时框架补充：
> - `dialogClosed`
> - `search`
> - `pageIndexChanged`
> - `pageSizeChanged`
> - `navSelectionsChanged`

## 实例方法

- **openDialog()**：手动打开参照选择弹窗

## 技术规范

- Schema ID: `https://farris-design.gitee.io/lookup.schema.json`
- 必填字段: `["type"]`
- 组件类型: `object`
- 忽略字段（不影响核心逻辑）: `["id", "appearance", "binding", "visible"]`