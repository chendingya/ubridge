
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

type TextAlignType = 'left' | 'right' | 'center' | 'start' | 'end' | 'justify';
export const numberSpinnerProps = {
    /**
     * 组件标识
     */
    id: String,
    /**
     * 是否禁用
     */
    disabled: { type: Boolean, default: false },
    /**
     * 是否只读
     */
    readonly: { type: Boolean, default: false },
    /**
     * 是否可编辑
     */
    editable: { type: Boolean, default: true },
    /**
     * 格式化 formatter 和 parser 必须同时存在
     * formatter: (val: number) => string;
     * parser: (val: string | number) => number;
     */
    formatter: { type: Function },
    parser: { type: Function },
    /**
     * 空白提示文本
     */
    placeholder: { type: String, default: '请输入数字' },
    /**
     * up or down 步长
     */
    step: { type: Number, default: 1 },
    /**
     * 最大值
     */
    max: { type: [Number, String] },
    /**
     * 最小值
     */
    min: { type: [Number, String] },
    /**
     * 是否显示加减按钮
     */
    showButton: { type: Boolean, default: true },
    /**
     * 是否使用千分值
     */
    useThousands: { type: Boolean, default: true },
    /**
     * 文本方向
     */
    textAlign: { type: String as PropType<TextAlignType>, default: 'left' },
    /**
     * 自动补全小数---未实现
     */
    autoDecimal: { type: Boolean, default: true },
    /**
     * 允许为空
     */
    nullable: { type: Boolean, default: false },
    /**
     * 精度
     */
    precision: { type: Number, default: 0 },
    /**
     * 前缀
     */
    prefix: { type: String, default: '' },
    /**
     * 后缀
     */
    suffix: { type: String, default: '' },
    /**
     * 小数点符号
     */
    decimalSeparator: { type: String, default: '.' },
    /** 始终显示占位符文本 */
    forcePlaceholder: { Type: Boolean, default: false },
    /**
     * 千分位符号
     */
    groupSeparator: { type: String, default: ',' },
    /**
     * 使用千分位时，每组显示的字符数
     */
    groupSize: { type: Number, default: 3 },
    /**
     * 值
     */
    value: { type: [Number, String], default: '' },
    /**
     * 显示0值
     */
    showZero: { type: Boolean, default: true },
    /**
     * 组件值
     */
    modelValue: { type: [Number, String], default: '' },
    /**
     * 作为内嵌编辑器被创建后默认获得焦点
     */
    focusOnCreated: { type: Boolean, default: false },
    /**
     * 作为内嵌编辑器被创建后默认选中文本
     */
    selectOnCreated: { type: Boolean, default: false },
    /**
     * 是否启用快捷键
     */
    keyboard: { type: Boolean, default: true },
    /**
     * 是否启用大数
     */
    bigNumber: { type: Boolean, default: false },
    
    /** 更新方式 blur | change */
    updateOn: { type: String, default: 'change' },
} as Record<string, any>;

export type NumberSpinnerProps = ExtractPropTypes<typeof numberSpinnerProps>;
