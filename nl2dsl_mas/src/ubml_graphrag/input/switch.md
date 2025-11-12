# Switch 开关

Switch 组件用于在两种状态之间进行切换，常用于开启/关闭某项功能或设置。

---

## 属性说明

**id** (`string`)  
- 说明：组件的唯一标识符  
- 默认值：无  

**type** (`string`)  
- 必填字段  
- 默认值：`"switch"`  
- 说明：组件类型字符串，固定为 `"switch"`

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用开关。设为 `true` 时用户无法操作该组件

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读（Schema 中定义，参考文档未明确提及）

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项（Schema 中定义，参考文档未明确提及）

**size** (`enum`)  
- 默认值：`"medium"`  
- 可选值：`"small"` | `"medium"` | `"large"`  
- 说明：切换标签的尺寸  
  - `"small"`：小号  
  - `"medium"`：中号（默认）  
  - `"large"`：大号

**onBackground** (`string`)  
- 默认值：`""`  
- 说明：开启状态下的背景颜色（支持 CSS 颜色值）

**offBackground** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下的背景颜色（支持 CSS 颜色值）

**onColor** (`string`)  
- 默认值：`""`  
- 说明：开启状态下的文本颜色（支持 CSS 颜色值）

**offColor** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下的文本颜色（支持 CSS 颜色值）

**onLabel** (`string`)  
- 默认值：`""`  
- 说明：开启状态下显示的文字内容

**offLabel** (`string`)  
- 默认值：`""`  
- 说明：关闭状态下显示的文字内容

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

### 数据绑定 (binding)

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由框架决定）

> ⚠️ 注意：`id`、`appearance` 和 `binding` 被标记为 `ignore`，通常由底层框架自动处理，开发者一般无需手动设置。

---

## 使用场景

**基本用法**  
演示文件：`demos/switch/basic.vue`

**禁用状态**  
演示文件：`demos/switch/disable.vue`

**不同尺寸**  
演示文件：`demos/switch/size.vue`

**自定义颜色**  
演示文件：`demos/switch/color.vue`

**带文字提示**  
演示文件：`demos/switch/text.vue`

**事件监听**  
演示文件：`demos/switch/events.vue`

---

## 事件

**update:modelValue**  
- 触发时机：当开关状态发生变化时  
- 参数：`boolean` — 当前开关状态（`true` 表示开启，`false` 表示关闭）  
- 说明：用于实现双向绑定的标准 Vue 事件

**onModelValueChanged**  
- 触发时机：开关值发生改变后  
- 参数：无  
- 说明：值变化回调事件（可能用于兼容旧版 API 或特定业务逻辑）

---

## 插槽

暂不支持插槽。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/switch.schema.json`
- **必填字段**: `type`
- **组件类型**: `switch`
- **默认尺寸**: `medium`
- **默认状态**: 非禁用、非只读、非必填

> 💡 提示：实际开发中推荐通过 `v-model` 绑定 `modelValue` 来控制开关状态，并监听 `update:modelValue` 事件响应状态变更。