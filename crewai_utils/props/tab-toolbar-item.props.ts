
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
// 暂未使用
import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from '../schema/schema-mapper';
import { tabToolbarItemSchemaResolver } from '../schema/schema-resolver';
import tabToolbarItemSchema from '../schema/tab-toolbar-item.schema.json';

export const tabToolbarItemProps = {
    id: { type: String, default: '' },
    items: { type: Object, default: {} },
    class: { type: String, default: '' },
    text: { type: String, default: '' },
    disabled: {type: Boolean, default: false},
    icon: { type: String, default: '' },
    componentId: { type: String, default: '' },
    // 是否展开子级
    expanded: { type: Boolean, default: false },
    alignment: { Type: String, default: 'right' },
    split: { type: Boolean, default: false },
     // 是否下拉
     isDP: { type: Boolean, default: false },
     // 是否下拉项
     isDPItem: { type: Boolean, default: false }
} as Record<string, any>;

export type TabToolbarItemProps = ExtractPropTypes<typeof tabToolbarItemProps>;
export const tabToolbarItemResolver = createPropsResolver<TabToolbarItemProps>(tabToolbarItemProps, tabToolbarItemSchema, schemaMapper, tabToolbarItemSchemaResolver);
