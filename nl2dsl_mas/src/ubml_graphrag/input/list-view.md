# List View 列表 (list-view)

List View 列表组件用来以摘要信息的形式展示数据。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：列表视图的唯一标识符。

**type** (`string`)  
- 默认值：`"list-view"`  
- 说明：组件类型字符串，固定为 `"list-view"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，用于设置样式类和内联样式。
  - **class** (`string`)：附加的 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时决定）。

**disable** (`string`)  
- 默认值：`false`  
- 说明：是否禁用组件。注意：Schema 中定义为字符串类型，但参考文档中对应属性为布尔逻辑，实际使用应传入 `"true"` 或 `"false"` 字符串。

**editable** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。

**placeholder** (`string`)  
- 默认值：`""`  
- 说明：占位符文本，当列表无数据时显示。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。

**require** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tabindex 属性，控制键盘焦点行为。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见。

---

### 扩展属性（来自参考文档，未在 Schema 中定义）

以下属性在参考文档中提及，但未包含在 JSON Schema 中，可能由运行时或框架层处理：

- **data** (`Array`)：默认 `[]`，列表数组数据。
- **draggable** (`boolean`)：默认 `false`，是否可拖拽。
- **multiSelect** (`boolean`)：默认 `false`，是否支持多选。
- **multiSelectMode** (`string`)：默认 `'OnCheck'`，多选模式。
- **idField** (`string`)：默认 `'id'`，定义列表项的唯一标识字段。
- **valueField** (`string`)：默认 `'id'`，值字段。
- **textField** (`string`)：默认 `'name'`，文本显示字段。
- **titleField** (`string`)：默认 `'name'`，标题字段。
- **view** (`string`)：默认 `'ContentView'`，视图类型（如摘要、卡片等）。
- **size** (`string`)：默认 `'default'`，组件尺寸。
- **header** (`string`)：默认 `'ContentHeader'`，列表头类型。
- **headerClass** (`string`)：默认 `''`，列表头自定义类。
- **itemClass** (`string`)：默认 `''`，列表项自定义类。
- **selectionValues** (`string`)：默认 `'default'`，已选项标识（注：参考文档中类型标注疑似错误，应为数组或字符串集合）。
- **keepOrder** (`boolean`)：默认 `false`，是否保持用户排序。
- **disableField** (`string`)：默认 `'disabled'`，指定数据项中控制禁用状态的字段名。

> ⚠️ 注意：上述扩展属性虽广泛使用于示例和功能描述中，但当前 JSON Schema 未包含它们。集成时需确认运行时是否支持。

## 使用场景

- **基本用法**：展示简单列表数据。
- **摘要视图**：以紧凑形式显示关键信息。
- **卡片视图**：以卡片布局呈现丰富内容。
- **可拖拽排序**：通过 `draggable` 实现交互式重排。
- **多选操作**：结合 `multiSelect` 与 `multiSelectMode` 支持批量选择。
- **分组展示**：对数据按特定维度分组渲染。
- **动态交互**：响应点击、选择变更、删除等用户操作。

## 示例与演示

- 基本用法：`{demos/list-view/basic.vue}`
- 摘要视图：`{demos/list-view/common.vue}`
- 卡片视图：`{demos/list-view/card.vue}`
- 可拖拽：`{demos/list-view/draggable.vue}`
- 保持排序：`{demos/list-view/keepOrder.vue}`
- 占位符：`{demos/list-view/placeholder.vue}`
- 禁用字段控制：`{demos/list-view/disableField.vue}`
- 多选：`{demos/list-view/multiSelect.vue}`
- 多选模式：`{demos/list-view/multiSelectMode.vue}`
- 分组：`{demos/list-view/group.vue}`

## 事件

- **clickItem**：点击列表项时触发，参数为该项的值或标识。
- **selectionChange**：选择项发生变化时触发，参数为当前选中项集合。
- **removeItem**：触发删除某项时调用，参数为被删除项。
- **change**：拖拽或顺序变更时触发（如启用 `draggable` 或 `keepOrder`）。

> 注：事件参数在参考文档中标注为 `string`，实际可能为对象或数组，需结合具体实现确认。

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/list-view.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `object`