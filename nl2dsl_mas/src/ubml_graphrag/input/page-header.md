# 页头组件 (page-header)

## 属性说明

**id** (`string`)
- 必填
- 说明：The unique identifier for a Page Header

**type** (`string`)
- 默认值：`page-header`
- 必填
- 说明：The type string of Page Header component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义样式类名（class）和行内样式（style），便于主题定制或局部覆盖。
- 子属性：
  - **class** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)
  - **style** (`string`)  
    - 无默认值  
    - 说明：(Schema 中无描述)

**showIcon** (`boolean`)
- 默认值：`true`
- 说明：是否在页头左侧显示图标，默认显示。设为 false 可隐藏图标区域。

**icon** (`string`)
- 默认值：`f-icon-page-title-record`
- 说明：指定页头图标的样式名称，通常为 Farris Design 图标库中的类名，默认为 'f-icon-page-title-record'。

**iconClass** (`string`)
- 默认值：`f-text-orna-bill`
- 说明：为图标元素附加的自定义 CSS 类名，可用于控制颜色、背景等样式，默认为 'f-text-orna-bill'。

**title** (`string`)
- 默认值：`""`
- 说明：页头主标题文本内容，支持动态绑定，默认为空字符串。

**subTitle** (`string`)
- 默认值：`""`
- 说明：页头副标题文本内容，通常用于补充说明，默认为空字符串。

**toolbar** (`object`)
- 无默认值
- 说明：(Schema 中无描述)
- 子属性：
  - **appearance** (`object`)  
    - 默认值：未显式定义（但 class 有默认值）  
    - 说明：用于设置工具栏容器的自定义样式类名，默认为 'col-6'，可调整宽度占比或布局。  
    - 子属性：
      - **class** (`string`)  
        - 默认值：`col-6`  
        - 说明：(Schema 中无描述)
  - **id** (`string`)  
    - 无默认值  
    - 说明：工具栏组件的唯一标识符，用于事件绑定或状态管理，建议保持唯一性。
  - **type** (`string`)  
    - 默认值：`response-toolbar`  
    - 说明：工具栏类型标识，固定为 'response-toolbar'，用于内部组件识别与渲染逻辑。
  - **alignment** (`string`)  
    - 默认值：`right`  
    - 说明：The alignment of Response Toolbar Button.
  - **buttons** (`array`)  
    - 默认值：`[]`  
    - 说明：The items of Response Toolbar.

**buttonClass** (`string`)
- 默认值：`col-6`
- 说明：按钮组容器的自定义样式类名，默认为 'col-6'，用于控制按钮区域宽度或布局。

**titleContentClass** (`string`)
- 默认值：`""`
- 说明：左侧标题区域插槽的自定义样式类名，配合插槽 titleContent 使用，用于定制标题区外观。

**contentClass** (`string`)
- 默认值：`""`
- 说明：中间内容区域插槽的自定义样式类名，配合插槽 content 使用，用于定制内容区外观。

**downContentClass** (`string`)
- 默认值：`""`
- 说明：下方扩展区域插槽的自定义样式类名，配合插槽 downContent 使用，用于定制扩展区外观。

**showPagination** (`boolean`)
- 默认值：`false`
- 说明：是否显示翻页图标按钮（向前/向后），默认不显示，适用于卡片类单据导航场景。

**prePaginationDisabled** (`boolean`)
- 默认值：`true`
- 说明：控制“向前翻页”按钮是否禁用，默认禁用（true），适用于首条记录时禁用前翻。

**nextPaginationDisabled** (`boolean`)
- 默认值：`false`
- 说明：控制“向后翻页”按钮是否禁用，默认不禁用（false），适用于末条记录时禁用后翻。

**visible** (`boolean`)
- 默认值：`true`
- 说明：控制整个页头组件是否可见，默认可见。设为 false 将隐藏整个组件。

**buttonsVisible** (`boolean`)
- 默认值：`true`
- 说明：控制工具栏按钮组是否可见，默认可见。设为 false 可仅隐藏按钮而不影响标题区域。

## 技术规范
- Schema ID: https://farris-design.gitee.io/page-header.schema.json
- 必填字段: `id`, `type`
- 组件类型: object