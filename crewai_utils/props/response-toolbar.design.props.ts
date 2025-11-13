import { ExtractPropTypes, PropType } from 'vue';
import { createPropsResolver, createResponseToolbarEventHandlerResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { ResponseToolbarProps,ResponseToolbarItem, responseToolbarProps, ButtonAlignment } from '@farris/ui-vue/components/response-toolbar';
import { schemaMapper } from '../schema/schema-mapper';
import { schemaResolver } from '../schema/schema-resolver';
import responseToolbarSchema from '../schema/response-toolbar.schema.json';
import responseToolbarItemSchema from '../schema/response-toolbar-item.schema.json';

export const responseToolbarDesignProps = Object.assign({}, responseToolbarProps, {
    componentId: { type: String, default: '' }
});
export type ResponseToolbarDesignProps = ExtractPropTypes<typeof responseToolbarDesignProps>;

export const propsResolver = createPropsResolver<ResponseToolbarProps>(
    responseToolbarProps, responseToolbarSchema, schemaMapper, schemaResolver
);

export const responseToolbarItemDesignProps = {
    id: { type: String, default: '' },
    item:{type: Object as PropType<ResponseToolbarItem>, default: {} },
    items: { type: Object as PropType<ResponseToolbarItem>, default: {} },
    class: { type: String, default: 'btn-secondary' },
    text: { type: String, default: '' },
    disabled: {type: Boolean, default: false},
    icon: { type: String, default: '' },
    componentId: { type: String, default: '' },
    // 是否展开子级
    expanded: { type: Boolean, default: false },
    alignment: { Type: String as PropType<ButtonAlignment>, default: 'right' },
    // 下拉按钮分离
    split: { type: Boolean, default: false },
     // 是否下拉
     isDP: { type: Boolean, default: false },
     // 是否下拉项
     isDPItem: { type: Boolean, default: false }
} as Record<string, any>;

export type ResponseToolbarItemDesignProps = ExtractPropTypes<typeof responseToolbarItemDesignProps>;
export const itemPropsResolver = createPropsResolver<ResponseToolbarItemDesignProps>(
    responseToolbarItemDesignProps, responseToolbarItemSchema, undefined, schemaResolver
);

export const eventHandlerResolver = createResponseToolbarEventHandlerResolver();
