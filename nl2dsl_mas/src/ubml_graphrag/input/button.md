# Button 按钮

Button 组件为不同使用场景提供了多种展示样式，支持自定义外观、状态控制及事件绑定。

---

## 属性说明

**id** (`string`)  
- 必填  
- 说明：标记组件的唯一标识

**type** (`string`)  
- 默认值：`"button"`（Schema 定义） / `"primary"`（参考文档）  
- 说明：按钮显示样式  
- 可选值（根据参考文档）：`"primary"` | `"warning"` | `"danger"` | `"success"` | `"link"` | `"secondary"`  
- ⚠️ **注意**：Schema 中默认值为 `"button"`，但参考文档中默认类型为 `"primary"`，实际使用时应以参考文档为准。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：按钮组件的外观样式配置对象  

### appearance.class (`string`)
- 说明：按钮组件的类名，用于自定义 CSS 样式

### appearance.style (`string`)
- 说明：按钮组件的内联样式字符串

**disable** (`boolean`)  
- 默认值：`false`  
- 说明：将按钮设置为禁用状态  
- 📝 **命名差异**：Schema 使用 `disable`，而参考文档使用 `disabled`，实际实现中建议统一为 `disabled`（更符合 HTML 规范）

**text** (`string`)  
- 默认值：`""`  
- 说明：按钮组件显示的文本内容

**textAlign** (`string`)  
- 默认值：`"left"`  
- 说明：按钮中文本的对齐方式  
- 可选值：`"left"` | `"middle"` | `"right"`

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制按钮是否可见（`false` 时隐藏元素）

**onClick** (`string`)  
- 默认值：`""`  
- 说明：按钮点击事件的处理逻辑标识（通常为方法名或表达式）

---

## 事件

**click**  
- 触发时机：用户点击按钮时  
- 参数：`EventEmitter<any>`（参考文档定义）  
- 对应属性：通过 `onClick` 字段绑定处理逻辑（Schema 方式）

---

## 类型定义（补充）

```typescript
type ButtonType = 'primary' | 'warning' | 'danger' | 'success' | 'link' | 'secondary';
type SizeType = 'small' | 'middle' | 'large';
```

> 💡 **注意**：虽然 Schema 中未直接包含 `size` 属性，但参考文档明确支持 `size` 控制按钮尺寸。建议在实际组件实现中扩展 `appearance` 或新增 `size` 属性以支持该功能。

---

## 使用场景

### 基本用法  
演示文件：`demos/button/basic.vue`

### 状态控制（如禁用、加载等）  
演示文件：`demos/button/status.vue`

### 尺寸调整  
演示文件：`demos/button/size.vue`

---

## 示例与演示

Reference 文档提供了以下演示文件：
- `demos/button/basic.vue` - 基本用法
- `demos/button/status.vue` - 状态管理（含禁用）
- `demos/button/size.vue` - 不同尺寸展示

> 🔔 **重要提示**：当前 JSON Schema 未包含 `size` 属性，若需支持尺寸控制，应在实际实现中扩展属性定义。

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/button.schema.json`
- **必填字段**: `id`, `type`
- **组件类型**: `button`（默认 type 值，但推荐使用 `'primary'` 等语义化类型）

> ✅ **最佳实践建议**：  
> - 使用 `disabled` 替代 `disable` 以符合 Web 标准  
> - 显式声明 `size` 属性以支持尺寸控制  
> - `onClick` 应关联到具体的事件处理器方法