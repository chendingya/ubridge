# Textarea 多行文本框（`textarea`）

Textarea 组件用于输入多行文本内容，支持自动高度、字数限制、只读/禁用等常用功能。

---

## 属性说明

**`type`** (`string`)  
- 默认值：`"textarea"`  
- 说明：组件类型标识，必须为 `"textarea"`。  
- 必填：是

**`id`** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。  
- 注意：在 Schema 中被标记为 `ignore`，通常由框架自动处理。

**`disabled`** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件。设为 `true` 时用户无法交互。

**`readonly`** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。设为 `true` 时用户可聚焦但不可编辑内容。

**`placeholder`** (`string`)  
- 默认值：`""`  
- 说明：输入框占位提示文本。

**`required`** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（常用于表单校验）。

**`visible`** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该组件。  
- 注意：在 Schema 中被标记为 `ignore`，通常用于动态显隐控制。

**`rows`** (`number`)  
- 默认值：无  
- 说明：文本区域的可见行数。

**`maxLength`** (`number`)  
- 默认值：`0`  
- 说明：允许输入的最大字符数。当值为 `0` 或负数时，表示无限制。  
- 注意：参考文档中描述为“无默认值”，但 Schema 定义默认为 `0`。

**`showCount`** (`boolean`)  
- 默认值：`false`  
- 说明：是否显示当前输入字数统计。

**`updateOn`** (`string`)  
- 默认值：`"blur"`  
- 说明：数据更新时机，常见值如 `"input"`（实时）、`"blur"`（失焦时）。

**`allowUnlimtedWhenEmpty`** (`boolean`)  
- 默认值：`true`（Schema） / `false`（参考文档）  
- 说明：当 `maxLength` 设置为 `0` 时，是否允许无限制输入。  
- ⚠️ **注意**：Schema 与参考文档默认值不一致，以实际实现为准（建议确认运行时行为）。

**`autoHeight`** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用自动高度调整，内容增多时自动撑高文本区域。

**`editable`** (`boolean`)  
- 默认值：`true`  
- 说明：是否可编辑。效果类似 `readonly`，但语义略有不同（可能影响样式或交互逻辑）。

**`tabindex`** (`number`)  
- 默认值：`-1`  
- 说明：组件的 Tab 键导航顺序。`-1` 表示不可通过 Tab 聚焦。

---

### 外观配置（`appearance`）

**`class`** (`string`)  
- 说明：自定义 CSS 类名。

**`style`** (`string`)  
- 说明：内联样式字符串。

> 注：`appearance` 对象整体默认为空对象 `{}`，且在 Schema 中被标记为 `ignore`，通常由布局系统注入。

---

### 数据绑定（`binding`）

- 类型：`object`  
- 默认值：`{}`  
- 说明：用于数据绑定的配置对象（如绑定字段路径、转换器等）。  
- 注意：在 Schema 中被标记为 `ignore`，一般由表单容器自动填充。

---

## 参考文档中提及但 Schema 未定义的属性

以下属性在参考文档表格中列出，但 **未出现在 JSON Schema 定义中**，使用时需确认组件实际支持情况：

- `autofocus` (`boolean`, 默认 `false`)：自动聚焦
- `autocomplete` (`boolean`, 默认 `false`)：自动完成
- `enableClear` (`boolean`, 默认 `false`)：启用清空按钮
- `minLength` (`number`, 默认 `0`)：最小文本长度
- `modelValue` (`string`, 默认 `''`)：双向绑定的值
- `resizable` (`boolean`, 默认 `false`)：是否允许拖拽调整大小
- `focusOnCreated` (`boolean`, 默认 `false`)：初始化后自动聚焦
- `selectOnCreated` (`boolean`, 默认 `false`)：初始化后自动选中文本

> 📌 **重要提示**：这些属性可能属于 Vue 组件的 props 实现，但未纳入 UBML 的标准 Schema 定义。若用于低代码平台配置，请优先遵循 Schema 规范；若直接使用 Vue 组件，则可参考完整 props 列表。

---

## 使用场景

**基础用法**  
演示文件：`demos/textarea/basic.vue`

**只读与禁用状态**  
演示文件：`demos/textarea/disabled.vue`

---

## 示例与演示

Reference 文档提供了以下演示文件：
- `demos/textarea/basic.vue` - 基本用法
- `demos/textarea/disabled.vue` - 禁用与只读状态

> 💡 提示：实际 JSON 配置示例可基于 Schema 构建，例如：
```json
{
  "type": "textarea",
  "placeholder": "请输入备注...",
  "rows": 4,
  "maxLength": 200,
  "showCount": true,
  "autoHeight": false
}
```

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/switch.schema.json`（注：ID 名称有误，应为 textarea）
- **必填字段**: `type`
- **组件类型**: `textarea`
- **忽略字段（不参与校验/渲染）**: `id`, `appearance`, `binding`, `visible`

> ✅ 建议：在低代码平台中配置时，优先使用 Schema 定义的属性以确保兼容性。