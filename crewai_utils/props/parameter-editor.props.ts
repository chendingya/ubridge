import { ExtractPropTypes, PropType } from "vue";
import { CommandItem } from "../../types";

export const parameterEditorProps = {
    command: { type: Object as PropType<CommandItem>, default: {} },
    showParameter: { type: Boolean, default: false },
    controller: { type: Object, default: {} }
} as Record<string, any>;

export type ParameterEditorProps = ExtractPropTypes<typeof parameterEditorProps>;
