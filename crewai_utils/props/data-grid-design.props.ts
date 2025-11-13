import { ExtractPropTypes } from "vue";
import { dataGridProps } from "../data-grid.props";
import { excludeProperties } from '@farris/ui-vue/components/common';

export const dataGridDesignProps = excludeProperties(Object.assign({}, dataGridProps, {
    disabled: {},
    editable: {},
    componentId: { type: String, default: '' }
}), 'columnOption');

// 设计时表格不识别操作列属性
delete dataGridDesignProps.commandOption;

export type DataGridDesignProps = ExtractPropTypes<typeof dataGridDesignProps>;
