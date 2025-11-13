import { ExtractPropTypes } from 'vue';

export const lookupFavoriteComponentProps = {
    multiSelect: { type: Boolean, default: false },
    idField: { type: String, default: 'id' },
    displayType: {type: String, default: 'list'},
    selectedIds: { type: Array, default: []},
    showSelections: {type: Boolean, default: false},
    treeToList: {type: Boolean, default: false},
    enableFavorite: {type: Boolean, default: true}
};
export type LookupFavoriteComponentProps = ExtractPropTypes<typeof lookupFavoriteComponentProps>;
