import { ExtractPropTypes, PropType } from "vue";


export const combineFormProps = {
    /** 通讯id */
    communication: { type: Object },
    /** 通讯来源 */
    sourceCommunication: { type: Object, default: {} },
    /** 当前事件编号 */
    event: { type: String, default: '' },

} as Record<string, any>;

export type CombineFormProps = ExtractPropTypes<typeof combineFormProps>;
