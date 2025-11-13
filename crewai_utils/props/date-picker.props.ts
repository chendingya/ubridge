 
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
import { DateObject, FirstDayOfTheWeek, Period, SelectMode } from './types/common';
import { defaultNameOfMonths } from './types/month';

export const MAX_DATE = { year: 9999, month: 12, day: 31, hour: 23, minute: 59, second: 59 };
export const MIN_DATE = { year: 1900, month: 1, day: 1, hour: 0, minute: 0, second: 0 };

export const datePickerProps = {
    id: { type: String, default: '' },
    /** 允许编辑 */
    editable: { type: Boolean, default: false },
    /** 禁用 */
    disabled: { type: Boolean, default: false },
    /** 同disabled */
    readonly: { type: Boolean, default: false },
    /** 禁用日期 */
    disableDates: { Type: Array<DateObject>, default: [] },
    /** 禁用范围 */
    disablePeriod: { Type: Array<Period>, default: [] },
    /** 自...禁用 */
    disableSince: { Type: Object, default: { year: 0, month: 0, day: 0 } },
    /** 禁用特定日 */
    disableWeekdays: { Type: Array<string>, default: [] },
    /** 禁用周末 */
    disableWeekends: { Type: Boolean, default: false },
    /** 禁用至该范围 */
    disableUntil: { Type: Object, default: { year: 0, month: 0, day: 0 } },
    /** 高亮日期 */
    highlightDates: { Type: Array<DateObject>, default: [] },
    /** 是否高亮周六 */
    highlightSaturday: { Type: Boolean, default: false },
    /** 是否高亮周日 */
    highlightSunday: { Type: Boolean, default: false },
    /** 最晚年限 */
    maxDate: { Type: String, default: '9999-12-31 23:59:59' },
    /** 最早年限 */
    minDate: { Type:  String, default: '1900-01-01 00:00:00' },
    /** 组件值 */
    modelValue: { type: String, default: '' },
    /** 每月缩写 */
    nameOfMonths: { Type: Object, default: defaultNameOfMonths },
    /** 定界符 */
    // periodDelimiter: { Type: String, default: '' },
    /** 显示方式 */
    selectMode: { Type: String as PropType<SelectMode>, default: 'day' },
    /** 存储格式 */
    valueFormat: { Type: String, default: 'yyyy-MM-dd' },
    /** 显示格式 */
    displayFormat: { Type: String, default: 'yyyy-MM-dd' },
    /** 是否允许日期范围 */
    enablePeriod: { type: Boolean, default: false },
    /**
     * 作为内嵌编辑器被创建后默认获得焦点
     */
    focusOnCreated: { type: Boolean, default: false },
    /**
     * 背景文字
     */
    placeholder: { type: String, default: '请选择日期' },
    /** 区间——开始提示文字 */
    beginPlaceholder:{ type: String, default: '请选择开始日期' },
    /** 区间——结束提示文字 */
    endPlaceholder:{ type: String, default: '请选择结束日期' },
    /** 区间——开始值 */
    beginValue:{type: String, default: ''},
    /** 区间——结束值 */
    endValue:{type: String, default: ''},
    /**
     * 作为内嵌编辑器被创建后默认选中文本
     */
    selectOnCreated: { type: Boolean, default: false },
    /**
     * 是否展示时分秒
     */
    showTime: { type: Boolean, default: false },
    showWeekNumber: {type: Boolean, default: false},
    weekTitle: { type: String, default: '周' },
    /** 显示中间图标 */
    showMiddleIcon: { type: Boolean, default: true },
    /** 启用删除 */
    enableClear: { type: Boolean, default: true },
    firstDayOfTheWeek:{ type: String as PropType<FirstDayOfTheWeek>, default: FirstDayOfTheWeek.Sunday },
    /** 启用快捷选择列表 */
    enableQuickSelect: { type: Boolean, default: false }
} as Record<string, any>;

export type DatePickerProps = ExtractPropTypes<typeof datePickerProps>;
