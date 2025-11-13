import { ExtractPropTypes, PropType } from "vue";
import { UseFilterItems } from "../../composition/types";
import { FilterItem } from '../../types';

export const filterItemProps = {

    filterItem: { type: Object as PropType<FilterItem>, default: null },
    useFilterItemsComposition: {type: Object as PropType<UseFilterItems>, default: null},
    disabled: { type: Boolean, default: false }
} as Record<string, any>;

export type FilterItemProps = ExtractPropTypes<typeof filterItemProps>;

