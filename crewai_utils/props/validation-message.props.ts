import { PropType } from "vue";

export type FormValidationInfo ={
    [validateType: string]: {
        name: string;
    }
}

export const validationMessageProps = {
    /**
     * 显示的错误信息
     */
    errors: {
        type: Object as PropType<FormValidationInfo>,
        default: null
    }
};

