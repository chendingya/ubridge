# Combo List 选择输入框（combo-list）

Combo List 组件提供下拉框形式选择枚举数据，支持静态或远程数据源、单选/多选、可编辑等多种交互模式。

---

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"combo-list"`  
- 说明：组件类型标识，必须为 `"combo-list"`

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含以下子属性：
  - **class** (`string`)：自定义 CSS 类名
  - **style** (`string`)：内联样式字符串

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由框架决定）

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件

**enableClear** (`boolean`)  
- 默认值：`false`（Schema） / `true`（Reference）⚠️  
- 说明：是否启用清空按钮  
- 注意：Schema 与参考文档存在默认值差异，请以实际运行环境为准

**editable** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许用户直接在输入框中编辑内容

**enableLinkLabel** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用链接标签功能（点击标签触发事件）

**label** (`string`)  
- 默认值：`""`  
- 说明：组件左侧显示的标签文本

**lableWidth** (`number`)  
- 默认值：无  
- 说明：标签宽度（单位：px），注意属性名为 `lableWidth`（可能存在拼写错误，应为 `labelWidth`）

**placeholder** (`string`)  
- 默认值：`"请选择"`  
- 说明：输入框为空时显示的占位提示文本

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：数据项中作为唯一标识的字段名

**valueField** (`string`)  
- 默认值：`"id"`  
- 说明：数据项中用于表示选中值的字段名

**titleField** (`string`)  
- 默认值：`"name"`  
- 说明：数据项中用于 tooltip 提示的字段名

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：数据项中用于显示文本的字段名

**dataSourceType** (`string`)  
- 默认值：`"static"`  
- 说明：数据源类型，如 `"static"`（静态）或 `"remote"`（远程）

**data** (`array`)  
- 默认值：无  
- 说明：静态数据源数组，每个元素为选项对象

**remote** (`string`)  
- 默认值：无  
- 说明：远程数据源配置（Schema 定义为 string，但 Reference 中为 `Remote` 对象）⚠️  
- 注意：类型不一致，实际使用中应传入符合 `Remote` 接口的对象：
  ```ts
  interface Remote {
      url: string;
      method?: 'GET' | 'POST' | 'PUT';
      headers?: any;
      body?: any;
  }
  ```

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（不可交互但可显示）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（通常用于表单验证）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：HTML tabindex 属性，控制 Tab 键导航顺序

**textAlign** (`string`)  
- 默认值：`"left"`  
- 可选值：`"left"` | `"middle"` | `"right"`  
- 说明：输入框内文本对齐方式

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：是否允许多选

**maxLength** (`number`)  
- 默认值：`null`  
- 说明：当 `editable=true` 时，输入内容的最大长度

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：组件是否可见（不影响 DOM 存在，仅控制显示/隐藏）

**onBlur** (`string`)  
- 默认值：`""`  
- 说明：失焦事件回调函数名（字符串形式，由框架解析执行）

**onClickLinkLabel** (`string`)  
- 默认值：`""`  
- 说明：点击链接标签时触发的回调函数名

**maxHeight** (`number`)  
- 默认值：`350`  
- 说明：下拉面板的最大高度（单位：px）

**minPanelWidth** (`number`)  
- 默认值：`160`  
- 说明：下拉面板的最小宽度（单位：px）

**popupOnClick** (`boolean`)  
- 默认值：`true`  
- 说明：点击输入框时是否自动弹出下拉面板

**separator** (`string`)  
- 默认值：`","`  
- 说明：多选模式下，多个选中值之间的分隔符

> ⚠️ **注意**：部分属性在 Schema 和 Reference 文档中存在差异：
> - `enableClear` 默认值不同
> - `remote` 类型定义不一致
> - Reference 中提到的 `enableSearch`, `placement`, `beforeOpen`, `viewType` 等属性未在 Schema 中定义，可能为运行时扩展属性或文档冗余

---

## 使用场景

**基本用法**  
演示文件：`demos/combo-list/basic.vue`

**绑定字段**  
演示文件：`demos/combo-list/field.vue`

**占位符**  
演示文件：`demos/combo-list/placeholder.vue`

**展示相关**  
演示文件：`demos/combo-list/interface.vue`

**组件状态（禁用/只读等）**  
演示文件：`demos/combo-list/status.vue`

**可编辑模式**  
演示文件：`demos/combo-list/editable.vue`

**支持多选**  
演示文件：`demos/combo-list/multi.vue`

**下拉面板搜索**  
演示文件：`demos/combo-list/search.vue`

**设置下拉面板最大高度**  
演示文件：`demos/combo-list/height.vue`

**打开前方法（beforeOpen）**  
演示文件：`demos/combo-list/before-open.vue`

**数据来自远端**  
演示文件：`demos/combo-list/remote.vue`

**事件处理**  
演示文件：`demos/combo-list/event.vue`

---

## 事件

**clear**  
- 触发时机：用户点击清空按钮时  
- 参数：无

**update:modelValue**  
- 触发时机：绑定的值发生变化时  
- 参数：当前组件的值（单选为单个值，多选为数组）

**input**  
- 触发时机：启用 `editable` 后，用户在输入框中输入内容时  
- 参数：输入框中的当前文本值

**change**  
- 触发时机：选项值发生改变时  
- 参数：`Array<ChangeItemObject>`，每个对象包含：
  - `checked`: 是否选中（`boolean`）
  - `disabled`: 是否禁用（`boolean`）
  - `textField`: 显示文本（`string`）
  - `valueField`: 值字段（`string`）

---

## 数据类型定义

```typescript
type Placement = 'top' | 'bottom' | 'auto'
type ViewType = 'text' | 'tag'
type BeforeOpenFunction = (params: any) => boolean | Promise<boolean>

interface Remote {
    url: string;
    method?: 'GET' | 'POST' | 'PUT';
    headers?: any;
    body?: any;
}
```

> 📝 **提示**：`Placement`、`ViewType`、`BeforeOpenFunction` 等类型虽在 Reference 中定义，但对应属性（如 `placement`, `viewType`, `beforeOpen`）未出现在 JSON Schema 中，使用时需确认组件实际支持情况。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/combo-list.schema.json`
- **必填字段**: `type`
- **组件类型**: `combo-list`
- **忽略字段（非核心配置）**: `id`, `appearance`, `binding`, `visible`

> 🔒 **使用限制**：  
> - `lableWidth` 属性名疑似拼写错误，建议确认是否应为 `labelWidth`  
> - `remote` 属性在 Schema 中定义为 `string`，但实际应传入对象，需按 Reference 中的 `Remote` 接口使用