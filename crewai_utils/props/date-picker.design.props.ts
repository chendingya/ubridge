
import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { datePickerProps, DatePickerProps, DatePickerContainerProps, datePickerContainerProps } from '@farris/ui-vue/components/date-picker';
import { schemaResolver } from '../schema/schema-resolver';
import { schemaMapper } from '../schema/schema-mapper';
import datePickerSchema from '../schema/date-picker.schema.json';
import dateViewSchema from '../schema/date-view.schema.json';
import propertyConfig from '../property-config/date-view.property-config.json';

export const MAX_DATE = { year: 9999, month: 12, day: 31, hour: 23, minute: 59, second: 59 };
export const MIN_DATE = { year: 1900, month: 1, day: 1, hour: 0, minute: 0, second: 0 };

export const datePickerDesignProps = Object.assign({}, datePickerProps, {
    readonly: {}
});

export type DatePickerDesignProps = ExtractPropTypes<typeof datePickerDesignProps>;

export const datePickerPropsResolver = createPropsResolver<DatePickerProps>(datePickerProps, datePickerSchema, schemaMapper, schemaResolver);

export const dateViewPropsResolver = createPropsResolver<DatePickerContainerProps>(datePickerContainerProps, dateViewSchema, schemaMapper, schemaResolver, propertyConfig);
