import { ExtractPropTypes, PropType } from "vue";
import { FormGroupLabelType } from "../dynamic-form-group/dynamic-form-group.props";


export const dynamicFormLabelProps = {
    id: { type: String },
    required: { type: Boolean, default: false },
    text: { type: String, default: '' },
    title: { type: String },
    valid: { type: Boolean, default: true },
    inValidTip: { type: String, default: '' },
    /**
     * 实际支持 'visible'可见 | 'reserve-space' 占位不显示
     */
    showType: { type: String as PropType<FormGroupLabelType>, default: 'visible' },
};

export type DynamicFormLabelProps = ExtractPropTypes<typeof dynamicFormLabelProps>;
