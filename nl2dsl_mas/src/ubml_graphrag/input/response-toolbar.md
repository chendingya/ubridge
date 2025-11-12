# Response Toolbar 响应式工具条（`response-toolbar`）

Response Toolbar 是一个可以根据屏幕尺寸自定义调整显示按钮个数的响应式工具条组件，适用于需要在不同设备上动态展示操作按钮的场景。

---

## 属性说明

**`id`** (`string`)  
- 必填  
- 说明：组件的唯一标识符。

**`type`** (`string`)  
- 默认值：`"response-toolbar"`  
- 说明：组件类型字符串，用于标识该组件为响应式工具条。

**`alignment`** (`string`)  
- 默认值：`"right"`  
- 说明：工具条内按钮的对齐方式。  
- 可选值：`"left"` | `"right"` | `"center"`

**`buttons`** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：工具条中包含的按钮项列表，每一项需符合 `ResponseToolbarItem` 接口定义。

**`buttonSize`** (`string`)  
- 默认值：`""`  
- 说明：按钮尺寸（Schema 中未详细说明具体可选值，实际使用时参考 UI 框架支持的尺寸）。

**`visible`** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个工具条是否可见。

### 外观配置 (`appearance`)

**`class`** (`string`)  
- 默认值：`""`  
- 说明：自定义 CSS 类名，用于扩展或覆盖默认样式。

---

## 按钮项定义（`ResponseToolbarItem`）

每个按钮项需满足以下接口：

```typescript
interface ResponseToolbarItem {
    /** 工具栏项唯一标识 */
    id: string;
    /** 图标类名或路径 */
    icon: string;
    /** 按钮文本 */
    text: string;
    /** 是否启用（可点击） */
    enable: boolean;
    /** 是否可见 */
    visible: boolean;
    /** 点击事件处理器 */
    onClick: ($event: MouseEvent, itemId: string) => void;
    /** 是否启用提示 */
    tipsEnable?: boolean;
    /** 提示文本 */
    tipsText?: string;
}
```

---

## 使用场景与演示

### 基本用法  
演示文件：`demos/response-toolbar/basic.vue`

### 显示图标  
演示文件：`demos/response-toolbar/useicon.vue`

### 显示提示（Tooltip）  
演示文件：`demos/response-toolbar/tips.vue`

### 控制可见性  
演示文件：`demos/response-toolbar/visible.vue`

### 设置对齐方式  
演示文件：`demos/response-toolbar/alignment.vue`

### 自定义样式  
演示文件：`demos/response-toolbar/custom-class.vue`

> 💡 注意：参考文档中的 `customClass` 属性在 JSON Schema 中对应为 `appearance.class`，两者为同一配置项的不同命名方式。建议在 UBML 或 JSON 配置中使用 `appearance.class`。

---

## 示例结构（JSON 配置示意）

```json
{
  "id": "toolbar-1",
  "type": "response-toolbar",
  "alignment": "right",
  "visible": true,
  "appearance": {
    "class": "my-custom-toolbar"
  },
  "buttons": [
    {
      "id": "save",
      "icon": "save-icon",
      "text": "保存",
      "enable": true,
      "visible": true,
      "tipsEnable": true,
      "tipsText": "保存当前内容"
    }
  ]
}
```

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/response-toolbar.schema.json`
- **必填字段**: `id`, `type`, `buttons`
- **组件类型**: `response-toolbar`
- **插槽支持**: 暂不支持插槽

> ⚠️ 注意：参考文档中使用的属性名 `items` 在 JSON Schema 中对应为 `buttons`，实际配置时应使用 `buttons`。