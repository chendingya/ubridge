import { ComboListProps } from "@farris/ui-vue/components/combo-list";
import { ComboTreeProps } from "@farris/ui-vue/components/combo-tree";
import { EditorType as DynamicFormEditorType } from "@farris/ui-vue/components/dynamic-form";
import { InputGroupProps } from "@farris/ui-vue/components/input-group";
import { ExtractPropTypes, PropType, reactive, VNode } from "vue";

export interface EditorConfig {
    type?: DynamicFormEditorType | 'custom';
    componentProps?: Partial<ComboListProps | InputGroupProps | ComboTreeProps>;
    context?: any;
    /** 将事件参数的值转化为参数编辑器所需要的格式 */
    convertEventParamValue2EditorValue?: (eventParamValue: any) => any;
    /** 将参数编辑器的值转化为事件参数所需要的格式 */
    convertEditorValue2EventParamValue?: (editorValue: any) => any;

    checkAndProcessBeforeAssign?:(modelValue: string) => any;
    // 自定义模板
    render?: () => VNode | null;

}

export interface EditorControlSource {
    type?: string;
    context?: {
        schema?: {
            type?: string;
            value?: any;
        };
        columns?: {
            type?: string;
            value?: any;
        };
        data?: {
            type?: string;
            value?: any;
        };
    };
}

export interface EditorMap {
    [key: string]: EditorConfig;
}
export enum EditorType {
    Default = 'Default',
    Textbox = 'Textbox',
    Numberbox = 'Numberbox',
    Combolist = 'Combolist',
    Select = 'Select',
    Checkbox = 'Checkbox',
    Switch = 'Switch',
    Tags = 'Tags',
    SortEditor = 'SortEditor',
    FilterEditor = 'FilterEditor',
    DataEditor = 'DataEditor',
    MenuIdSelector = 'MenuIdSelector',
    AppIdSelector = 'AppIdSelector',
    ComboLookup = 'ComboLookup',
    ConfigurationParameterEditor = 'ConfigurationParameterEditor',
    FieldMappingEditor = 'FieldMappingEditor',
    Custom = 'Custom'
};

export const editorMap: EditorMap = reactive({});

interface ParameterEditor {
    type: string;
    // 外部组件自定义模板
    customRender?: () => VNode | null;
}

export const eventParameterProps = {
    /** 编辑器类型 */
    data: { type: Object as PropType<Array<any>>, default: [] },
    /** 复选框组件id  */
    id: { type: String, default: '' },
    /** 视图模型 id */
    editable: { type: Boolean, default: true },
    /** 参数编辑器类型 */
    editorType: { type: String, default: '' },
    /** 参数编辑器控件源 */
    editorControlSource: { type: Object as PropType<EditorControlSource>, default: {} },
    /** 组件标题 */
    label: { type: String, default: '' },
    defaultValue: { type: String, default: ''},
    /** 组件值 */
    modelValue: { type: [String, Boolean, Array, Number], default: '' },
    paramData: { type: Object as PropType<Array<any>>, default: [] },
    /** 是否展示标题 */
    showLabel: { type: Boolean, default: true },
    /** ID字段 */
    idField: { type: String, default: '' },
    /** 文本字段 */
    textField: { type: String, default: '' },
    /** 是否只读 */
    readonly: { type: Boolean, default: false },
    /** 是否必填 */
    disabled: { type: Boolean, default: false },
    /** 通用参数编辑器字段数据 */
    fieldData: { type: Array, default: [] },
    /** 通用参数编辑器变量数据 */
    varData: { type: Array, default: [] },
    /** 通用参数编辑器表单数据 */
    formData: { type: Array, default: [] },
    /** 当前视图模型所绑定的实体节点的字段列表 */
    activeViewModelFieldData: { type: Array, default: [] },
    /** 是否在“参数编辑器”弹框中显示“表单组件”树 */
    showOutline: { type: Boolean, default: true },
    editor: { type: Object as PropType<ParameterEditor>, default: {type: 'Default'}}
} as Record<string, any>;

export type EventParameterProps = ExtractPropTypes<typeof eventParameterProps>;
