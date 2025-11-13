import { ExtractPropTypes, PropType } from "vue";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";

// import lookupDefaultConfig from './property-config/lookup.property-config.json';
import { schemaMapper } from './schema/schema-mapper';
import lookupSchema from './schema/lookup.schema.json';
import { schemaResolver } from './schema/schema-resolver';
import { BeforeOpenDialogFunction, BeforeSubmitFunction, CallBackFunction, LoadTreeDataType,
    LookupDisplayType, LookupIdValueType, LookupPagination,
    NavigationOptions, SearchField, TextChangedType, 
    BeforeLoadData,
    CascadeOptions,
    LookupDialogOptions,
    DEFAULT_PAGINATION_OPTIONS} from "./composition/types";
import { createLookupCallbackResolver } from "./schema/callback-resolvers";

export const lookupProps = {
    id: {type: String, require: true},
    uri: { type: String, default: '' },
    readonly: {type: Boolean,default: false},
    disabled: {type: Boolean,default: false},
    editable: {type: Boolean,default: false},
    enableFavorite: {type: Boolean, default: false},
    mappingFields: { type: Object, default: null },
    fitColumns: { type: Boolean, default: true },
    columns: { type: Array, default: [] },
    idField: { type: String, default: 'id' },
    textField: {type: String, defalut: 'name'},
    data: { type: Array, default: [] },
    displayType: { type: String as PropType<LookupDisplayType>, default: LookupDisplayType.List },
    dialog: {
        type: Object as PropType<LookupDialogOptions>,
        default: {
            title: ''
        }
    },
    multiSelect: {type: Boolean, default: false},
    showSelections: {type: Boolean, default: true},
    separator: {type: String, default: ','},
    pagination: {type: Object as PropType<LookupPagination>, default: DEFAULT_PAGINATION_OPTIONS},
    enableClear: {type: Boolean, default: true},
    inputType: {type: String, default: 'text'},
    idValue: {type: String as PropType<LookupIdValueType>, default: ''},
    dictPicking: {type: Function as PropType<BeforeOpenDialogFunction>, default: null},
    dictPicked: {type: Function as PropType<CallBackFunction>, default: null},
    beforeSelectData: {type: Function as PropType<BeforeSubmitFunction>, default: null},
    beforeLoadData: {type: Function as PropType<BeforeLoadData>, default: null},
    enableSearchBar: { type: Boolean, default: true },
    searchFields: { type: Array as PropType<SearchField[]>, default: [] },
    searchAnyField: { type: Boolean, default: true },
    navigation: { type: Object as PropType<NavigationOptions>, default: null},
    textChangeType: { type: String as PropType<TextChangedType>, default: 'any' },
    showNavigation: { type: Boolean, default: true },
    showIncludeChildNodes: { type: Boolean, default: true },
    includeChildNodesValue: { type: Boolean, default: true },
    enableMultiFieldSearch: { type: Boolean, default: false },
    treeToList: { type: Boolean, default: false },
    navTreeToList: { type: Boolean, default: false },
    loadTreeDataType:{ type: String as PropType<LoadTreeDataType>, default: LoadTreeDataType.default },
    enableToSelect: { type: Boolean, default: true },
    customData: { type: Object, default: null },
    modelValue: { type: String, default: '' },
    enableUserData: { type: Boolean, default: false },
    userDataKey: {type: String, default: ''},
    onReady: { type: Function, default: null },
    context: { type: Object, default: {} },
    placeholder: { type: String, default: '' },
    loader: { type: Function, default: null },
    allowFreeInput: { type: Boolean, default: false },
    onlySelectLeaf: { type: Boolean, default: false },
    enableFullTree: { type: Boolean, default: true },
    enableCascade: { type: Boolean, default: false },
    showCascadeControl: { type: Boolean, default: true },
    cascadeItems: { type: Object, default:  {
        both: true,
        up: true,
        down: true,
        disable: true
    } },
    cascadeValue: { type: String, default: 'both' },
    /** 0: 不展开； -1: 全部展开；>0: 展开到指定级数 */
    expandLevel: { type: Number, default: 0 },
    openType: { type: String as PropType<'Modal' | 'Popup'>, default: 'Modal' }, 
    enableTitle: { type: Boolean, default: false }
} as Record<string, any>;

export type LookupProps = ExtractPropTypes<typeof lookupProps>;

export const propsResolver = createPropsResolver<LookupProps>(lookupProps, lookupSchema,schemaMapper, schemaResolver);

export const callbackResolver = createLookupCallbackResolver();
