import { ExtractPropTypes } from 'vue';
import { createPropsResolver, createSectionEventHandlerResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { ResponseToolbarProps, responseToolbarProps } from '@farris/ui-vue/components/response-toolbar';
import { schemaResolver as responseSchemaResolver } from '@farris/ui-vue/components/response-toolbar/designer';
import { SectionProps, sectionProps } from '@farris/ui-vue/components/section';
import { schemaMapper } from '../schema/schema-mapper';
import { schemaResolver } from '../schema/schema-resolver';
import sectionSchema from '../schema/section.schema.json';
import sectionToolbarSchema from '../schema/section-toolbar.schema.json';

export const propsResolver = createPropsResolver<SectionProps>(sectionProps, sectionSchema, schemaMapper, schemaResolver);
export const eventHandlerResolver = createSectionEventHandlerResolver();
export const sectionDesignProps = Object.assign({}, sectionProps, { componentId: { type: String, default: '' } });
export type SectionDesignProps = ExtractPropTypes<typeof sectionDesignProps>;
export const sectionToolbarPropsResolver = createPropsResolver<ResponseToolbarProps>(
    responseToolbarProps, sectionToolbarSchema, schemaMapper, responseSchemaResolver
);

