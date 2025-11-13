import { ExtractPropTypes } from "vue";

export const boundEventSelectorProps = {
    getEventPath: { type: Function, default: null },
    notifyService: { type: Object }
} as Record<string, any>;

export type BoundEventSelectorProps = ExtractPropTypes<typeof boundEventSelectorProps>;
