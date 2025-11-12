# Lookup 参照数据选择组件

Lookup 组件用于帮助用户从已有数据中进行选择，支持多种展示模式（列表、树表、双列表、左树右列表）、单选/多选、搜索、分页等功能，并提供丰富的事件与配置项以满足复杂业务场景。

---

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"lookup"`  
- 说明：组件类型字符串，固定为 `"lookup"`  
- 必填字段

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观样式配置对象  
  - **class** (`string`)：自定义 CSS 类名  
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（Schema 中未详细定义）

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许编辑输入内容

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接样式的标签

**label** (`string`)  
- 默认值：`"帮助"`  
- 说明：组件显示的标签文本

**lableWidth** (`number`)  
- 默认值：无  
- 说明：标签宽度（注意拼写应为 `labelWidth`）

**placeholder** (`string`)  
- 默认值：`"请选择"`  
- 说明：输入框占位提示文本

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可交互）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：HTML tabindex 属性值

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：文本对齐方式

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见

**textField** (`string`)  
- 默认值：`""`  
- 说明：用于显示文本的字段名（如 `'name'`）

**mappingFields** (`object`)  
- 默认值：`{}`  
- 说明：字段映射关系配置

**uri** (`string`)  
- 默认值：`""`  
- 说明：数据源接口地址

**dataSource** (`object`)  
- 默认值：`null`  
- 说明：本地或远程数据源对象

**displayType** (`string`)  
- 默认值：`"list"`  
- 说明：数据显示类型，可选值包括：
  - `"list"`：普通列表
  - `"treelist"`：树形列表
  - `"navlist"`：双列表（导航+详情）
  - `"navtreelist"`：左树右列表

**onUpdate:dataMapping** (`object`)  
- 默认值：`null`  
- 说明：数据映射更新回调（通常为函数）

**onClear** (`object`)  
- 默认值：`null`  
- 说明：清除操作回调（通常为函数）

**context** (`object`)  
- 默认值：`null`  
- 说明：上下文环境数据

**enableToSelect** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许选择数据

**idValue** (`string`)  
- 默认值：`""`  
- 说明：当前选中的 ID 值（初始值）

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选时多个值之间的分隔符

**fitColumns** (`boolean`)  
- 默认值：`true`  
- 说明：是否自动调整列宽以适应容器

**enableFavorite** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用收藏功能

**enableUserData** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用用户数据缓存

**showSelections** (`boolean`)  
- 默认值：`true`  
- 说明：是否在弹窗中显示已选项

**treeToList** (`boolean`)  
- 默认值：`false`  
- 说明：是否将树结构扁平化为列表展示

**navTreeToList** (`boolean`)  
- 默认值：`false`  
- 说明：导航树是否转为列表模式

**showNavigation** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示导航区域（适用于双列表等模式）

**dictPicking** (`object`)  
- 默认值：`null`  
- 说明：打开参照弹窗前触发的事件回调（函数类型）

**dictPicked** (`object`)  
- 默认值：`null`  
- 说明：确认选择后触发的事件回调（函数类型）

**enableSearchBar** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示顶部搜索栏

**searchAnyField** (`boolean`)  
- 默认值：`true`  
- 说明：是否允许在任意字段中搜索

**dialog** (`object`)  
- 默认值：`null`  
- 说明：弹窗配置项，参考 Dialog 组件属性

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：数据项中作为唯一标识的字段名

**pagination** (`object`)  
- 默认值：`null`  
- 说明：分页配置，结构参考表格组件的 pagination 属性  
  示例默认结构：`{ enable: false, size: 20, index: 1, list: [10, 20, 30, 50, 100] }`

**allowFreeInput** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许自由输入（非下拉选项内容）

**loadTreeDataType** (`string`)  
- 默认值：`"default"`  
- 说明：树形数据加载类型

**onlySelectLeaf** (`boolean`)  
- 默认值：`"default"`（⚠️ 类型不一致：Schema 定义为 boolean，但默认值是字符串）  
- 说明：是否仅允许选择叶子节点（树模式下）

**enableFullTree** (`boolean`)  
- 默认值：`true`  
- 说明：是否加载完整树结构（而非懒加载）

**beforeLoadData** (`object`)  
- 默认值：`null`  
- 说明：数据加载前触发的回调函数

**beforeSelectData** (`object`)  
- 默认值：`null`  
- 说明：确认选择数据前触发的回调函数

**enableCascade** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用级联选择功能

**showCascadeControl** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示级联控制按钮

**cascadeItems** (`object`)  
- 默认值：`{ both: true, up: true, down: true, disable: true }`  
- 说明：级联选项配置（控制哪些方向可级联）

**cascadeStatus** (`string`)  
- 默认值：`"both"`  
- 说明：当前级联状态（如 `"up"`、`"down"`、`"both"`）

**expandLevel** (`number`)  
- 默认值：`0`  
- 说明：树形结构默认展开层级（0 表示不展开）

**enableClear** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示清除按钮

**enableTitle** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示弹窗标题

---

## 事件

**dictPicking**  
- 触发时机：参照弹窗打开前  
- 参数：无（实际为函数回调，可传入上下文参数）  
- 返回值：可返回 `{continue: boolean, message?: string}` 或 `boolean` 控制是否继续打开

**dictPicked**  
- 触发时机：用户确认选择数据后  
- 参数：选中的数据项或数组  
- 说明：可用于后续数据处理或校验

**beforeSelectData**  
- 触发时机：点击“确定”前，数据提交前  
- 参数：待提交的数据  
- 返回值：同 `dictPicking`，可中断选择流程

**beforeLoadData**  
- 触发时机：每次加载数据前（包括首次、搜索、分页等）  
- 参数：当前请求上下文（如搜索条件、分页参数等）  
- 用途：可用于动态修改请求参数或取消加载

> ⚠️ 注意：参考文档中还提到了以下事件，但在 Schema 中未显式定义，可能由底层组件透出：
> - `dialogClosed`：弹窗关闭后触发
> - `search(params: SearchParams)`：搜索时触发
> - `pageIndexChanged` / `pageSizeChanged`：分页变化时触发
> - `navSelectionsChanged`：导航选中项变化时触发

---

## 实例方法

**openDialog()**  
- 参数：无  
- 说明：手动打开参照选择弹窗

---

## 使用场景

### 基本用法  
演示文件：`demos/lookup/basic.vue`

### 树表模式  
演示文件：`demos/lookup/lookup-tree.vue`

### 多选  
演示文件：`demos/lookup/multi-select.vue`

### 双列表  
演示文件：`demos/lookup/list-list.vue`

### 左树右列表  
演示文件：`demos/lookup/tree-list.vue`

### 打开隐藏帮助  
演示文件：`demos/lookup/open-hidden-lookup.vue`

---

## 类型定义（辅助开发）

```ts
export type ShouldContinueResult = { continue: boolean; message?: string } | boolean;
export type BeforeOpenDialogFunction = (params: any) => ShouldContinueResult;
export type BeforeSubmitFunction = (params: any) => ShouldContinueResult;

/** 搜索参数 */
export interface SearchParams {
    field: string;
    value: string;
    isNavigation: boolean;
}

/** 分页页码改变时，分页大小改变时 触发 */
export interface PagerChangeParams {
    pageIndex?: number;
    pageSize?: number;
    isNavigation: boolean;
}
```

---

## 重要提示

- **`disabled` 属性缺失**：参考文档提到 `disabled`，但 Schema 中未定义。实际应使用 `readonly` 或 `editable` 控制交互状态。
- **`columns` 和 `data` 属性**：参考文档列出，但 Schema 中未包含，可能通过 `dataSource` 或 `binding` 间接配置。
- **`onlySelectLeaf` 默认值异常**：Schema 中默认值为字符串 `"default"`，但类型为 `boolean`，可能存在定义错误，建议以实际运行行为为准。
- **事件类型**：Schema 中事件定义为 `object`，实际应为函数（Function），使用时需传入回调函数。
- **`lableWidth` 拼写**：疑似应为 `labelWidth`，使用时请注意命名一致性。

--- 

> 💡 提示：Lookup 组件高度可配置，适用于 ERP、CRM 等需要复杂数据选择的业务系统。建议结合 `dialog`、`pagination`、`beforeLoadData` 等属性实现高性能远程数据加载。