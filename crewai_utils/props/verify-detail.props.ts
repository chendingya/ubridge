import { ExtractPropTypes, PropType } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import verifyDetailSchema from './schema/verify-detail.schema.json';
import propertyConfig from './property-config/verify-detail.property-config.json';
import { ValidatorListItem, VerifyTypeItem } from './composition/type';

export const verifyDetailProps = {

    /** 表单验证默认显示的分组信息 */
    showType: { type: String, default: '' },

    /** 是否默认显示验证信息列表 */
    showList: { type: Boolean, default: false },

    /** 表单验证列表 */
    verifyList: { type: Array<ValidatorListItem>, default: [] },

    verifyType: { type: Array<VerifyTypeItem>, default: [] },

    /** 自定义样式 */
    customClass: { type: String, default: '' },

    /** 验证信息列表的最大高度 */
    maxHeight: { type: Number, default: 200 },

    /** 验证信息条目点击事件回调 */
    onValidatorClick: { type: Function as PropType<(item: ValidatorListItem) => void> },
};

export type VerifyDetailProps = ExtractPropTypes<typeof verifyDetailProps>;

export const propsResolver = createPropsResolver<typeof verifyDetailProps>(verifyDetailProps, verifyDetailSchema, schemaMapper, schemaResolver, propertyConfig);
