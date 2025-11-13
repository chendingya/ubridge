 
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
import comboTreeSchema from './schema/combo-tree.schema.json';
import { schemaResolver } from './schema/schema-resolver';

export interface ComboTreeHttpService {
    getData(params?: any): Promise<any[]>;
}

export interface Option {
    disabled?: boolean;
    [prop: string]: any;
}
/**
 * remote info
 */
export interface Remote {
    url: string;
    method?: 'GET' | 'POST' | 'PUT';
    headers?: any;
    body?: any;
}

/**
 * 数据展现方式
 */
export enum ViewType {
    Text = 'text',
    Tag = 'tag'
}
/**
 * 展示位置
 */
export const enum Placement {
    /**
     * 在控件的上方展示
     */
    top = 'top',
    /**
     * 在控件底部展示
     */
    bottom = 'bottom',
    /**
     * 根据控件的位置自动确认展示位置
     */
    auto = 'auto'
}

/**
 * 下拉列表属性
 */
export const comboTreeProps = {
    /**
     * 组件标识
     */
    id: { type: String },
    /**
     * 下拉数据源
     */
    data: { type: Array<Option>, default: [] },
    /**
     * 可选，展示文本
     * 默认为空字符串
     */
    displayText: { type: String, default: '' },
    /**
     * 可选，是否禁用
     * 默认为`false`
     */
    disabled: { type: Boolean, default: false },
    /**
     * 可选，下拉图标
     * 默认为'<span class="f-icon f-icon-arrow-60-down"></span>'
     */
    dropDownIcon: { type: String, default: '<span class="f-icon f-icon-arrow-60-down"></span>' },
    /**
     * 可选，是否可编辑
     * 默认`false`
     */
    editable: { type: Boolean, default: false },
    /**
     * 可选，是否启用清空
     * 默认启用
     */
    enableClear: { type: Boolean, default: true },
    /**
     * 可选，启用搜索
     * 默认为`false`
     */
    enableSearch: { type: Boolean, default: false },
    /**
     * 可选，鼠标悬停时是否显示控件值
     * 默认显示
     */
    enableTitle: {type: Boolean, default: true },

    fitEditor: { type: Boolean, default: false },
    /**
     * 可选，强制显示占位符
     * 默认`false`
     */
    forcePlaceholder: { type: Boolean, default: false },
    /**
     * 可选，清空值时隐藏面板
     * 默认`true`
     */
    hidePanelOnClear: { type: Boolean, default: true },
    /**
     * 可选，数据源id字段
     * 默认为`id`
     */
    idField: { type: String, default: 'id' },
    /**
     * 可选，字段映射
     */
    mapFields: { type: Object },
    /**
     * 可选，最大高度
     * 默认`350`
     */
    maxHeight: { type: Number, default: 350 },
    /**
     * 最大输入长度
     */
    maxLength: { type: Number },
    /**
     * 可选，是否支持多选
     * 默认`false`
     */
    multiSelect: {type: Boolean, default: false },
    /**
     * 绑定值
     */
    modelValue: {type: String, default: ''},
    /**
     * 占位符
     */
    placeholder: { type: String },
    /**
     * 可选，下拉面板展示位置
     * 默认为`auto`
     */
    placement: { type: String as PropType<Placement>, default: Placement.auto },
    /**
     * 可选，是否只读
     * 默认为`false`
     */
    readonly: { type: Boolean,default: false },

    /**
     * 可选，是否支持远端过滤
     * 默认`false`
     */
    remoteSearch: { type: Boolean, default: false },
    /**
     * 可选，分隔符
     * 默认`,`
     */
    separator: { type: String, default: ',' },
    /**
     * tabIndex
     */
    tabIndex: { type: Number, default: -1 },
    /**
     * 可选，数据源显示字段
     * 默认为`name`
     */
    textField: {type: String,  default: 'name' },
    /**
     * 可选，数据源的title
     * 默认为`name`
     */
    titleField: { type: String, default: 'name' },
    /**
     * 可选，数据源值字段
     * 默认为`id`
     */
    valueField: { type: String, default: 'id' },
    /**
     * 可选，下拉列表值展示方式
     * 支持text | tag，即文本或标签，默认为`ViewType.Text`，即文本方式`text`
     */
    viewType: { type: String as PropType<ViewType>, default: ViewType.Text },
    /**
     * 作为内嵌编辑器被创建后默认获得焦点
     */
    focusOnCreated: { type: Boolean, default: false },
    /**
     * 作为内嵌编辑器被创建后默认选中文本
     */
    selectOnCreated: { type: Boolean, default: false },
    /**
     * 树表展示格式化函数
     */
    formatter: { type: Function, default: null },
    /**
     * 显示文本格式化函数
    */
    displayFormatter: { type: Function, default: null },
    editorParams: { type: Object },
    repositoryToken: { type: Symbol, default: null },
    /** 自定义行状态 */
    customRowStatus: { type: Object, default: null },
    minPanelWidth: { type: Number, default: 160 },
    /** 查询字段集合 */
    searchFields: { type: Array, default: ['name'] }
} as Record<string, any>;

export type ComboTreeProps = ExtractPropTypes<typeof comboTreeProps>;

export const propsResolver = createPropsResolver<ComboTreeProps>(comboTreeProps, comboTreeSchema, schemaMapper, schemaResolver);
