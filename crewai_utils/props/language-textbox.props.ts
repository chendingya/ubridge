import { ExtractPropTypes, PropType } from "vue";
import { LanguageData, LanguageItem, LanguageTextMaxLength } from "./types";
import { createPropsResolver } from "@farris/ui-vue/components/dynamic-resolver";

import { schemaMapper } from './schema/schema-mapper';
import languageTextboxSchema from './schema/language-textbox.schema.json';
import { schemaResolver } from './schema/schema-resolver';

export const languageTextBoxProps = {
    id: { type: String, required: true },
    languages: { type: Array as PropType<LanguageItem[]>, default: [] },
    disabled: { type: Boolean, default: false },
    editable: { type: Boolean, default: false },
    readonly: { type: Boolean, default: false },
    placeholder: { type: String, default: '' },
    maxWords: { type: Object as PropType<LanguageTextMaxLength>, default: null },
    modelValue: { type: Object as PropType<LanguageData>, default: null },
    dropDownIcon: { type: String, default: '<span class="f-icon f-icon-yxs_earth"></span>' },
    tabIndex: { type: Number, default: -1 },
    enableTitle: {type: Boolean, default: true },
    maxLength: { type: Number, default: null }
};

export type LanguageTextBoxProps = ExtractPropTypes<typeof languageTextBoxProps>;

export const propsResolver = createPropsResolver(languageTextBoxProps, languageTextboxSchema, schemaMapper, schemaResolver);
