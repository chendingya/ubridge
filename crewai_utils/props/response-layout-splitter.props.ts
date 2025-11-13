
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import { ExtractPropTypes } from "vue";
import responseLayoutSplitterSchema from './schema/response-layout-splitter.schema.json';

export const responseLayoutSplitterProps = {
    layout: { type: Array<object> }
} as Record<string, any>;

export type ResponseLayoutSplitterProps = ExtractPropTypes<typeof responseLayoutSplitterProps>;

export const responseLayoutSplitterPropsResolver = createPropsResolver<ResponseLayoutSplitterProps>(responseLayoutSplitterProps, responseLayoutSplitterSchema);


