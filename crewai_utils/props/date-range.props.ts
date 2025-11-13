import { ExtractPropTypes, PropType } from 'vue';
import { datePickerProps } from '../../..';
import { DatePickerLocale } from '../../composition/use-locales';

export const dateRangeProps = {
    ...datePickerProps,
    locales: { type: Object as PropType<DatePickerLocale>, default: {}},
} as Record<string, any>;

export type DateRangeProps = ExtractPropTypes<typeof dateRangeProps>;
