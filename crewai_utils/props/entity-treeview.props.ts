import { ExtractPropTypes } from "vue";

export const entityTreeviewProps = {

    data: { type: Array<any>, default: [] },


    idField: { type: String, default: 'id' },

    textField: { type: String, default: 'name' },

    formatter: { type: Function },
    
    customRowStatus: { type: Object, default: null }
};
export type EntityTreeviewProps = ExtractPropTypes<typeof entityTreeviewProps>;
