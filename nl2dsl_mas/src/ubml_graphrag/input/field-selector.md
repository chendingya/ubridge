# Field Selector（字段选择器）组件文档

Field Selector 组件用于在表单设计器中选择字段，支持多种绑定类型和数据源配置。

---

## 属性说明

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用组件

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读模式

**modelValue** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

**data** (`array`)  
- 默认值：`[]`  
- 说明：数据源，用于提供可选字段列表

**idField** (`string`)  
- 默认值：`"id"`  
- 说明：（Schema 中无描述）

**columns** (`array`)  
- 默认值：`[]`  
- 说明：（Schema 中无描述）

**title** (`string`)  
- 默认值：`"字段选择器"`  
- 说明：弹窗标题

**modalWidth** (`number`)  
- 默认值：`800`（Schema）/ `600`（Reference）⚠️ **存在差异**  
- 说明：弹窗宽度

**modalHeight** (`number`)  
- 默认值：`600`（Schema）/ `500`（Reference）⚠️ **存在差异**  
- 说明：弹窗高度

**multiSelect** (`boolean`)  
- 默认值：`false`  
- 说明：（Schema 中无描述）

**separator** (`string`)  
- 默认值：`","`  
- 说明：（Schema 中无描述）

**bindingData** (`array`)  
- 默认值：`[]`  
- 说明：绑定数据（注意：Reference 文档中标注类型为 `String`，但 Schema 定义为 `array`）⚠️ **类型不一致**

**textField** (`string`)  
- 默认值：`"code"`  
- 说明：文本字段名

**beforeOpenDialog** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

**editorParams** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

**onSubmitModal** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

**onFieldSelected** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

**repositoryToken** (`object`)  
- 默认值：`null`  
- 说明：（Schema 中无描述）

### 绑定类型配置（bindingType）

> ⚠️ 注意：`bindingType` 在 JSON Schema 中未定义，但在 Reference 文档中有详细说明。

**类型定义**：
```ts
interface BindingTypeOption {
    enable: boolean;                    // 是否启用
    data: Array<{ [key: string]: string }>; // 枚举数据源
    value: string;                      // 默认选项值
    textField: string;                  // 文本字段
    valueField: string;                 // 值字段
}
```

**默认值**：
```js
{
    enable: true,
    data: [
        { value: 'Form', text: '绑定字段' },
        { value: 'LocaleVariable', text: '绑定组件变量' },
        { value: 'RemoteVariable', text: '绑定表单变量' }
    ],
    value: 'Form',
    textField: 'text',
    valueField: 'value'
}
```

---

## 事件

**bindingTypeChanged**  
- 类型：`string`  
- 说明：绑定类型变化事件

**selected**  
- 类型：`Array<any>`  
- 说明：字段选择事件

> ⚠️ 注意：Schema 中定义了 `onFieldSelected` 属性（类型 object），可能与 `selected` 事件相关，但未明确说明其用途。

---

## 使用场景

**基本用法**  
演示文件：`demos/field-selector/basic.vue`

**仅选择数据字段**  
演示文件：`demos/field-selector/only-datafield.vue`

---

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/field-selector.schema.json`
- **组件类型**: `object`
- **必填字段**: 无（所有属性均有默认值）

> 💡 **重要提示**：  
> 1. `modalWidth` 和 `modalHeight` 在 Schema 与 Reference 中的默认值不一致，请以实际运行效果为准  
> 2. `bindingData` 类型在两份文档中定义不同（Schema 为 array，Reference 为 string）  
> 3. `bindingType` 属性在 Schema 中缺失，但 Reference 文档中有完整定义