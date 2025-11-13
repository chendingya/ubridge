 
import { ExtractPropTypes } from 'vue';

export const responseLayoutEditorProps = {
    /** 接受传入的原始数据的defaultState */
    initialState: { type: Object, default: {} },
} as Record<string, any>;

export type ResponseLayoutEditorProps = ExtractPropTypes<typeof responseLayoutEditorProps>;
