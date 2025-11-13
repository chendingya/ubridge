import { ExtractPropTypes } from 'vue';

export const designerCanvasProps = {
    /**
     * 组件值
     */
    modelValue: { type: Object, default: {} },
    componentId: { type: String, default: '' },
    components:{ type: Array },
    canvasMode:{ type: String, default: 'PC' },

} as Record<string, any>;

export type DesignerCanvasPropsType = ExtractPropTypes<typeof designerCanvasProps>;
