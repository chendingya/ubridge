# List Nav 列表导航组件

List Nav 组件常用作界面布局中的导航结构，支持灵活的位置配置、展开/收起功能及自定义内容区域。

---

## 属性说明

**id** (`string`)  
- 必填  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"list-nav"`  
- 说明：组件类型字符串，用于标识该组件为 list-nav

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观相关配置
  - **class** (`string`)：自定义 CSS 类名
  - **style** (`string`)：内联样式字符串

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：导航内容项数组（具体结构由业务决定）

**size** (`object`)  
- 默认值：`null`  
- 说明：尺寸配置对象
  - **width** (`number`)：宽度（像素）
  - **height** (`number`)：高度（像素）

> ⚠️ 注意：参考文档中提到 `size` 是一个 `number` 类型，默认值为 218，表示根据位置自动应用为宽或高。但 Schema 中定义为包含 width/height 的对象。两者存在不一致，实际使用时应以实现为准。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否可见

### 额外属性（来自参考文档）

以下属性在 JSON Schema 中未定义，但在参考文档中有详细描述，可能属于运行时属性或需通过 contents 配置：

**title** (`string`)  
- 默认值：`''`  
- 说明：导航标题

**collapsible** (`boolean`)  
- 默认值：`true`  
- 说明：是否启用收折功能。设为 `false` 时不显示收折按钮

**folded** (`boolean`)  
- 默认值：`false`  
- 说明：初始收折状态。`true` 表示初始为收起状态

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用收折功能。设为 `true` 时收折按钮不可点击

**position** (`string`)  
- 可选值：`'top'` | `'left'` | `'bottom'` | `'right'`  
- 说明：导航位置

> 📝 提示：`position`、`title`、`collapsible`、`folded`、`disabled` 等属性未出现在 JSON Schema 的 properties 中，可能通过 `contents` 内部结构或组件实例属性传入，建议结合具体实现确认。

---

## 事件

**collapse**  
- 触发时机：点击收折按钮时  
- 参数：`state: boolean`（`true` 表示收折，`false` 表示展开）

---

## 插槽

支持以下命名插槽用于自定义导航区域内容：

- **`#navHeader`**：导航标题区域
- **`#navContent`**：导航内容区域
- **`#navFooter`**：导航底部区域

```vue
<f-list-nav>
  <template #navHeader>
    自定义标题
  </template>
  <template #navContent>
    导航菜单项等内容
  </template>
  <template #navFooter>
    底部操作区
  </template>
</f-list-nav>
```

---

## 使用场景与演示

### 基本用法  
演示文件：`demos/list-nav/basic.vue`

### 设置尺寸  
演示文件：`demos/list-nav/size.vue`

### 自定义模板（插槽）  
演示文件：`demos/list-nav/template.vue`

### 不启用收折功能  
演示文件：`demos/list-nav/collapse.vue`

### 禁用收折（按钮不可点击）  
演示文件：`demos/list-nav/disabled.vue`

### 初始收折状态  
演示文件：`demos/list-nav/init-collapse.vue`

### 设置导航位置（左/右/上/下）  
演示文件：`demos/list-nav/position.vue`

### 事件监听（collapse）  
演示文件：`demos/list-nav/event.vue`

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/list-nav.schema.json`
- **必填字段**: `id`, `type`, `contents`
- **组件类型**: `list-nav`（默认）

> 🔍 注意：JSON Schema 与参考文档在部分属性（如 `size` 类型、缺失 `position`/`title` 等）上存在差异，实际开发中应以组件实现和运行时行为为准。建议将布局与交互相关属性（如 position、collapsible）纳入 `appearance` 或作为顶层属性扩展 Schema。