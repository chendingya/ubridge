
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
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import listViewSchema from './schema/list-view.schema.json';
import propertyConfig from './property-config/list-view.property-config.json';
import { DataColumn, SelectionOptions } from '@farris/ui-vue/components/data-view';

export type MultiSelectMode = 'OnCheck' | 'OnClick' | 'OnCheckAndClick' | 'OnCheckClearByClick';

export type ListViewType = 'SingleView' | 'ContentView' | 'DraggableView' | 'CardView';

export type ListViewSize = 'small' | 'default' | 'large';

export type ListViewHeaderType = 'SearchBar' | 'FilterBar' | 'ContentHeader';

export const listViewProps = {
    /** 列集合 */
    columns: {
        type: Array<DataColumn>, default: [
            { field: 'name', title: '', dataType: 'string' }
        ]
    },
    customClass: { type: String, default: '' },
    data: { type: Array<any>, default: [] },
    draggable: { type: Boolean, default: false },
    multiSelect: { type: Boolean, default: false },
    multiSelectMode: { type: String as PropType<MultiSelectMode>, default: 'OnCheck' },
    idField: { type: String, default: 'id' },
    valueField: { type: String, default: 'id' },
    textField: { type: String, default: 'name' },
    titleField: { type: String, default: 'name' },
    view: { type: String as PropType<ListViewType>, default: 'ContentView' },
    size: { type: String as PropType<ListViewSize>, default: 'default' },
    placeholder: { type: String, default: '' },
    header: { type: String as PropType<ListViewHeaderType>, default: 'ContentHeader' },
    headerClass: { type: String, default: '' },
    /** 可能根据数据每各项的样式不同 */
    itemClass: {
        type: [String, Function] as PropType<string | ((item: any) => string)>, default: '', validator: (value: unknown): boolean => {
            return typeof value === 'string' || typeof value === 'function'
        }
    },
    itemContentClass: { type: String, default: '' },
    selectionValues: { type: Array<string>, default: [] },
    /** 分组配置 */
    group: { type: Object },
    /** 选择配置 */
    selection: {
        type: Object as PropType<SelectionOptions>, default: {
            enableSelectRow: true,
            multiSelect: false,
            multiSelectMode: 'DependOnCheck',
            showCheckbox: false,
            showSelectAll: false,
            showSelection: true
        }
    },
    keepOrder: { type: Boolean, default: false },
    disableField: { type: String, default: 'disabled' },
    // 搜索启用高亮
    enableHighlightSearch: { type: Boolean, default: true },
    /** 虚拟化渲染数据 */
    virtualized: { type: Boolean, default: true },
    /** 删除数据前的检查方法，返回值为true时可以删除当前数据 */
    checkBeforeRemoveItem: { type: Function, default: null }
} as Record<string, any>;

export type ListViewProps = ExtractPropTypes<typeof listViewProps>;
export const propsResolver = createPropsResolver<ListViewProps>(listViewProps, listViewSchema, schemaMapper, schemaResolver, propertyConfig);
