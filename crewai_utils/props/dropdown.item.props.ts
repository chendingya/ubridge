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

export const dropdownItemProps = {
    /** 下拉框标签 */
    label: { type: String, default: 'XM1' },

    /** 下拉框名称 */
    value: { type: String || Number, default: '项目一' },

    /** 是否禁用该下拉框属性 */
    disabled: { type: Boolean, default: false },

    active: { type: Boolean, default: false },

    divide: { type: Boolean, default: false },

    onSelect: { type: Function, default: () => { } }
};

export type DropdownItemProps = ExtractPropTypes<typeof dropdownItemProps>;
