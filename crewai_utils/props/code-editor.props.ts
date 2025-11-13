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

export const codeEditorProps = {

    /** 绑定值 */
    modelValue: { type: String, default: '' },

    /** 语言 */
    language: { type: String, default: 'json' },

    /** 主题 */
    theme: { type: String, default: 'vs-dark' },

    /** 是否只读 */
    readonly: { type: Boolean, default: false },

    /** 额外的 monaco-editor 配置 */
    monacoEditorOptions: { type: Object, default: {} },

    /** 配置文件路径，配置文件用于配置 monaco 资源文件的位置 */
    configPath: { type: String, default: 'assets/monaco-editor.config.json' },
};

export type CodeEditorProps = ExtractPropTypes<typeof codeEditorProps>;
