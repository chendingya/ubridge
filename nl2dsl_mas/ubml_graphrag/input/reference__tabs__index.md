<!-- Source: references/tabs/index.md -->

# 参考文档：index

# Tabs 标签页

Tabs 是标签页容器组件，通过切换标签，显示不同内容。内容区域可放置表格、Form、ListView 等。Tabs 纵向划分为：头部区域、内容区域。头部区域横向划分为：标题区、工具栏区。

## 基本用法

:::vdemo

```vue
{demos/tabs/basic.vue}
```

:::

## 下拉面板展示多标签

:::vdemo

```vue
{demos/tabs/more-tabs.vue}
```

:::

## 展示类型-胶囊

:::vdemo

```vue
{demos/tabs/pill.vue}
```

:::

## 展示类型-填充

:::vdemo

```vue
{demos/tabs/tab-type.vue}
```

:::

## 展示类型-OnePage

:::vdemo

```vue
{demos/tabs/one-page.vue}
```

:::

## 填充内容区域

:::vdemo

```vue
{demos/tabs/tab-content-fill.vue}
```

:::

## 标签位置

:::vdemo

```vue
{demos/tabs/position.vue}
```

:::

## 头部区域扩展

:::vdemo

```vue
{demos/tabs/header-extend.vue}
```

:::

## 标题自适应宽度

:::vdemo

```vue
{demos/tabs/header.vue}
```

:::

## 子标签属性

:::vdemo

```vue
{demos/tabs/tab-page.vue}
```

:::

## 工具栏按钮

:::vdemo

```vue
{demos/tabs/toolbar.vue}
```

:::

## 是否可见

:::vdemo

```vue
{demos/tabs/visible.vue}
```

:::

## 禁用标签

:::vdemo

```vue
{demos/tabs/disable.vue}
```

:::

## 隐藏标签

:::vdemo

```vue
{demos/tabs/hide.vue}
```

:::

## 删除标签

:::vdemo

```vue
{demos/tabs/close.vue}
```

:::

## 事件

:::vdemo

```vue
{demos/tabs/events.vue}
```

:::

## 类型

```typescript
export type TabType = 'fill' | 'pills' | 'default'
export type TabPosition = 'left' | 'right' | 'top' | 'bottom'
```

## Tabs 属性

| 属性名           | 类型                    | 默认值    | 说明                                                                              |
| :--------------- | :---------------------- | :-------- | :-------------------------------------------------------------------------------- |
| tabType          | `string as TabType`     | 'default' | 标签页显示样式                                                                    |
| autoTitleWidth   | `boolean`               | false     | 是否自动调整标题宽度，为true，则标题显示全部字符；为false，标题最多显示 20 个字符 |
| titleLength      | `number`                | 7         | 标题宽度                                                                          |
| position         | `string as TabPosition` | 'top'     | 显示页签的位置                                                                    |
| showDropDwon     | `boolean`               | false     | 是否显示页签导航下拉按钮                                                          |
| showTooltips     | `boolean`               | false     | 是否显示标题提示信息                                                              |
| scrollStep       | `number`                | 10        | 通过滚动鼠标切换页签的步长，默认是 10px                                           |
| autoResize       | `boolean`               | false     | 是否允许自动调整页签高度                                                          |
| removeable       | `boolean`               | false     | 是否支持关闭标签页。在tabType指定pills胶囊展示时，不支持此属性。                                                              |
| width            | `number`                | --        | 组件宽度                                                                          |
| height           | `number`                | --        | 组件高度                                                                          |
| searchBoxVisible | `boolean`               | false     | 是否显示页签搜索框                                                                |
| titleWidth       | `number`                | --        | 标题宽度                                                                          |
| customClass      | `string`                | --        | 标签自定义样式                                                                    |
| activeId         | `string`                | --        | 指定选中的页签（值为页签标识）                                                    |
| fill             | `boolean`               | false     | 是否启用填充占满外层容器,默认false不填充                                          |
| justifyContent   | `string`                | left      | left 左对齐，center 居中对齐，right 右对齐,默认左对齐                             |
| visible          | `boolean`               | true      | 标签页是否可见                                                                    |

## TabPage 属性

| 属性名          | 类型                         | 默认值          | 说明                                                            |
| :-------------- | :--------------------------- | :-------------- | :-------------------------------------------------------------- |
| tabWidth        | `number`                     | -1 不限定宽度   | 指定标签的宽度                                                  |
| id              | `string`                     | --              | 指定标签的唯一标识                                              |
| title           | `string`                     | --              | 指定标题                                                        |
| selected        | `boolean`                    | false           | 选中状态                                                        |
| disabled        | `boolean`                    | false           | 禁用状态                                                        |
| removeable      | `boolean`                    | false           | 是否可删除                                                      |
| show            | `boolean`                    | true            | 是否显示                                                        |
| toolbar         | `Array<ToolbarContentsConf>` | --              | 指定标签的工具栏                                                |
| toolbarPosition | `inHead，inContent`          | inHead 在标题栏 | 指定按钮工具栏的位置，inHead 在标题栏区域，inContent 在内容区域 |

## ToolbarContentsConf

| 属性名     | 类型         | 默认值        | 说明           |
| :--------- | :----------- | :------------ | :------------- |
| id         | `string`     | -1 不限定宽度 | 唯一标识       |
| disable    | `boolean`    | true          | 按钮是否禁用   |
| title      | `string`     | --            | 按钮文字       |
| click      | `function`   | () => void    | 按钮的点击事件 |
| appearance | `{class:''}` | --            | 按钮样式       |

## 事件

| 事件名    | 参数                                                                                          | 说明             |
| :-------- | :-------------------------------------------------------------------------------------------- | :--------------- |
| tabRemove | `{"removeIndex":删除标签页的索引,"removeId":删除标签页的ID","activeId":删除后当前标签页的ID}` | 删除标签页时触发 |
| tabChange | `{"prevId":前标签页ID,"nextId":现在标签页ID}`                                                 | 切换标签页时触发 |

## 插槽

::: tip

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
    <f-tab-page id="tab1" title="显示列">可以在此处放置其他控件、内容，标签页 1</f-tab-page>
    <f-tab-page id="tab2" title="排序列">可以在此处放置其他控件、内容，标签页 2</f-tab-page>
    <f-tab-page id="tab3" title="更多配置">可以在此处放置其他控件、内容，标签页 3</f-tab-page>  

 </f-tabs>
```

:::
