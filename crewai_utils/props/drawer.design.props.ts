import { ExtractPropTypes } from "vue";
import { drawerProps } from "../drawer.props";

export const drawerPropsDesignerProps = Object.assign({}, drawerProps, {
    componentId: { type: String, default: '' }
});
export type DrawerDesignerProps = ExtractPropTypes<typeof drawerPropsDesignerProps>;
