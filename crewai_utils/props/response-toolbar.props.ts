import { ExtractPropTypes, PropType } from 'vue';
import { ResponseToolbarItem } from './types/response-toolbar-item';

export type ButtonAlignment = 'right' | 'left' | 'center';

export const responseToolbarProps = {
    id: { type: String, default: '' },
    /**  组件自定义样式 */
    customClass: { type: String, default: '' },

    alignment: { Type: String as PropType<ButtonAlignment>, default: 'right' },
    items: {
        Type: Array<ResponseToolbarItem>, default: []
    },
    /** 控制是否可见 */
    visible: { type: Boolean, default: true }
} as Record<string, any>;

export type ResponseToolbarProps = ExtractPropTypes<typeof responseToolbarProps>;
