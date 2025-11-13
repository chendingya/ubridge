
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

import { SectionToolbarItemProps, sectionToolbarItemProps } from '@farris/ui-vue/components/section';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import sectionToolbarItemSchema from '../schema/section-toolbar-item.schema.json';
export const sectionToolbarItemResolver = createPropsResolver<SectionToolbarItemProps>(sectionToolbarItemProps, sectionToolbarItemSchema);
