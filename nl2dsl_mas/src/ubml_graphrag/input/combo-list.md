# Combo List 选择输入框 (combo-list)

Combo List 组件提供下拉框形式选择枚举数据。

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"combo-list"`  
- 说明：组件类型字符串，必须为 `"combo-list"`。  
- 必填字段。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件外观样式的对象。
  - **class** (`string`)：CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：用于数据绑定配置的对象（具体结构未在 Schema 中定义）。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件。

**enableClear** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用清空按钮。

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许用户直接编辑输入框内容。

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接标签功能（点击标签触发事件）。

**label** (`string`)  
- 默认值：`""`  
- 说明：组件左侧显示的标签文本。

**lableWidth** (`number`)  
- 默认值：无  
- 说明：标签宽度（单位：px）。

**placeholder** (`string`)  
- 默认值：`"请选择"`  
- 说明：输入框为空时显示的占位提示文本。

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：数据源中作为唯一标识的字段名。

**valueField** (`string`)  
- 默认值：`"id"`  
- 说明：数据源中用于表示选中值的字段名。

**titleField** (`string`)  
- 默认值：`"name"`  
- 说明：数据源中用于 tooltip 显示的字段名。

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：数据源中用于下拉选项显示文本的字段名。

**dataSourceType** (`string`)  
- 默认值：`"static"`  
- 说明：数据源类型，如 `"static"` 表示静态数据。

**data** (`array`)  
- 默认值：无  
- 说明：静态数据源数组，每个元素应包含 `id`、`name` 等字段。

**remote** (`string`)  
- 默认值：无  
- 说明：远程数据源的 URL 或配置标识（参考文档中为 `Remote` 对象，但 Schema 定义为字符串，此处以 Schema 为准）。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tab 键索引。

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`left` | `middle` | `right`  
- 说明：输入框中文本的对齐方式。

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否支持多选。

**maxLength** (`number`)  
- 默认值：`null`  
- 说明：输入框允许的最大字符长度。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见。

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失去焦点时触发的回调函数名（字符串形式）。

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名（字符串形式）。

**maxHeight** (`number`)  
- 默认值：`350`  
- 说明：下拉面板的最大高度（单位：px）。

**minPanelWidth** (`number`)  
- 默认值：`160`  
- 说明：下拉面板的最小宽度（单位：px）。

**popupOnClick** (`boolean`)  
- 默认值：`true`  
- 说明：点击输入框时是否自动弹出下拉面板。

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选模式下，多个值之间的分隔符。

## 使用场景

- 基本用法
- 绑定字段
- 占位符设置
- 展示相关配置
- 组件状态控制（禁用、只读等）
- 可编辑模式
- 多选支持
- 下拉面板行为（搜索、高度等）
- 远程数据加载
- 事件处理

## 示例与演示

- `{demos/combo-list/basic.vue}`：基本用法
- `{demos/combo-list/field.vue}`：绑定字段
- `{demos/combo-list/placeholder.vue}`：占位符
- `{demos/combo-list/interface.vue}`：展示相关
- `{demos/combo-list/status.vue}`：组件状态
- `{demos/combo-list/editable.vue}`：可编辑
- `{demos/combo-list/multi.vue}`：多选
- `{demos/combo-list/search.vue}`：下拉面板搜索
- `{demos/combo-list/height.vue}`：设置最大高度
- `{demos/combo-list/before-open.vue}`：打开前方法
- `{demos/combo-list/remote.vue}`：远程数据
- `{demos/combo-list/event.vue}`：事件监听

## 事件

- **clear**：清空选中值时触发。
- **update:modelValue**：绑定值变化时触发，参数为当前组件的值。
- **input**：启用编辑后，用户输入时触发，参数为输入框中的值。
- **change**：值变化时触发，参数为 `Array<ChangeItemObject>`。

### ChangeItemObject 结构
- **checked** (`boolean`)：是否选中。
- **disabled** (`boolean`)：是否禁用。
- **textField** (`string`)：显示字段值。
- **valueField** (`string`)：值字段值。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/combo-list.schema.json`
- 必填字段: `["type"]`
- 组件类型: `object`
- 忽略字段（非核心配置）: `["id", "appearance", "binding", "visible"]`

> 注：参考文档中提及的部分属性（如 `dropDownIcon`, `enableSearch`, `placement`, `viewType`, `beforeOpen` 等）未在 JSON Schema 中定义，可能属于扩展功能或旧版属性，当前以 Schema 定义为准。