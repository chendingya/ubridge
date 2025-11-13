
import { ExtractPropTypes } from 'vue';
import { tabPageProps, TabPageProps } from '@farris/ui-vue/components/tabs';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from '../schema/tab-page-schema-mapper';
import tabPageSchema from '../schema/tab-page.schema.json';

export const tabPagePropsResolver = createPropsResolver<TabPageProps>(tabPageProps, tabPageSchema, schemaMapper);
export const tabPageDesignProps = Object.assign({}, tabPageProps,
    {
        titleHtml: { type: String, default: '' },
    });
export type TabPageDesignProps = ExtractPropTypes<typeof tabPageDesignProps>;
export const tabPageDesignPropsResolver = createPropsResolver<TabPageProps>(tabPageDesignProps, tabPageSchema, schemaMapper);