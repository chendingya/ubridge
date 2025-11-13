import { PropType } from "vue";
import { DisabledFunction } from "../../composition/types";


export const commonFunctionsProps = {
    functionItems: {
        type: Array,
        default: []
    },
    singleExpand: {
        type: Boolean,
        default: true
    }
};
