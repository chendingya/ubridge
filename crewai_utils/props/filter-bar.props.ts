 
import { ExtractPropTypes, PropType } from "vue";
import { Condition, FieldConfig } from "./types";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import filterBarSchema from './schema/filter-bar.schema.json';

export type FilterMode = 'editable' | 'display-only';


export const filterBarProps = {
    /** 被绑定数据 */
    data: {
        type: Array<Condition>, default: []
    },
    /** 筛选分类 */
    fields: {type: Array<FieldConfig>, default: [] },
    /** 是否可选择 */
    mode: { type: String as PropType<FilterMode>, default: 'editable' },
    /** 是否可见 */
    visible: { type: Boolean, default: true },
    /** 是否禁用 */
    disable: { type: Boolean, default: false },
    /** 清空值文字 */
    resetText: { type: String, default: '清空' },
    /** 是否显示重置 */
    showReset: { type: Boolean, default: false },

} as Record<string, any>;

export type FilterBarProps = ExtractPropTypes<typeof filterBarProps>;

export const propsResolver = createPropsResolver<FilterBarProps>(filterBarProps, filterBarSchema, schemaMapper, schemaResolver);
