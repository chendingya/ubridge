import { ExtractPropTypes } from 'vue';
import { tabsProps, TabsProps } from '@farris/ui-vue/components/tabs';
import { createPropsResolver, createTabsEventHandlerResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { ResponseToolbarProps, responseToolbarProps } from '@farris/ui-vue/components/response-toolbar';
import { schemaResolver as responseSchemaResolver } from '@farris/ui-vue/components/response-toolbar/designer';
import { schemaMapper } from '../schema/schema-mapper';
import { schemaResolver } from '../schema/schema-resolver';
import tabsSchema from '../schema/tabs.schema.json';
import tabToolbarSchema from '../schema/tab-toolbar.schema.json';
export const tabsPropsResolver = createPropsResolver<TabsProps>(tabsProps, tabsSchema, schemaMapper, schemaResolver);
export const tabsDesignProps = Object.assign({}, tabsProps, {
    componentId: { type: String, default: '' }
});
export type TabsDesignProps = ExtractPropTypes<typeof tabsDesignProps>;
export const tabsDesignPropsResolver = createPropsResolver<TabsDesignProps>(tabsDesignProps, tabsSchema, schemaMapper, schemaResolver);
export const eventHandlerResolver = createTabsEventHandlerResolver();
export const tabToolbarPropsResolver = createPropsResolver<ResponseToolbarProps>(
    responseToolbarProps, tabToolbarSchema, schemaMapper, responseSchemaResolver
);
