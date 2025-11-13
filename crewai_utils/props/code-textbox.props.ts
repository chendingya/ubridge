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
import codeEditorSchema from './schema/code-editor.schema.json';
import { schemaMapper } from './schema/schema-mapper';
import { schemaResolver } from './schema/schema-resolver';
import { codeEditorProps } from './code-editor.props';

export const codeTextboxProps = {
    ...codeEditorProps,

    /** 弹框标题 */
    modalTitle: { type: String, default: '' },

    /** 确定后回调 */
    onSubmitModal: { type: Function as PropType<(newValue: string) => void>, default: null },
};

export type CodeTextboxProps = ExtractPropTypes<typeof codeTextboxProps>;

export const propsResolver = createPropsResolver(codeTextboxProps, codeEditorSchema, schemaMapper, schemaResolver);
