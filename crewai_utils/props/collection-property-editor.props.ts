import { ExtractPropTypes } from "vue";
import { createPropsResolver } from '../../dynamic-resolver';
import schema from './schema/collection-property-editor.schema.json';
import { collectionPropertyContainerProps } from "./components/collection-property-container.props";

export const collectionPropertyEditorProps = {
    ...collectionPropertyContainerProps,
    modalTitle: {
        type: String,
        default: '编辑器'
    },
} as Record<string, any>;


export type CollectionPropertyEditorProps = ExtractPropTypes<typeof collectionPropertyEditorProps>;
export const propsResolver = createPropsResolver<CollectionPropertyEditorProps>(collectionPropertyEditorProps, schema);
