# Radio Group 单选组（`radio-group`）

Radio Group 是一个用于在一组枚举值中进行单选的输入组件，常用于表单场景中让用户从多个互斥选项中选择其一。

---

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符

**type** (`string`)  
- 默认值：`"radio-group"`  
- 必填  
- 说明：组件类型字符串，固定为 `"radio-group"`

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个单选组

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：（Schema 中无描述）是否只读（参考文档未明确说明此属性行为）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：（Schema 中无描述）是否为必填项（参考文档未明确说明此属性行为）

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：（Schema 中无描述）组件的 tabindex 值，控制键盘焦点顺序

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：（Schema 中无描述）组件是否可见（该属性被标记为 `ignore`，通常由框架内部处理）

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：数据源中用于显示文本的字段名

**valueField** (`string`)  
- 默认值：`"value"`  
- 说明：数据源中用于实际值的字段名

**dataSourceType** (`string`)  
- 默认值：`"static"`  
- 说明：（Schema 中无描述）数据源类型，如静态数据或动态绑定

**data** (`array`)  
- 默认值：无（但参考文档默认为 `[]`）  
- 说明：单选组的数据源，每一项应包含 `textField` 和 `valueField` 指定的字段

**bindDataSource** (`string`)  
- 默认值：`""`  
- 说明：（Schema 中无描述）绑定的数据源路径（用于动态数据绑定）

**direction** (`string`)  
- 默认值：`"horizontal"`  
- 说明：单选项的排列方向，可为 `"horizontal"`（横向）或 `"vertical"`（纵向）

### 外观配置 (`appearance`)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

### 绑定配置 (`binding`)

- 类型：`object`  
- 默认值：`{}`  
- 说明：（Schema 中无描述）用于数据绑定的配置对象（通常由框架自动处理）

---

## 使用场景

**基本用法**  
演示文件：`demos/radio-group/basic.vue`

**禁用状态**  
演示文件：`demos/radio-group/disable.vue`

**排列方式**  
演示文件：`demos/radio-group/alignment.vue`

**单选模板用法**  
演示文件：`demos/radio-group/radio_template.vue`

**按钮样式**  
演示文件：`demos/radio-group/radio_button.vue`

---

## 数据结构

组件期望的数据项（`data` 数组中的每个对象）需包含以下字段（可通过 `textField` / `valueField` 自定义）：

```ts
interface RadioItem {
  value: any;   // 实际值（对应 valueField）
  name: any;    // 显示文本（对应 textField）
}
```

> 注意：参考文档中提到的 `enumData` 属性已废弃，请使用 `data`。

---

## 事件

**changeValue**  
- 触发时机：用户切换选中项时  
- 参数：`EventEmitter<string>`，发出当前选中的值（即 `valueField` 对应的值）

> 注：参考文档中的 `ChangeRadio` 接口描述了内部交互逻辑，但对外暴露的事件仅为 `changeValue`。

---

## 插槽

暂不支持插槽。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/radio-group.schema.json`
- **必填字段**: `type`
- **组件类型**: `radio-group`
- **忽略字段（框架内部处理）**: `id`, `appearance`, `binding`, `visible`

> ⚠️ 注意：`readonly`、`required`、`tabindex` 等属性在 Schema 中有定义，但参考文档未详细说明其具体行为，实际效果需结合运行时框架确认。