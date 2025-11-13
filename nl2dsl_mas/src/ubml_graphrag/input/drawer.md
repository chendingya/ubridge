# Drawer 抽屉 (drawer)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：抽屉的唯一标识符。

**type** (`string`)  
- 默认值：`drawer`  
- 说明：组件类型字符串，固定为 `drawer`。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制抽屉是否可见。

**title** (`string`)  
- 默认值：`"标题"`  
- 说明：抽屉的标题文本。

**position** (`string`)  
- 默认值：`"right"`  
- 说明：抽屉弹出的位置。

**width** (`number`)  
- 默认值：无  
- 说明：抽屉的宽度（单位为像素）。

**showMask** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示遮罩层。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**toolbar** (`object`)  
- 默认值：无  
- 说明：工具栏配置。
  - **id** (`string`)：工具栏唯一标识。
  - **type** (`string`)：默认为 `"response-toolbar"`。
  - **alignment** (`string`)：按钮对齐方式，默认为 `"right"`。
  - **buttons** (`array`)：工具栏按钮项列表，默认为空数组。
  - **appearance** (`object`)：
    - **class** (`string`)：默认为 `"col-3"`，用于设置工具栏外观类。

> 注意：参考文档中提到的 `allowClickMaskToClose`、`beforeClose`、`maskClass`、`backgroundColor`、`height`、`modelValue`、`showClose` 等属性在 JSON Schema 中未定义，因此不作为标准属性纳入。若需使用，请确认是否属于运行时扩展或框架特定实现。

## 使用场景

- **基本用法**：展示基础抽屉功能。
- **打开位置**：支持从不同方向（如左侧、右侧）弹出抽屉。
- **渲染在 DOM 内**：将抽屉挂载到指定容器而非 body 根节点。

## 示例与演示

- 基本用法：`{demos/drawer/basic.vue}`
- 打开位置：`{demos/drawer/position.vue}`
- 渲染在 DOM 内：`{demos/drawer/host.vue}`

## 技术规范

- Schema ID: `https://farris-design.gitee.io/drawer.schema.json`
- 必填字段: `id`, `type`, `contents`
- 组件类型: `object`