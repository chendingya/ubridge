
import { ExtractPropTypes, PropType } from "vue";
import { DataColumn, RowOptions } from "@farris/ui-vue/components/data-view";
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import propertyConfig from './property-config/transfer.property-config.json';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import transferSchema from './schema/transfer.schema.json';
import draggableItemComponent from "@/components/list-view/src/components/item/draggable-item.component";

export const transferProps = {
    dataSource: {
        type: Array<object>, default: []
    },
    displayType: { type: String, default: 'List' },
    enableSearch: { type: Boolean, default: true },
    identifyField: { type: String, default: 'id' },
    textField: { type: String, default: 'name' },
    placeholder: { type: String, default: '' },
    selections: { type: Array<object>, default: [] },
    selectionValues: { type: Array<string>, default: [] },
    virtualized: { type: Boolean, default: false },
    rowOption: { type: Object as PropType<RowOptions> },
    columns: {
        type: Array<DataColumn>, default: [
            { field: 'name', title: '', dataType: 'string', width: '100%' }
        ]
    },
    /** 删除右侧已选数据前的检查方法，返回值为true时可以删除当前数据 */
    checkBeforeRemoveItem: { type: Function, default: null },
    /** 已选项的样式*/
    selectedItemClass: {
        Type: [String, Function] as PropType<string | ((item: any) => string)>, default: 'draggable-item--text-truncate', validator: (value: unknown): boolean => {
            return typeof value === 'string' || typeof value === 'function'
        }
    },
} as Record<string, any>;

export type TransferProps = ExtractPropTypes<typeof transferProps>;

export const propsResolver = createPropsResolver<TransferProps>(transferProps, transferSchema, schemaMapper, schemaResolver, propertyConfig);
