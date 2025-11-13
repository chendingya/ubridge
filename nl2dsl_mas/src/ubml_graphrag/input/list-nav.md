# 列表导航组件 (list-nav)

## 属性说明

**id** (`string`)  
- 必填  
- 说明：列表导航组件的唯一标识符。

**type** (`string`)  
- 默认值：`"list-nav"`  
- 说明：组件类型字符串，固定为 `"list-nav"`。

**appearance** (`object`)  
- 默认值：`{}`  
- 说明：用于定义组件的外观样式。
  - **class** (`string`)：自定义 CSS 类名。
  - **style** (`string`)：内联样式字符串。

**contents** (`array`)  
- 默认值：`[]`  
- 必填  
- 说明：导航内容项数组，通常包含导航链接或子组件结构。

**size** (`object`)  
- 默认值：`null`  
- 说明：指定组件尺寸。
  - **width** (`number`)：宽度（像素）。
  - **height** (`number`)：高度（像素）。

**visible** (`boolean`)  
- 默认值：`true`  
- 说明：控制组件是否可见。

> ⚠️ 注意：参考文档中提到的 `title`、`collapsible`、`folded`、`disabled` 等属性未在 JSON Schema 中定义，可能属于运行时扩展属性或 Vue 组件封装层逻辑，不在本 Schema 规范范围内。

## 使用场景

- 页面布局中的主导航区域
- 支持侧边栏、顶部栏等位置的导航结构
- 需要支持展开/收起交互的导航面板

### 支持特性（来自参考文档）
- 可设置导航位置：左侧、右侧、顶部、底部
- 支持展开与收起功能
- 可配置初始展开/收起状态
- 支持禁用收折功能
- 提供多个插槽用于自定义标题、内容和底部区域

## 示例与演示

- 基本用法：`demos/list-nav/basic.vue`
- 设置尺寸：`demos/list-nav/size.vue`
- 使用插槽：`demos/list-nav/template.vue`
- 不启用收折：`demos/list-nav/collapse.vue`
- 禁用收折：`demos/list-nav/disabled.vue`
- 初始收折状态：`demos/list-nav/init-collapse.vue`
- 设置导航位置：`demos/list-nav/position.vue`
- 事件监听：`demos/list-nav/event.vue`

## 插槽（Slots）

- **navHeader**：导航标题区域
- **navContent**：导航内容区域
- **navFooter**：导航底部区域

```vue
<f-list-nav>
  <template #navHeader>导航标题区域</template>
  <template #navContent>导航内容区域</template>
  <template #navFooter>导航底部区域</template>
</f-list-nav>
```

## 事件

- **collapse**：点击收折按钮时触发  
  - 参数：`state: boolean`（`true` 表示收折，`false` 表示展开）

## 技术规范

- Schema ID: `https://farris-design.gitee.io/list-nav.schema.json`
- 必填字段: `id`, `type`, `contents`
- 组件类型: `object`

> ⚠️ 注意：参考文档中描述的部分属性（如 `title`, `collapsible`, `folded`, `disabled`）及 `position` 类型未在当前 JSON Schema 中体现，实际使用时需结合具体实现框架（如 Vue 组件）确认其支持情况。