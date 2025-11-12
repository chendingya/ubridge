# Drawer 抽屉

Drawer（抽屉）组件用于在页面边缘滑出一个面板，常用于展示额外信息、操作表单或导航菜单等场景。该组件支持从不同方向弹出，并可配置标题、尺寸、蒙层行为等。

---

## 属性说明

**id** (`string`)  
- 必填  
- 说明：抽屉的唯一标识符

**type** (`string`)  
- 默认值：`"drawer"`  
- 说明：组件类型字符串，固定为 `"drawer"`

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制抽屉是否可见（注意：参考文档中使用 `modelValue` 表示此功能，可能存在命名差异）

**title** (`string`)  
- 默认值：`"标题"`  
- 说明：抽屉顶部显示的标题文本

**position** (`string`)  
- 默认值：`"right"`  
- 说明：抽屉弹出的位置，常见值包括 `"left"`、`"right"`、`"top"`、`"bottom"`

**width** (`number`)  
- 无默认值  
- 说明：抽屉的宽度（单位为像素）。参考文档中提到也支持 `string` 类型（如 `'50%'`），但 Schema 中仅定义为 `number`

**showMask** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示遮罩层（蒙层）

**allowClickMaskToClose** (`boolean`)  
- 默认值：`true`（来自参考文档）  
- 说明：是否允许点击蒙层关闭抽屉  
- 注意：此属性在 Schema 中未定义，但参考文档明确列出，应视为有效属性

**beforeClose** (`function`)  
- 默认值：`() => true`  
- 说明：关闭前的回调函数，返回 `false` 可阻止关闭  
- 注意：此属性在 Schema 中未定义，但参考文档明确列出

**class** (`string`)  
- 默认值：`""`  
- 说明：自定义 CSS 类名，多个类名以空格分隔  
- 来源：通过 `appearance.class` 配置（Schema）或直接作为顶层属性（参考文档）

**style** (`string`)  
- 无默认值  
- 说明：内联样式字符串（如 `"color: red;"`）  
- 来源：`appearance.style`

**backgroundColor** (`string`)  
- 默认值：`"#fff"`  
- 说明：抽屉背景色  
- 注意：此属性在 Schema 中未定义，但参考文档列出

**height** (`number | string`)  
- 默认值：`300`  
- 说明：抽屉高度  
- 注意：Schema 中未定义 `height`，仅定义了 `width`

**showClose** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示右上角关闭按钮  
- 注意：Schema 中未定义此属性

**maskClass** (`string`)  
- 默认值：`""`  
- 说明：自定义蒙层的 CSS 类名  
- 注意：Schema 中未定义

### 外观配置 (appearance)

**class** (`string`)  
- 说明：自定义 CSS 类名

**style** (`string`)  
- 说明：内联样式字符串

### 工具栏配置 (toolbar)

**id** (`string`)  
- 说明：工具栏唯一标识

**type** (`string`)  
- 默认值：`"response-toolbar"`  
- 说明：工具栏类型

**alignment** (`string`)  
- 默认值：`"right"`  
- 说明：响应式工具栏按钮的对齐方式

**buttons** (`array`)  
- 默认值：`[]`  
- 说明：工具栏中的按钮项列表

**appearance.class** (`string`)  
- 默认值：`"col-3"`  
- 说明：工具栏外观类名

---

## 使用场景

**基本用法**  
演示文件：`demos/drawer/basic.vue`

**打开位置**  
演示文件：`demos/drawer/position.vue`

**渲染在DOM内**  
演示文件：`demos/drawer/host.vue`

> 注：参考文档中“显示入口”示例被注释，暂不纳入。

---

## 示例与演示

Reference 文档提供了以下演示文件：
- `demos/drawer/basic.vue` - 基本用法
- `demos/drawer/position.vue` - 不同弹出位置（左、右、上、下）
- `demos/drawer/host.vue` - 将抽屉渲染到指定 DOM 容器内（而非 body）

---

## 重要提示

- ⚠️ **属性命名差异**：Schema 使用 `visible` 控制显隐，而参考文档使用 `modelValue`（Vue 3 的 v-model 绑定标准）。实际实现中可能两者并存或已映射。
- ⚠️ **类型不一致**：`width` 在 Schema 中为 `number`，但参考文档支持 `number | string`；`height` 仅在参考文档中出现。
- 📝 **缺失属性**：`allowClickMaskToClose`、`beforeClose`、`showClose`、`maskClass`、`backgroundColor`、`height` 等属性在 Schema 中未定义，但参考文档明确支持，应视为有效配置项。
- 🔒 **必填字段**：根据 Schema，`id`、`type` 和 `contents` 为必填项，但 `contents` 未在属性列表中定义，可能通过插槽或子组件传递内容。

---

> 💡 **建议**：在实际项目中，优先以参考文档列出的属性为准，因其更贴近用户使用接口；Schema 可能未完全同步最新 API。