 
import { ExtractPropTypes, PropType } from "vue";
import { FilterItem } from '../../types';

export const filterItemConditionProps = {
    filterItem: { type: Object as PropType<FilterItem>, default: null },
    position: { type: Object as PropType<DOMRect>, default: null}
} as Record<string, any>;

export type FilterItemConditionProps = ExtractPropTypes<typeof filterItemConditionProps>;

