# 代码编辑器 (code-editor)

## 属性说明
**id** (`string`)
- 必填
- 说明：The unique identifier for a Code Editor

**type** (`string`)
- 默认值：`code-editor`
- 必填
- 说明：The type string of Code Editor component

**language** (`string`)
- 默认值：`json`
- 无
- 说明：(Schema 中无描述)

**theme** (`string`)
- 默认值：`vs-dark`
- 无
- 说明：(Schema 中无描述)

**readonly** (`boolean`)
- 默认值：`false`
- 无
- 说明：(Schema 中无描述)

**monacoEditorOptions** (`object`)
- 默认值：`{}`
- 无
- 说明：(Schema 中无描述)

**configPath** (`string`)
- 默认值：`assets/monaco-editor.config.json`
- 无
- 说明：(Schema 中无描述)

**modalTitle** (`string`)
- 默认值：``
- 无
- 说明：(Schema 中无描述)

**onSubmitModal** (`function`)
- 默认值：`null`
- 无
- 说明：(Schema 中无描述)

## 技术规范
- Schema ID: https://farris-design.gitee.io/code-editor.schema.json
- 必填字段: ["id", "type"]
- 组件类型: object