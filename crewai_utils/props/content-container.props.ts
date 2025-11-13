
import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import contentContainerSchema from './schema/content-container.schema.json';
import { schemaResolver } from './schema/schema-resolver';

export const contentContainerProps = {
    customClass: { type: String, default: '' },
    customStyle: { type: String, default: '' },
    /** 控制是否可见 */
    visible: { type: Boolean, default: true }
} as Record<string, any>;

export type ContentContainerPropsType = ExtractPropTypes<typeof contentContainerProps>;

export const propsResolver = createPropsResolver<ContentContainerPropsType>(contentContainerProps, contentContainerSchema, schemaMapper, schemaResolver);
