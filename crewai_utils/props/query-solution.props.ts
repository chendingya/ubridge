
/**
 * Copyright (c) 2020 - present, Inspur Genersoft Co., Ltd.
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ExtractPropTypes } from 'vue';
import { QuerySolution } from './query-solution';
import { FieldConfig } from '@farris/ui-vue/components/condition';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import querySolutionSchema from './schema/query-solution.schema.json';
import { schemaResolver } from './schema/schema-resolver';
/**
 * 筛选方案列表，可能有系统默认方案、用户默认方案、其他方案。
 * 指定了方案默认值的覆盖范围
 * none：不覆盖任何方案
 * all: 所有方案都会覆盖
 * default:只有系统默认方案会被覆盖
 */
const SCOPE_OF_IMPACT = {
    NONE: 'none',
    ALL: 'all',
    DEFAULT: 'default'
};
type DefaultValues = {
    readonly: boolean,
    data: Array<{ key: string, value: any }>,
    scope: keyof typeof SCOPE_OF_IMPACT
}
export const querySolutionProps = {
    /**
     * 表单id
     */
    formId: { type: String, default: '' },
    fields: { type: Array<FieldConfig>, default: [] },
    presetFields: { type: Array<FieldConfig>, default: [] },
    solutions: { type: Array<QuerySolution>, default: [] },
    /**
     * 筛选方案的默认值
     */
    defaultValues: { type: Array<any>, default: { readonly: false, data: [], scope: SCOPE_OF_IMPACT.DEFAULT } },
    /**
     * 控间标签同行展示（标准模式下）true 同行展示 false 上下展示 auto 自动展示
     */
    isControlInline: {
        type: [Boolean, String], default: 'auto', validator: (value) => {
            return [true, false, 'auto'].includes(value);
        }
    },
    /**
     * 筛选按钮文案
     */
    filterText: { type: String, default: '筛选' },
    /**
     * 是否默认展开
     */
    expanded: { type: Boolean, default: true },
    /**
     * 是否开启高级模式下
     */
    openAdvancedMode: { type: Boolean, default: false },
    /**
     * 预设筛选方案名称
     */
    presetQuerySolutionName: { type: String, default: '默认筛选方案' },

    /**
     * 初始化时查询数据，比如有默认方案时要不要查询、
     */
    initQuery: { type: Boolean, default: false },
    /**
     * 值变化时查询数据
     */
    changeQuery: { type: Boolean, default: false },
    /**
     * 要设置方案默认值
     */
    willSetDefaultValues: { type: Boolean, default: false },
    /**
     * 条件项统一的样式
     */
    itemClass: { type: Boolean, default: 'col-12 col-md-6 col-xl-3 col-el-2' }
} as Record<string, any>;

export type QuerySolutionProps = ExtractPropTypes<typeof querySolutionProps>;

export const propsResolver = createPropsResolver<QuerySolutionProps>(querySolutionProps, querySolutionSchema, schemaMapper, schemaResolver);
