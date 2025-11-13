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

export type SwitchType = 'small' | 'medium' | 'large';

export const switchProps = {
    modelValue: { type:  [String, Number, Boolean], default: false },
    /** 禁用 */
    disabled: { type: Boolean, default: false },
    /**
     * 同disabled 
     */
    readonly: { type: Boolean, default: false },
    onBackground: { type: String },
    offBackground: { type: String },
    onColor: { type: String },
    offColor: { type: String },
    onLabel: { type: String },
    offLabel: { type: String },
    /** 尺寸大小 */
    size: { type: String as PropType<SwitchType>, default: 'medium' },
    /** 开关值变化事件 */
    onModelValueChanged: { type: Function, default: () => { } },
    focusOnCreated: { type: Boolean, default: false },
    trueValue: { type: [String, Number, Boolean], default: true },
    falseValue: { type: [String, Number, Boolean], default: false }
} as Record<string, any>;

export type SwitchProps = ExtractPropTypes<typeof switchProps>;