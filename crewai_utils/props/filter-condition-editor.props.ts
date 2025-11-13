import { ExtractPropTypes, PropType } from "vue";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import schema from './schema/filter-condition-editor.json';
import { ExpressionOptions } from "./composition/types";

export type BeforeOpenFunction = (...params: any) => Promise<{ fieldList: any, conditionList: any }>;

export const filterConditionEditorProps = {
    disabled: {
        type: Boolean,
        default: false
    },
    readonly: {
        type: Boolean,
        default: false
    },
    enableClear: {
        type: Boolean,
        default: true
    },
    displayText: {
        type: String,
        default: ''
    },
    enableExpression: {
        type: Boolean,
        default: false
    },
    modelValue: {
        type: String,
        default: ''
    },
    insertType: {
        type: String,
        default: 'below'  // 'above'|'below' 
    },
    fields: {
        type: Array<{ label: string, value: string }>,
        default: []
    },
    repositoryToken: {
        type: Object,
        default: null
    },
    editorParams: {
        type: Object,
        default: null
    },
    onSubmitModal: {
        type: Function,
        default: null
    },
    beforeOpen: {
        type: Function as PropType<BeforeOpenFunction>,
        default: null
    },
    editorType: {
        type: String,
        default: 'filter'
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
    },
    editable: {
        type: Boolean,
        default: true
    },
    enableTitle: {
        type: Boolean,
        default: true
    },
    disableConfirmWhenUnchanged: {
        type: Boolean,
        default: false
    }
} as Record<string, any>;

export type FilterConditionEditorProps = ExtractPropTypes<typeof filterConditionEditorProps>;

export const propsResolver = createPropsResolver<FilterConditionEditorProps>(filterConditionEditorProps, schema);
