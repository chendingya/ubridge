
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
import { ExtractPropTypes, PropType, RenderFunction } from 'vue';
import { ToolbarPosition, ToolbarContentsConf } from '../composition/types';

export const tabPageProps = {
    tabWidth: { type: Number },
    id: { type: String, default: '' },
    customTitleClass: { type: String, default: '' },
    // 暂未被用到
    titleOverflow: { type: Boolean, default: false },
    title: { type: String, default: '' },
    // 暂未被用到
    selected: { type: Boolean, default: false },
    // 禁用
    disabled: { type: Boolean, default: false },
    removeable: { type: Boolean, default: false },
    // 是否可见
    show: { type: Boolean, default: true },
    // 工具栏
    toolbar: { type: Object as PropType<ToolbarContentsConf>, default: {} },
    // 工具栏位置
    toolbarPosition: { type: String as PropType<ToolbarPosition>, default: 'inHead' },
    // 工具栏是否可见
    toolbarVisible:{type: Boolean, default: true },
    /** 标题 */
    titleRenderFunction: { type: Function as PropType<RenderFunction> },
} as Record<string, any>;

export type TabPageProps = ExtractPropTypes<typeof tabPageProps>;
