import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import orderSchema from './schema/order.schema.json';
import { schemaResolver } from './schema/schema-resolver';
import propertyConfig from './property-config/order.property-config.json';

export type SortType = 'asc' | 'desc';

export interface OrderedItem {
    id: string;
    name: string;
    order: SortType;
}

export const orderProps = {
    /** 排序列数据源 */
    dataSource: { type: Array<object>, default: [] },
    /** 当前排序数组 */
    items: { type: Array<OrderedItem>, default: [] },
};

export type OrderProps = ExtractPropTypes<typeof orderProps>;

export const propsResolver = createPropsResolver(orderProps, orderSchema, schemaMapper, schemaResolver, propertyConfig);
