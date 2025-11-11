<!-- Source: references/textarea/index.md -->

# 参考文档：index

# Textarea 多行文本框

Textarea 组件用来输入多行文本。

## 基础用法

:::vdemo

```vue
{demos/textarea/basic.vue}
```

:::

## 只读禁用

:::vdemo

```vue
{demos/textarea/disabled.vue}
```

:::

## 属性
| 属性名 | 类型     | 默认值 | 说明     |
| :----- | :------- | :----- | :------- |
| autoHeight     | `boolean` | false     | 自动撑开高度 |
| autofocus     | `boolean` | false     | 自动聚焦 |
| autocomplete     | `boolean` | false     | 自动完成 |
| allowUnlimtedWhenEmpty     | `boolean` | false     | 当设置文本长度为0，如果开启，支持无限制输入 |
| disabled     | `boolean` | false     | 禁用 |
| enableClear     | `boolean` | false     | 启用清空操作 |
| id     | `string` | ''     | 组件标识 |
| minLength     | `number` | 0     | 最小文本长度 |
| maxLength     | `number` | 无     | 最大文本长度 |
| modelValue     | `string` | ''     | 值，双向绑定 |
| placeholder     | `string` | ''     | 背景文字 |
| readonly     | `boolean` | false     | 只读 |
| rows     | `number` | 无    | 行数 |
| resizable     | `boolean` | false    | 允许拖拽调整大小 |
| focusOnCreated     | `boolean` | false   | 初始化后自动聚焦 |
| selectOnCreated     | `boolean` | false   | 初始化后自动选中 |
