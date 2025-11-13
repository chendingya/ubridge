import { ExtractPropTypes, PropType } from 'vue';
import { UseTreeGridCoordinator, TargetType } from '../composition/types';

export const modalContainerProps = {
    targetType: { type: String as PropType<TargetType>, default: 'menu' },
    useTreeGridCoordinatorComposition: { type: Object as PropType<UseTreeGridCoordinator>, default: {} },
};

export type ModalContainerProps = ExtractPropTypes<typeof modalContainerProps>;
