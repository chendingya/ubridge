import { ExtractPropTypes, PropType } from "vue";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import schema from './schema/sort-editor.json';

export type BeforeOpenFunction = (...params: any) => Promise<{ fields: any, conditions: any }>;

export const sortConditionEditorProps = {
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
    enableExpress: {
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
    }
} as Record<string, any>;


export type SortConditionEditorProps = ExtractPropTypes<typeof sortConditionEditorProps>;

export const propsResolver = createPropsResolver<SortConditionEditorProps>(sortConditionEditorProps, schema);
