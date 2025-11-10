<!-- Source: references/order/index.md -->

# 参考文档：index

# Order 排序

Order排序组件

## 基本用法

:::vdemo

```vue
{demos/order/basic.vue}
```
::: 

## 类型

```typescript
type OrderedItem {
    id: string;
    name: string;
    order: SortType;
}
```

## 属性

| 属性名     | 类型             | 默认值 | 说明                              |
| :--------- | :--------------- | :----- | :-------------------------------- |
| dataSource      | `OrderedItem[]`         |   []   | 排序列数据源                          |
| items      | `OrderedItem[]`         |   []    | 当前排序数组                          |


## 事件
| 事件名     |  说明                              |
| :--------- | :-------------------------------- |
| change      |  排序列、排序方式、排序顺序发生变更、添加排序列后的变更事件,返回值格式同`属性`                          |
