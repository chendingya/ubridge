import { ExtractPropTypes } from "vue";

export const collectionPropertyContainerProps = {
    modelValue: {
        type: Array,
        default: []
    },
    idField: {
        type: String,
        default: 'id'
    },
    textField: {
        type: String,
        default: ''
    },
    defaultComponentSchema: {
        type: Object,
        default: {}
    },
    isToolbarHidden: {
        type: Boolean,
        default: false
    },
    useFormCommand: {
        type: Object,
        default: {}
    },
    useFormSchema: {
        type: Object,
        default: {}
    },
} as Record<string, any>;


export type CollectionPropertyContainerProps = ExtractPropTypes<typeof collectionPropertyContainerProps>;
