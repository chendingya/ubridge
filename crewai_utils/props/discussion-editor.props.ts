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

export const discussionEditorProps = {
    cancelVisible: { Type: Boolean, default: true },
    personnelsPrimaryKey: { Type: String, default: 'id' },
    personnelsDisplayKey: { Type: String, default: 'name' },
    replyPersonnelsDisplayKey: { Type: String, default: 'userName' },
    editHeight: { Type: Number, default: 130 },
    type: { Type: String, default: 'user' },
    orgUrl: { Type: String, default: '' },
    personSearchUrl: { Type: String, default: '' },
    sectionData: { Type: Object, default: [] },
    replyUser: { Type: Object, default: { id: {} } },
    personnels: { Type: Object, default: [] },
    attachFiles: { Type: Object, default: [] },
};

export type DiscussionEditorProps = ExtractPropTypes<typeof discussionEditorProps>;
