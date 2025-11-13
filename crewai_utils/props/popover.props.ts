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

export type PopoverPlacement = 'top' | 'bottom' | 'left' | 'right' | 'auto' | 'bottom-left' | 'top-left';

export const popoverProps = {
    id: { type: String },
    arrowOffsetX: { type: Number, default: 0 },
    class: { type: String, default: '' },
    customStyles: { type: Object as PropType<Record<string, any>>, default: null },
    /**
    * popover应用场景有提示、展示其他内容，可能在界面呈现上会有区别。
    * 如果做提示使用，需要特殊样式，通过此属性控制在没有自定义样式的情况下，指定特殊样式
    */
    isSimpleTips: { type: Boolean, default: false },
    fitContent: { type: Boolean, default: false },
    /**
     * 指定要弹出的内容插入到哪个元素
     */
    host: {
        type: Object as PropType<any>
    },
     /**
     * 未被使用
     */
    leftBoundary: {
        type: Object as PropType<any>
    },
    keepWidthWithReference: { type: Boolean, default: false },
    minWidth: { type: Number, default: -1 },
    /**
     * 未被使用
     */
    offsetX: { type: Object as PropType<any>, default: ref(0) },
    placement: { type: String as PropType<PopoverPlacement>, default: 'bottom' },
    reference: {
        type: Object as PropType<any>
    },
     /**
     * 未被使用
     */
    rightBoundary: {
        type: Object as PropType<any>
    },
    /**
     * popover应用场景有提示、展示其他内容。
     * 通常展示其他内容，不显示箭头。
     * 提示通常展示箭头。
     */
    showArrow: { type: Boolean, default: false},
    title: { type: String },
    visible: { type: Boolean, default: false },
    zIndex: { type: Number, default: -1 },
    /**
     * 根据空间大小重新调整，原下拉面板内容指定的高度
     */
    limitContentBySpace: { type: Boolean, default: false }
};

export type PopoverProps = ExtractPropTypes<typeof popoverProps>;
