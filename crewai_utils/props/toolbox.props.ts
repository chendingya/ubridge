import { ExtractPropTypes } from 'vue';
import { ToolboxCategory } from './types';

export const toolboxProps = {
    id: { type: String, default: '' },
    dragula: { type: Object },
    toolboxItems: { type: Array<ToolboxCategory>, default: [] }
};

export type ToolboxPropsType = ExtractPropTypes<typeof toolboxProps>;
