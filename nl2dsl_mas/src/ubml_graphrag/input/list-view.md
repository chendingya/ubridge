# List View 列表组件

List View 列表组件用于以摘要信息的形式展示数据，支持多种视图模式（如内容视图、卡片视图）、拖拽排序、多选等功能。

---

## 属性说明

### 基础属性

**id** (`string`)  
- 必填  
- 说明：列表组件的唯一标识符

**type** (`string`)  
- 默认值：`"list-view"`  
- 说明：组件类型字符串，固定为 `"list-view"`

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否可见

**disable** (`string`)  
- 默认值：`false`  
- ⚠️ 注意：Schema 中定义为 `string` 类型，但参考文档中对应功能应为布尔逻辑。实际使用时建议传入布尔值或能被转为布尔的字符串（如 `'true'` / `'false'`）

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex，用于键盘导航

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位符文本，当列表无数据时显示

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

### 数据与行为属性（来自参考文档）

> 以下属性在 JSON Schema 中未定义，但在参考文档中有明确说明，属于组件实际支持的属性：

**data** (`Array`)  
- 默认值：`[]`  
- 说明：列表数组数据

**draggable** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用拖拽排序功能  
- 演示文件：`demos/list-view/draggable.vue`

**keepOrder** (`boolean`)  
- 默认值：`false`  
- 说明：是否在操作后保持原有顺序  
- 演示文件：`demos/list-view/keepOrder.vue`

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否支持多选  
- 演示文件：`demos/list-view/multiSelect.vue`

**multiSelectMode** (`string`)  
- 默认值：`"OnCheck"`  
- 说明：多选模式，可选值包括 `'OnCheck'` 等（具体枚举需参考类型定义）  
- 演示文件：`demos/list-view/multiSelectMode.vue`

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：定义列表项的唯一标识字段名

**valueField** (`string`)  
- 默认值：`"id"`  
- 说明：绑定值所使用的字段名

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：显示文本内容所使用的字段名

**titleField** (`string`)  
- 默认值：`"name"`  
- 说明：列表项标题所使用的字段名

**view** (`string`)  
- 默认值：`"ContentView"`  
- 说明：列表视图类型，如 `'ContentView'`（摘要视图）、`'CardView'`（卡片视图）等  
- 相关演示：
  - 摘要视图：`demos/list-view/common.vue`
  - 卡片视图：`demos/list-view/card.vue`

**size** (`string`)  
- 默认值：`"default"`  
- 说明：组件尺寸

**header** (`string`)  
- 默认值：`"ContentHeader"`  
- 说明：列表头部类型

**headerClass** (`string`)  
- 默认值：`""`  
- 说明：自定义列表头 CSS 类

**itemClass** (`string`)  
- 默认值：`""`  
- 说明：自定义列表项 CSS 类

**selectionValues** (`string`)  
- 默认值：`"default"`  
- ⚠️ 注意：参考文档中标注类型为 `string as ListViewSize`，但语义上应为已选项的值集合（可能为数组），此处存在描述不一致，建议以实际 API 为准

**disableField** (`string`)  
- 默认值：`"disabled"`  
- 说明：指定数据项中用于控制禁用状态的字段名  
- 演示文件：`demos/list-view/disableField.vue`

### 绑定配置 (binding)

**binding** (`object`)  
- 默认值：`{}`  
- 说明：（Schema 中无描述）通常用于数据绑定上下文，如绑定到表单模型等

---

## 事件

> 所有事件参数在参考文档中均标注为 `string`，但实际应为更复杂的对象或数组，此处按参考文档原文保留，使用时请结合演示代码确认真实参数结构。

**clickItem**  
- 触发时机：点击列表项时  
- 参数：`string`（实际应为点击项的数据对象或 ID）  
- 演示文件：`demos/list-view/clickItem-event.vue`

**selectionChange**  
- 触发时机：选择项发生变化时  
- 参数：`string`（实际应为新选中的值数组）  
- 演示文件：`demos/list-view/selectionChange-event.vue`

**removeItem**  
- 触发时机：移除某一项时（如通过删除按钮）  
- 参数：`string`（实际应为被移除项的标识）  
- 演示文件：`demos/list-view/removeItem-event.vue`

**change**  
- 触发时机：列表数据发生变更时（如拖拽排序后）  
- 参数：`string`（实际应为更新后的完整数据或变更详情）  
- 演示文件：`demos/list-view/change-event.vue`

---

## 使用场景

**基本用法**  
演示文件：`demos/list-view/basic.vue`

**分组展示**  
演示文件：`demos/list-view/group.vue`

---

## 插槽

暂不支持插槽。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/list-view.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `list-view`

> 💡 提示：JSON Schema 与参考文档存在部分属性缺失和类型不一致问题。实际开发中应以参考文档和演示代码为准，Schema 可能未完全同步最新 API。