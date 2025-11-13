
import { ExtractPropTypes } from "vue";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import { schemaMapper } from "./schema/schema-mapper";
import fieldsetSchema from './schema/fieldset.schema.json';
import { schemaResolver } from './schema/schema-resolver';

export const fieldsetProps = {
    /** 组件自定义样式 */
    customClass: { type: String, default: '' },
    customStyle: { type: String, default: '' },

    /** 标题 */
    title: { type: String, default: '' }

} as Record<string, any>;
export type FieldsetProps = ExtractPropTypes<typeof fieldsetProps>;
export const fieldsetDesignerProps = Object.assign({}, fieldsetProps, {
    componentId: { type: String, default: '' }
});
export type FieldsetDesignerProps = ExtractPropTypes<typeof fieldsetDesignerProps>;

export const propsResolver = createPropsResolver<FieldsetProps>(fieldsetProps, fieldsetSchema, schemaMapper, schemaResolver);
