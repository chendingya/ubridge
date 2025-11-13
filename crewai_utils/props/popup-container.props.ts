import { ExtractPropTypes, PropType } from "vue";
import { UseHttpComposition } from "../composition/use-http";
import { LoadTreeDataType, LookupDisplayType, LookupPagination } from "../composition/types";

export const lookupPopupContainerProps = {
    height: { type: Number, default: 500 },
    width: { type: Number, default: 500 },
    useHttpComposition: { type: Object as PropType<UseHttpComposition>, default: {} },
    selectionsManager: { type: Object, default: {} },
    showSelectedList: { type: Boolean, default: false },
    enableToSelect: { type: Boolean, default: true },
    uri: { type: String, default: '' },
    hidePopup: { type: Function, default: null },
    fitColumns: { type: Boolean, default: true },
    openType: { type: String, default: 'Popup' },
    pagination: {
        type: Object as PropType<LookupPagination>, default: {
            enable: false,
            showLimits: true,
            sizeLimits: [10, 20, 30, 50, 100],
            size: 20,
            index: 1,
            total: 0,
            mode: 'server',
            showGoto: false
        }
    },
    displayType: { type: String as PropType<LookupDisplayType>, default: LookupDisplayType.List },
    loadTreeDataType: { type: String as PropType<LoadTreeDataType>, default: LoadTreeDataType.all },
    /** 0: 不展开； -1: 全部展开；>0: 展开到指定级数 */
    expandLevel: { type: Number, default: 0 },
    enableCascade: { type: Boolean, default: false },
    showCascadeControl: { type: Boolean, default: false },
    cascadeItems: {
        type: Object, default: {
            both: true,
            up: true,
            down: true,
            disable: true
        }
    },
    cascadeStatus: { type: String, default: 'both' },
    enableSearchBar: { type: Boolean, default: true },
    searchAnyField: { type: Boolean, default: true },
    locales: { type: Object, default: {} }
};
export type LookupPopupContainerProps = ExtractPropTypes<typeof lookupPopupContainerProps>;
