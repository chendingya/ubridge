import { ExtractPropTypes } from "vue";

export const splitterFormComponentProps = {
    componentId: { type: String, default: '' },
    designerHostService: { type: Object, default: {} },

} as Record<string, any>;

export type SplitterFormComponentProps = ExtractPropTypes<typeof splitterFormComponentProps>;
