# 抽屉组件 (drawer)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for drawer

**type** (`string`)
- 默认值：`drawer`
- 必填
- 说明：The type string of drawer

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置抽屉的自定义样式类名与内联样式。
- 子属性：
  - **class** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)
  - **style** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制抽屉是否可见，对应双向绑定值 modelValue。

**title** (`string`)
- 默认值：`标题`
- 说明：抽屉顶部显示的标题文本。

**position** (`string`)
- 默认值：`right`
- 说明：抽屉弹出方向，可选值：left / right / top / bottom，默认从右侧弹出。

**width** (`number`)
- 无默认值
- 说明：抽屉宽度，支持数值（像素）或字符串（如 '50%'）。

**showMask** (`boolean`)
- 默认值：`true`
- 说明：是否显示背景遮罩层，遮罩层用于阻止用户与底层内容交互。

**toolbar** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **appearance** (`object`)  
    - 无默认值  
    - 说明：工具栏的外观配置，包括自定义样式类。  
    - 子属性：  
      - **class** (`string`)  
        - 默认值：`col-3`  
        - 说明：(Schema 中无描述)
  - **id** (`string`)  
    - 无默认值  
    - 说明：工具栏的唯一标识符，用于在组件树中定位或绑定事件。
  - **type** (`string`)  
    - 默认值：`response-toolbar`  
    - 说明：工具栏类型标识符，固定为 'response-toolbar'，用于框架识别组件类型。
  - **alignment** (`string`)  
    - 默认值：`right`  
    - 说明：The alignment of Response Toolbar Button.
  - **buttons** (`array`)  
    - 默认值：`[]`  
    - 说明：The items of Response Toolbar.

## 技术规范
- Schema ID: https://farris-design.gitee.io/drawer.schema.json
- 必填字段: `id`, `type`, `contents`
- 组件类型: object