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
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";
import JsonEditorSchema from './schema/json-editor.schema.json';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import { ParameterDescriptor, FormContextData } from './composition/types';

export type BeforeOpenFunction = (...params: any) => (Promise<{ formContextData?: any; parameterDescriptors?: ParameterDescriptor[]; }> | void);

export const jsonEditorProps = {

    /** 组件值 */
    modelValue: { type: String, default: '' },

    /** 待配置参数的描述信息 */
    parameterDescriptors: { type: Array as PropType<ParameterDescriptor[]>, default: [] },

    /** 表单上下文数据，用于传递给通用参数编辑器组件 */
    formContextData: { type: Object as PropType<FormContextData>, default: {} },

    /** 打开编辑框前回调 */
    beforeOpen: { type: Function as PropType<BeforeOpenFunction>, default: null },

    dialogTitle: { type: String, default: 'JSON编辑器' },

    keyColumnTitle: { type: String, default: '键' },

    valueColumnTitle: { type: String, default: '值' },

    operationColumnTitle: { type: String, default: '操作' },

    keyColumnPlaceholder: { type: String, default: '' },

    valueColumnPlaceholder: { type: String, default: '' },

    addButtonText: { type: String, default: '添加' },
};

export type JsonEditorProps = ExtractPropTypes<typeof jsonEditorProps>;

export const propsResolver = createPropsResolver(jsonEditorProps, JsonEditorSchema, schemaMapper, schemaResolver);
