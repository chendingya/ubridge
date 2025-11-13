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
import { ExtractPropTypes, PropType } from 'vue';
import { TargetType, FetchNodeApi } from './composition/types';
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import menuLookupSchema from './schema/menu-lookup.schema.json';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';

export const menuLookupProps = {

    /** 选择的目标类型 */
    targetType: { type: String as PropType<TargetType>, default: 'menu' },

    /** 获取“菜单树”或“应用树”数据的接口地址 */
    fetchNodeApi: { type: [String, Function] as PropType<FetchNodeApi>, require: true },

    /** 组件值 */
    modelValue: { type: String, default: '' },
};

export type MenuLookupProps = ExtractPropTypes<typeof menuLookupProps>;

export const propsResolver = createPropsResolver(menuLookupProps, menuLookupSchema, schemaMapper, schemaResolver);
