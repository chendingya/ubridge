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

import { FieldConfig } from '../../../../condition/src/types';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import filterBarConfigSchema from './schema/filter-bar-config.schema.json';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';


export type Source = 'query-solution' | 'filter-bar'
export const filterBarConfigProps = {
    fieldsConfig: { type: Array<FieldConfig>, default: [] },
    modelValue: { type: Array<FieldConfig>, default: [] },
    source: { type: String as PropType<Source>, default: 'filter-bar' },
    onFieldsChanged: { type: Function, default: null},
    formSchemaUtils: { type: Object, default:  {}},
    metadataService: { type: Object, default:  {} },
    designViewModelUtils: { type: Object, default:  {} },
    eventsEditorUtils: { type: Object, default:  {} },
    viewModelId: { type: String, default: '' },

} as Record<string, any>;

export type FilterBarConfigProps = ExtractPropTypes<typeof filterBarConfigProps>;

export const configPropsResolver = createPropsResolver<FilterBarConfigProps>(filterBarConfigProps, filterBarConfigSchema, schemaMapper, schemaResolver);
