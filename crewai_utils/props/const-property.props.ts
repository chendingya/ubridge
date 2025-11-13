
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
import { ConstEnumItem } from '../../composition/types';
export type ConstType = 'number' | 'enum';

export const constPropertyProps = {
    /** 静态值的类型 */
    constType: { type: String as PropType<ConstType>, default: '' },
    /** 静态值的枚举项（静态值类型为enum时使用） */
    constEnums: { type: Array<ConstEnumItem>, default: [] },
} as Record<string, any>;

export type ConstPropertyProps = ExtractPropTypes<typeof constPropertyProps>;

