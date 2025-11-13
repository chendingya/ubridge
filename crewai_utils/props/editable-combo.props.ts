import { ExtractPropTypes } from 'vue';

export const editableComboProps = {

    /** 绑定值 */
    modelValue: { type: String, default: '' },

    /** 下拉选项的数据源 */
    options: { type: Array, default: [] },

    /** 下拉选项的ID字段 */
    idField: { type: String, default: 'id' },

    /** 下拉选项的值字段 */
    valueField: { type: String, default: 'id' },

    /** 下拉选项的名称字段 */
    textField: { type: String, default: 'name' },

    /** 下拉选项的标题字段 */
    titleField: { type: String, default: 'name' },

    /** 占位符 */
    placeholder: { type: String, default: '请选择' },

    /** 下拉图标 */
    dropDownIcon: { type: String, default: '<span class="f-icon f-icon-arrow-60-down"></span>' },

    /** 是否在选中下拉选项后自动应用选项的值到输入框 */
    autoApply: { type: Boolean, default: true },

    /** 是否在输入时自动根据当前值过滤选项 */
    filterOnType: { type: Boolean, default: true },
};

export type EditableComboProps = ExtractPropTypes<typeof editableComboProps>;
