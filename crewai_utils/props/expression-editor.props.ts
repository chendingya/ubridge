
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
import { ExtractPropTypes, PropType, ref } from 'vue';
import { DisabledFunction } from './composition/types';

export type ValidateMessageType = 'info' | 'warning' | 'error';

export const expressionEditorProps = {
    modelValue: {
        type: String,
        default: ''
    },
    singleExpand: {
        type: Boolean,
        default: true
    },
    entities: {
        type: Array,
        default: []
    },
    variables: {
        type: Array,
        default: []
    },
    disabledFunctions: {
        type: Object as PropType<DisabledFunction>,
        default: null
    },
    esprimaPath: {
        type: String,
        default: 'assets/esprima-config.json'
    },
    showMessage: {
        type: Boolean,
        default: false
    },
    validateMessage: {
        type: String,
        default: ''
    },
    messageType: {
        type: String as PropType<ValidateMessageType>,
        default: 'info'
    },
    showMessageType: {
        type: Boolean,
        default: false
    },
    showDataPanel: {
        type: Boolean,
        default: true
    }

} as Record<string, any>;


export type ExpressionEditorProps = ExtractPropTypes<typeof expressionEditorProps>;
