import { ExtractPropTypes, PropType } from "vue";
import { Command, InteractionItem } from "../../types";

export const interactionItemProps = {
    collapsed: { type: Boolean, default: true },
    displayOrder: { type: Number, default: -1 },
    interaction: { type: Object as PropType<InteractionItem>, default: {} },
    controllers: { type: Array<Command>, default: [] },
    sourceCommunication: { type: Object, default: {} },
    viewSourceHandle: {type: Function as PropType<() => void>, default: () => { }},
    /** 接收是否显示「可选择方法」功能 */
    haveBoundCommand: { Type: Boolean, default: false }
} as Record<string, any>;

export type InteractionItemProps = ExtractPropTypes<typeof interactionItemProps>;
