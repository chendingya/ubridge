 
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

export const drawerProps = {
    /** 背景色 */
    backgroundColor: { type: String, default: '#fff' },
    /**
     * 关闭对话框前事件， 是个函数，返回true或者false
     */
    beforeClose: { type: Function, default: () => { return true; } },
    /**
     * 自定义抽屉样式
     */
    class: { type: String, default: ''},
    /**
     * 自定义抽屉蒙层样式
     */
    modalClass: { type: String, default: ''},
    /** 高度 */
    height: { type: String as PropType<number | string>, default: 300 },
    /** 打开关闭抽屉 */
    modelValue: { type: Boolean, default: false },
    /** 从哪个位置呼出 */
    position: { type: String as PropType<'left' | 'right' | 'top' | 'bottom'>, default: 'right' },
    /** 抽屉插入位置 */
    appendTo: { type: String, default: 'body' },
    /** 是否展示打开抽屉入口 */
    showEntry: { type: Boolean, default: false },
    /** 是否展示关闭按钮 */
    showClose: { type: Boolean, default: true },
    /** 是否展示遮罩层 */
    // mask: { type: Boolean, default: true },
    /** 点击遮罩是否关闭抽屉 */
    allowClickMaskToClose: { type: Boolean, default: true },
    /** 标题 */
    title: { type: String, default: '' },
    /** 宽度 */
    width: { type: String as PropType<number | string>, default: 300 },
    /**
     * 渲染的DOM容器
     */
    host: { type: Object as PropType<string | HTMLElement>, default: 'body' }
} as Record<string, any>;

export type DrawerProps = ExtractPropTypes<typeof drawerProps>;
