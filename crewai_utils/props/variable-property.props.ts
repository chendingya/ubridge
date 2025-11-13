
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
import { VariableItem } from '../../composition/types';

export const variablePropertyProps = {
    variables: { type: Array<VariableItem>, default: [] },

    controlName: { type: String, default: '' },

    /** 新增变量名称的前缀 */
    newVariablePrefix: { type: String, default: '' },
    /** 新增变量的类型 */
    newVariableType: { type: String, default: '' }

} as Record<string, any>;

export type VariablePropertyProps = ExtractPropTypes<typeof variablePropertyProps>;

