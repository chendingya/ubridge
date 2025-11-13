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

export const textAreaProps = {
    /** 是否撑开高度 */
    autoHeight: { type: Boolean, default: false },
    /** 自动聚焦 */
    autofocus: { type: Boolean, default: false },
    /** 自动完成 */
    autocomplete: { type: Boolean, default: false },
    /** when length equals 0 and allowUnlimtedWhenEmpty equals true, 
    character input is not limited */
    allowUnlimtedWhenEmpty: { type: Boolean, default: false },
    /** 禁用 */
    disabled: { type: Boolean, default: false },
    /** 启用清除按钮 */
    enableClear: { type: Boolean, default: false },
    /** 组件标识 */
    id: { type: String, default: '' },
    /** 最小字符长度 */
    minLength: { type: Number, default: 0 },
    /** 最大字符长度 */
    maxLength: { type: Number },
    /** 组件值 */
    modelValue: { type: String, default: '' },
    /** 背景文字 */
    placeholder: { type: String, default: '' },
    /** 只读 */
    readonly: { type: Boolean, default: false },
    /** 文本区域可见的行数 */
    rows: { type: Number },
    /** 是否可以拖拽调整大小  */
    resizable: { type: Boolean, default: false },
    /** 展示输入文本数量 */
    showCount: { type: Boolean, default: false },
    /** 展示边线 */
    showBorder: { Type: Boolean, default: true },
    /** 键盘按键索引 */
    tabIndex: { type: Number, default: -1 },
    /**
 * 作为内嵌编辑器被创建后默认获得焦点
 */
    focusOnCreated: { type: Boolean, default: false },
    /**
     * 作为内嵌编辑器被创建后默认选中文本
     */
    selectOnCreated: { type: Boolean, default: false },
    /**
     * modelValue 更新时机， 默认 blur； 可选值：blur | input
     * - blur: 离开焦点时更新
     * - change: 输入时更新
     */
    updateOn: { type: String, default: 'blur' },
    lineBreak: {type: Boolean, default: 'enter' }
} as Record<string, any>;

export type TextAreaProps = ExtractPropTypes<typeof textAreaProps>;
