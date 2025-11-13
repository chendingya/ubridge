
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
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import propertyEditorSchema from './schema/property-editor.schema.json';
import propertyConfig from './property-config/property-editor.property-config.json';
import { constPropertyProps } from './components/const/const-property.props';
import { variablePropertyProps } from './components/variable/variable-property.props';
import { stateMachinePropertyProps } from './components/state-machine/state-machine-property.props';
import { customPropertyProps } from './components/custom/custom-property.props';
import { expressionPropertyProps } from './components/expression/expression-property.props';

export type PropertyType = 'Const' | 'Variable' | 'Custom' | 'StateMachine' | 'Expression';

export const propertyEditorProps = {
    ...constPropertyProps,
    ...variablePropertyProps,
    ...customPropertyProps,
    ...stateMachinePropertyProps,
    ...expressionPropertyProps,
    id: { Type: String, default: '' },
    
    modelValue: { type: [Number, String, Boolean, Object] },
    /** 属性类型列表 */
    propertyTypes: { type: Array<PropertyType>, default: [] },

    
} as Record<string, any>;

export type PropertyEditorProps = ExtractPropTypes<typeof propertyEditorProps>;
export const propsResolver = createPropsResolver<PropertyEditorProps>(propertyEditorProps, propertyEditorSchema, schemaMapper, schemaResolver, propertyConfig);
