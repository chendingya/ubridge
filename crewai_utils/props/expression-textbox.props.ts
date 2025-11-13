import { ExtractPropTypes, PropType } from "vue";

import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';

import schema from './schema/expression-editor.schema.json';
import { DisabledFunction, ExpressionBeforeSubmitResult } from "./composition/types";

export const expressionTextboxProps = {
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
    modelValue: {
        type: String,
        default: ''
    },
    displayText: {
        type: String,
        default: ''
    },
    repositoryToken: {
        type: Object,
        default: null
    },
    editorParams: {},
    singleExpand: {
        type: Boolean,
        default: true
    },
    beforeOpen: {
        type: Function,
        default: () => { }
    },
    onSubmitModal: {
        type: Function,
        default: () => { }
    },
    entities: {
        type: Array,
        default: []
    },
    variables: {
        type: Array,
        default: []
    },
    disabledFunctions: {
        type: Object as PropType<DisabledFunction>,
        default: null
    },
    onExpressionChanged: {
        type: Function,
        default: () => { }
    },
    esprimaPath: {
        type: String,
        default: 'assets/esprima-config.json'
    },
    showMessage: {
        type: Boolean,
        default: false
    },
    showMessageType: {
        type: Boolean,
        default: false
    },
    dialogTitle: {
        type: String,
        default: '表达式编辑器'
    },
    dialogWidth: {
        type: Number,
        default: 975
    },
    dialogHeight: {
        type: Number,
        default: 600
    },
    validateMessage: {
        type: String,
        default: ''
    },
    beforeSubmit: {
        type: Function as PropType<() => Promise<ExpressionBeforeSubmitResult>>,
        default: null
    },
    showDataPanel: {
        type: Boolean,
        default: true
    }
} as Record<string, any>;


export type ExpressionTextboxProps = ExtractPropTypes<typeof expressionTextboxProps>;
export const propsResolver = createPropsResolver<ExpressionTextboxProps>(expressionTextboxProps, schema);
