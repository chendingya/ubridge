import { ExtractPropTypes, PropType } from "vue";
import { ExpressionOptions } from "../composition/types";

export const conditionGridProps = {
    conditions: {
        type: Array,
        default: [],
    },
    fields: {
        type: Array<{ label: string, value: string }>,
        default: [],
    },
    activeIndex: {
        type: Number,
        default: -1,
    },
    formatter: {
        type: Function,
        default: (cell, data) => {
            return `${data.raw['name']} [${data.raw['path']}]`;
        }
    },
    enableExpression: {
        type: Boolean,
        default: false
    },
    expressionOptions: {
        type: Object as PropType<ExpressionOptions>,
        default: null
    },
    formContextData: {
        type: Object,
        default: {},
    },
    singleValue: {
        type: Boolean,
        default: true
    },
    idField: {
        type: String,
        default: 'id'
    },
    textField: {
        type: String,
        default: '' 
    },
    valueField: {
        type: String,
        default: ''
    }
};

export type ConditionGridProps = ExtractPropTypes<typeof conditionGridProps>;
