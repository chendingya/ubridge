# Tabs 标签页

Tabs 是标签页容器组件，通过切换标签显示不同内容。内容区域可放置表格、Form、ListView 等。Tabs 纵向划分为：**头部区域**（含标题区和工具栏区）与 **内容区域**。

---

## Schema 定义概览

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://farris-design.gitee.io/tabs.schema.json",
  "title": "tabs",
  "description": "A Farris Container Component",
  "type": "object",
  "required": ["id", "type", "contents"]
}
```

> ✅ 必填字段：`id`, `type`, `contents`  
> 📌 组件类型标识：`"type": "tabs"`

---

## 属性说明

### 基础属性

**id** (`string`)  
- 必填  
- 说明：Tabs 组件的唯一标识符

**type** (`string`)  
- 默认值：`"tabs"`  
- 说明：组件类型字符串，固定为 `"tabs"`

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个 Tabs 组件是否可见

**fill** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用填充模式，使内容区域占满外层容器高度

---

### 外观配置 (appearance)

**appearance.class** (`string`)  
- 说明：自定义 CSS 类名

**appearance.style** (`string`)  
- 说明：内联样式字符串（如 `"width: 100%; height: 300px"`）

> ⚠️ 注意：Schema 中 `appearance` 对象无描述，但参考文档中对应 `customClass` 属性，实际使用建议通过 `appearance.class` 设置样式类。

---

### 标题宽度控制

**autoTitleWidth** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动调整标题宽度。设为 `true` 时标题显示全部字符；`false` 时受 `titleLength` 限制

**titleLength** (`number`)  
- 默认值：`7`  
- 说明：标题最大显示字符数（当 `autoTitleWidth=false` 时生效）

**titleWidth** (`number`)  
- 无默认值  
- 说明：指定标题的像素宽度（优先级高于 `titleLength`）

> 🔍 提示：参考文档提到“标题最多显示 20 个字符”，但 Schema 默认 `titleLength=7`，以 Schema 为准。

---

### 内容配置

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：Tab 页面配置数组，每个元素对应一个 `<f-tab-page>` 的配置对象

> 💡 实际使用中，`contents` 数组中的每个对象应包含 `id`、`title` 等 tabPage 属性（见下文）。

---

## TabPage 子项属性（用于 contents 数组）

每个 `contents` 数组元素需包含以下属性：

| 属性名          | 类型      | 默认值       | 说明 |
|------------------|-----------|--------------|------|
| id               | `string`  | —            | 标签唯一标识（必填） |
| title            | `string`  | —            | 标签标题（必填） |
| selected         | `boolean` | `false`      | 是否初始选中 |
| disabled         | `boolean` | `false`      | 是否禁用该标签 |
| show             | `boolean` | `true`       | 是否显示该标签 |
| removeable       | `boolean` | `false`      | 是否允许关闭（在 `pills` 模式下无效） |
| tabWidth         | `number`  | `-1`         | 标签宽度（-1 表示不限定） |
| toolbar          | `array`   | —            | 工具栏按钮配置（见 ToolbarContentsConf） |
| toolbarPosition  | `string`  | `"inHead"`   | 工具栏位置：`"inHead"`（标题栏）或 `"inContent"`（内容区） |

---

## ToolbarContentsConf（工具栏按钮配置）

用于 `toolbar` 数组中的每个按钮：

| 属性名     | 类型       | 默认值     | 说明 |
|------------|------------|------------|------|
| id         | `string`   | —          | 按钮唯一标识 |
| title      | `string`   | —          | 按钮文字 |
| disable    | `boolean`  | `true`     | 是否禁用 |
| click      | `function` | `() => {}` | 点击回调函数 |
| appearance | `object`   | —          | 按钮样式配置，如 `{ class: "my-btn" }` |

---

## 支持的展示类型（tabType）

虽然 Schema 未直接定义 `tabType`，但参考文档明确支持以下类型：

- `'default'`：默认标签样式（顶部横排）
- `'pills'`：胶囊样式
- `'fill'`：填充样式（全宽标签）

> ⚠️ 注意：Schema 中未包含 `tabType` 字段，但在实际组件实现和参考文档中它是核心属性。**建议在 `appearance` 或顶层属性中扩展支持**，或通过 `contents` 中的配置间接控制。

---

## 其他重要属性（来自参考文档，Schema 未覆盖）

以下属性在参考文档中定义，但 **未出现在 JSON Schema 中**，使用时需注意兼容性：

| 属性名           | 类型      | 默认值   | 说明 |
|------------------|-----------|----------|------|
| position         | `string`  | `'top'`  | 标签位置：`'top'` / `'bottom'` / `'left'` / `'right'` |
| showDropDwon     | `boolean` | `false`  | 是否显示多标签下拉导航按钮 |
| showTooltips     | `boolean` | `false`  | 是否显示标题 Tooltip |
| scrollStep       | `number`  | `10`     | 鼠标滚轮切换步长（px） |
| autoResize       | `boolean` | `false`  | 是否自动调整内容高度 |
| removeable       | `boolean` | `false`  | 全局是否允许关闭标签（pills 模式不支持） |
| width / height   | `number`  | —        | 组件宽高（像素） |
| searchBoxVisible | `boolean` | `false`  | 是否显示标签搜索框 |
| activeId         | `string`  | —        | 初始激活的标签 ID |
| justifyContent   | `string`  | `'left'` | 标题对齐方式：`'left'` / `'center'` / `'right'` |

> 🚨 **重要提示**：这些属性在 UBML 配置中可能有效，但当前 JSON Schema 未声明，使用前请确认运行时支持。

---

## 事件

| 事件名      | 参数结构 | 说明 |
|-------------|--------|------|
| tabChange   | `{ prevId: string, nextId: string }` | 标签切换时触发 |
| tabRemove   | `{ removeIndex: number, removeId: string, activeId: string }` | 删除标签时触发 |

> 💡 事件通常通过绑定方式使用（如 Vue 的 `@tabChange`），UBML 配置中可通过事件映射机制处理。

---

## 插槽（Slots）

支持以下命名插槽用于扩展头部区域：

- `#headerPrefix`：标题栏左侧区域
- `#headerSuffix`：标题栏右侧区域（常用于放置操作按钮）

