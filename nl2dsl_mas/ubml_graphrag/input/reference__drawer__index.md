<!-- Source: references/drawer/index.md -->

# 参考文档：index

# Drawer 抽屉


## 基本用法

:::vdemo

```vue
{demos/drawer/basic.vue}
```

:::

## 打开位置

:::vdemo

```vue
{demos/drawer/position.vue}
```

:::

<!-- ## 显示入口

:::vdemo

```vue
{demos/drawer/showEntry.vue}
```

::: -->

## 渲染在DOM内

:::vdemo

```vue
{demos/drawer/host.vue}
```

:::

## 属性

| 属性 | 类型                | 默认值         |说明         |
| :----- | :------------------ | :----------- |:----------- |
| allowClickMaskToClose | `boolean` | true | 允许点击蒙层关闭对话框           |
| beforeClose | `function` | () => true | 关闭前事件                        |
| class | `string` | '' | 自定义样式，类名以空格隔开                           |
| maskClass | `string` | '' | 自定义蒙层样式，类名以空格隔开                   |
| backgroundColor  | `string` | #fff(白色) | 背景色     |
| height  | `number 或 string` | 300 | 高度 |
| modelValue  | `boolean` | false | 开启或者关闭 |
| position  | `string` | right | 弹出位置 |
| showClose  | `boolean` | true | 是否展示关闭按钮 |
| title  | `string` | -- | 标题 |
| width  | `number 或 string` | 300 | 宽度 |

## 插槽

::: tip
暂无内容
:::



