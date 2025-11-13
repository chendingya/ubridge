# 单选组 (radio-group)

`radio-group` 是一个用于从一组互斥选项中选择单一值的输入组件，常用于表单场景。

## 属性说明

**id** (`string`)  
- 默认值：无  
- 说明：组件的唯一标识符。

**type** (`string`)  
- 默认值：`"radio-group"`  
- 必填  
- 说明：组件类型字符串，固定为 `"radio-group"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：外观配置对象，包含 `class` 和 `style` 字段。
  - **class** (`string`)：附加的 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**binding** (`object`)  
- 默认值：`{}`  
- 说明：数据绑定相关配置（具体结构由运行时框架决定）。

**disabled** (`boolean`)  
- 默认值：`false`  
- 说明：是否禁用整个单选组。设为 `true` 时所有选项不可交互。

**readonly** (`boolean`)  
- 默认值：`false`  
- 说明：是否只读。与 `disabled` 不同，只读状态下仍可聚焦但不能更改值。

**required** (`boolean`)  
- 默认值：`false`  
- 说明：是否为必填项，影响表单验证逻辑。

**tabindex** (`number`)  
- 默认值：`-1`  
- 说明：组件的 tab 键导航顺序索引。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：是否显示该组件。设为 `false` 时组件不渲染或隐藏。

**textField** (`string`)  
- 默认值：`"name"`  
- 说明：指定数据项中用于显示文本的字段名。

**valueField** (`string`)  
- 默认值：`"value"`  
- 说明：指定数据项中用于实际值的字段名。

**dataSourceType** (`string`)  
- 默认值：`"static"`  
- 说明：数据源类型，当前默认支持静态数据（`"static"`），其他类型可能需配合 `bindDataSource` 使用。

**data** (`array`)  
- 默认值：无（Schema 中未设默认值，参考文档默认为 `[]`）  
- 说明：单选组的数据源数组，每个元素应包含 `textField` 和 `valueField` 指定的字段。

**bindDataSource** (`string`)  
- 默认值：`""`  
- 说明：绑定的动态数据源标识符（如变量名或路径），用于非静态数据场景。

**direction** (`string`)  
- 默认值：`"horizontal"`  
- 说明：单选项的排列方向。
- 可选值：`"horizontal"` | `"vertical"`

## 使用场景

- **基本用法**：提供一组互斥选项供用户选择其一。
- **禁用状态**：在特定条件下禁止用户修改选项。
- **排列方式**：支持横向或纵向布局以适应不同 UI 需求。
- **模板自定义**：通过插槽或模板定制单选项的展示形式（参考 `radio_template.vue`）。
- **按钮样式**：将单选项渲染为按钮风格（参考 `radio_button.vue`）。

## 示例与演示

- 基本用法：`{demos/radio-group/basic.vue}`
- 禁用状态：`{demos/radio-group/disable.vue}`
- 排列方式：`{demos/radio-group/alignment.vue}`
- 单选模板：`{demos/radio-group/radio_template.vue}`
- 按钮样式：`{demos/radio-group/radio_button.vue}`

## 事件

- **changeValue**：当用户切换选中项时触发，携带新选中的值。

## 数据结构

组件期望的数据项结构如下（可通过 `textField` / `valueField` 映射）：

```ts
interface RadioItem {
  value: any; // 实际值
  name: any;  // 显示文本
}
```

运行时接口（供内部使用）：
```ts
export interface Radio {
    value: ComputedRef<any>;
    name: ComputedRef<any>;
}

export interface ChangeRadio {
    enumData: ComputedRef<Array<Radio>>;
    getValue(item: Radio): any;
    getText(item: Radio): any;
    onClickRadio: (item: Radio, $event: Event) => void;
}
```

> 注：参考文档中提到的 `enumData` 属性在 Schema 中不存在，已被 `data` 替代，属废弃字段。

## 技术规范

- Schema ID: `https://farris-design.gitee.io/radio-group.schema.json`
- 必填字段: `type`
- 组件类型: `object`
- 忽略字段（非核心配置）: `id`, `appearance`, `binding`, `visible`