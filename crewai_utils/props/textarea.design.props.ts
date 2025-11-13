import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { TextAreaProps, textAreaProps } from '@farris/ui-vue/components/textarea';
import { schemaMapper } from '../schema/schema-mapper';
import textareaSchema from '../schema/textarea.schema.json';
import { schemaResolver } from '../schema/schema-resolver';
export const textAreaDesignProps = Object.assign({}, textAreaProps, {
    readonly: {}
});

export type TextAreaDesignProps = ExtractPropTypes<typeof textAreaDesignProps>;

export const propsResolver = createPropsResolver<TextAreaProps>(textAreaProps, textareaSchema, schemaMapper, schemaResolver);
