import { ExtractPropTypes } from "vue";

export const interactionButtonProps = {
    sourceCommunication: { type: Object, default: {} },
} as Record<string, any>;

export type InteractionButtonProps = ExtractPropTypes<typeof interactionButtonProps>;
