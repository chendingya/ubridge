
import { ExtractPropTypes, PropType } from 'vue';
import { ImportData, InitialState } from '../types';

export const responseLayoutEditorSettingProps = {
    /** 接受传入的原始数据的defaultState */
    initialState: { type: Object as PropType<InitialState> },
    /** 页面高度 */
    height: { type: Number, default: 0 },
    /** 页面宽度 */
    width: { type: Number, default: 0},

    modelValue: { type: Object as PropType<ImportData[]> },
    /** 打开弹窗前进行校验 */
    beforeOpen: { type: Object as PropType<() => InitialState> }
} as Record<string, any>;

export type ResponseLayoutEditorSettingProps = ExtractPropTypes<typeof responseLayoutEditorSettingProps>;
