import { ExtractPropTypes } from 'vue';

export const responseFormProps = {
    customClass: { type: String, default: '' },
    customStyle: { type: String, defaut: '' },
    /** 控制是否可见 */
    visible: { type: Boolean, default: true },
    /** 内部控件布局是否响应国际化 */
    adaptForLanguage:{ type: Boolean, default: true }
} as Record<string, any>;

export type ResponseFormPropsType = ExtractPropTypes<typeof responseFormProps>;