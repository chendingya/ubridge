import { PropType } from "vue";
import { EntityVariableDataSource } from "./entity-model";

export const entityVariableProps = {
    dataSource: {
        type: Object as PropType<EntityVariableDataSource>,
        default: {}
    }
};