```vue
<f-tabs>
  <template #headerPrefix>
    <span>左侧扩展</span>
  </template>
  <template #headerSuffix>
    <button>右侧按钮</button>
  </template>
  <!-- Tab pages -->
</f-tabs>
```

> 📝 注意：插槽内容无法通过 JSON Schema 的 `contents` 直接表达，需在模板或高级配置中处理。

---

## 使用场景与演示

参考文档提供了丰富的使用示例，涵盖以下场景：

- **基本用法**：`demos/tabs/basic.vue`
- **多标签下拉**：`demos/tabs/more-tabs.vue`
- **胶囊样式**：`demos/tabs/pill.vue`
- **填充样式**：`demos/tabs/tab-type.vue`
- **OnePage 模式**：`demos/tabs/one-page.vue`
- **内容填充**：`demos/tabs/tab-content-fill.vue`
- **标签位置**：`demos/tabs/position.vue`
- **头部扩展**：`demos/tabs/header-extend.vue`
- **自适应标题宽度**：`demos/tabs/header.vue`
- **TabPage 属性**：`demos/tabs/tab-page.vue`
- **工具栏按钮**：`demos/tabs/toolbar.vue`
- **可见性控制**：`demos/tabs/visible.vue`
- **禁用/隐藏/删除标签**：`disable.vue`, `hide.vue`, `close.vue`
- **事件监听**：`demos/tabs/events.vue`

---

## 总结

Tabs 组件通过 `contents` 数组驱动子标签页，支持灵活的外观、交互和扩展能力。虽然当前 JSON Schema 仅覆盖部分核心属性，但结合参考文档可构建完整功能。在 UBML 配置中，请优先使用 Schema 定义的字段，其他高级功能需依赖运行时支持或模板扩展。