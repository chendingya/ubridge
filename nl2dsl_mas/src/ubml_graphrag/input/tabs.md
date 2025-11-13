# Tabs 标签页 (`tabs`)

Tabs 是标签页容器组件，通过切换标签显示不同内容。内容区域可放置表格、Form、ListView 等。Tabs 纵向划分为：头部区域、内容区域；头部区域横向划分为：标题区、工具栏区。

## 属性说明

**id** (`string`)  
- 必填  
- 说明：Tabs 组件的唯一标识符。

**type** (`string`)  
- 默认值：`"tabs"`  
- 说明：组件类型字符串，固定为 `"tabs"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件的外观样式。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**contents** (`array`)  
- 必填  
- 默认值：`[]`  
- 说明：Tab 页面内容数组，每个元素应为 `TabPage` 配置对象（见下文子标签属性）。

**autoTitleWidth** (`boolean`)  
- 默认值：`false`  
- 说明：是否自动调整标题宽度。设为 `true` 时标题显示全部字符；设为 `false` 时标题最多显示 `titleLength` 个字符。

**titleWidth** (`number`)  
- 默认值：无  
- 说明：指定标题宽度（单位：字符数或像素，具体取决于实现）。若未设置，则使用 `titleLength` 控制截断长度。

**titleLength** (`number`)  
- 默认值：`7`  
- 说明：当 `autoTitleWidth` 为 `false` 时，标题最多显示的字符数。

**fill** (`boolean`)  
- 默认值：`false`  
- 说明：是否启用填充模式，使内容区域占满外层容器。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制整个 Tabs 组件是否可见。

## 使用场景

- 基本用法
- 下拉面板展示多标签
- 胶囊样式（`pills`）
- 填充样式（`fill`）
- OnePage 模式
- 内容区域填充
- 自定义标签位置（顶部、底部、左侧、右侧）
- 头部区域扩展（插槽）
- 标题自适应宽度
- 子标签配置（禁用、隐藏、删除等）
- 工具栏按钮集成
- 动态控制可见性
- 事件监听（切换、删除）

## 示例与演示

- `{demos/tabs/basic.vue}`：基本用法
- `{demos/tabs/more-tabs.vue}`：下拉面板展示多标签
- `{demos/tabs/pill.vue}`：胶囊样式
- `{demos/tabs/tab-type.vue}`：填充样式
- `{demos/tabs/one-page.vue}`：OnePage 模式
- `{demos/tabs/tab-content-fill.vue}`：内容区域填充
- `{demos/tabs/position.vue}`：标签位置调整
- `{demos/tabs/header-extend.vue}`：头部区域扩展
- `{demos/tabs/header.vue}`：标题自适应宽度
- `{demos/tabs/tab-page.vue}`：子标签属性配置
- `{demos/tabs/toolbar.vue}`：工具栏按钮
- `{demos/tabs/visible.vue}`：动态控制可见性
- `{demos/tabs/disable.vue}`：禁用标签
- `{demos/tabs/hide.vue}`：隐藏标签
- `{demos/tabs/close.vue}`：删除标签
- `{demos/tabs/events.vue}`：事件监听

## 子标签（TabPage）属性

每个 `contents` 数组中的元素代表一个 Tab 页面，支持以下属性：

- **id** (`string`)：标签唯一标识。
- **title** (`string`)：标签标题文本。
- **selected** (`boolean`)：是否默认选中。
- **disabled** (`boolean`)：是否禁用该标签。
- **removeable** (`boolean`)：是否允许关闭此标签（在 `pills` 样式下不支持）。
- **show** (`boolean`)：是否显示该标签。
- **tabWidth** (`number`)：指定标签宽度，默认 `-1` 表示不限定。
- **toolbar** (`Array<ToolbarContentsConf>`)：工具栏按钮配置。
- **toolbarPosition** (`string`)：工具栏位置，可选值：
  - `"inHead"`（默认）：位于标题栏区域
  - `"inContent"`：位于内容区域

### ToolbarContentsConf 结构

- **id** (`string`)：按钮唯一标识。
- **disable** (`boolean`)：是否禁用按钮，默认 `true`。
- **title** (`string`)：按钮文字。
- **click** (`function`)：点击回调函数。
- **appearance** (`object`)：按钮样式配置，如 `{ class: '' }`。

## 事件

- **tabRemove**：删除标签页时触发  
  参数：  
  ```json
  {
    "removeIndex": "删除标签页的索引",
    "removeId": "删除标签页的ID",
    "activeId": "删除后当前激活标签页的ID"
  }
  ```

- **tabChange**：切换标签页时触发  
  参数：  
  ```json
  {
    "prevId": "前一个标签页ID",
    "nextId": "当前激活的标签页ID"
  }
  ```

## 插槽（Slots）

支持在头部区域插入自定义内容：

- `#headerPrefix`：标题栏左侧扩展区域
- `#headerSuffix`：标题栏右侧扩展区域

示例：
```vue
<f-tabs>
  <template #headerPrefix>
    <div class="modal-title">
      <span class="modal-title-label">标题栏左侧</span>
    </div>
  </template>
  <template #headerSuffix>
    <div class="f-btn-icon f-bare">
      标题栏右侧
    </div>
  </template>
  <f-tab-page id="tab1" title="显示列">内容1</f-tab-page>
  <f-tab-page id="tab2" title="排序列">内容2</f-tab-page>
</f-tabs>
```

## 技术规范

- **Schema ID**: `https://farris-design.gitee.io/tabs.schema.json`
- **必填字段**: `id`, `type`, `contents`
- **组件类型**: `object`