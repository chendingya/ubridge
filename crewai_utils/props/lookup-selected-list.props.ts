import { ExtractPropTypes, PropType } from "vue";

export const lookupSelectedListProps = {
    idField: { type: String, default: 'id' },
    parentRef: {type: Object as PropType<HTMLElement>, default: null},
    popoverOffsetX: { type: Number, default: 0}
};
export type LookupSelectedListProps = ExtractPropTypes<typeof lookupSelectedListProps>;
