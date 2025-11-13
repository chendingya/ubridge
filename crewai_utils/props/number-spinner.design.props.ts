import { ExtractPropTypes } from 'vue';
import { createPropsResolver } from '@farris/ui-vue/components/dynamic-resolver';
import { numberSpinnerProps } from '@farris/ui-vue/components/number-spinner';
import { schemaMapper } from '../schema/schema-mapper';
import numberSpinnerSchema from '../schema/number-spinner.schema.json';
import { schemaResolver } from '../schema/schema-resolver';

export const numberSpinnerDesignProps = Object.assign({}, numberSpinnerProps, {
    readonly: {}
});

export type NumberSpinnerDesignProps = ExtractPropTypes<typeof numberSpinnerDesignProps>;

export const propsResolver = createPropsResolver<NumberSpinnerDesignProps>(numberSpinnerDesignProps, numberSpinnerSchema, schemaMapper, schemaResolver);