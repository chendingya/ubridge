import { ExtractPropTypes, PropType } from 'vue';
import { EditorType, EditorConfig } from '../../types';
import { FormValidationInfo } from '../validation-message/validation-message.props';
/**
 * 显示且占位visible、占位不显示reserve-space、不占位不显示none
 */
export type FormGroupLabelType = 'visible' | 'reserve-space' | 'none';

export const dynamicFormGroupProps = {
    id: { type: String, default: '' },
    customClass: { type: String, default: '' },
    customStyle: { type: String, default: '' },
    /** 筛选组件配置器，具体配置项可查看各组件文档 */
    editor: { type: Object as PropType<EditorConfig>, default: {} },
    label: { type: String, default: '' },
    /** value is uncertain because type is uncertain, default value should not be set */ 
    modelValue: { type: [String, Boolean, Array, Number] },
    // readonly: { type: Boolean, default: false },
    visible: { type: Boolean, default: true },
    required: { type: Boolean, default: false },
    showLabel: { type: Boolean, default: true },
    /**
     * visible相当于showLabel为true,none相当于showLabel为false
     */
    showLabelType:{type:String as PropType<FormGroupLabelType>,default:'visible'},
    type: { type: String as PropType<EditorType>, default: 'input-group' },
    componentId: { type: String, default: '' },
    errors: { type: Object as PropType<FormValidationInfo>, default: null },
} as Record<string, any>;

export type DynamicFormGroupPropsType = ExtractPropTypes<typeof dynamicFormGroupProps>;

