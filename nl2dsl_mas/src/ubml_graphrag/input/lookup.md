# 查找组件 (lookup)

## 属性说明

**id** (`string`)
- 默认值：无
- 说明：The unique identifier for a combo list

**type** (`string`)
- 默认值：`lookup`
- 说明：The type string of number combo list component

**appearance** (`object`)
- 默认值：`{}`
- 说明：用于设置组件的自定义样式类名和行内样式。
- 子属性：
  - **class** (`string`)
  - **style** (`string`)

**binding** (`object`)
- 默认值：`{}`
- 说明：预留的数据绑定配置对象，用于关联外部数据模型或状态管理。

**editable** (`boolean`)
- 默认值：`false`
- 说明：是否允许在弹窗中编辑选中项，默认不允许。

**enableLinkLabel** (`boolean`)
- 默认值：`false`
- 说明：是否启用链接样式的标签（如“帮助”），点击可打开选择窗口。

**label** (`string`)
- 默认值：`帮助`
- 说明：触发选择窗口的按钮或链接文本，默认为“帮助”。

**lableWidth** (`number`)
- 默认值：无
- 说明：标签区域的宽度（单位：像素或 CSS 值），用于布局控制。

**placeholder** (`string`)
- 默认值：`请选择`
- 说明：输入框无值时的占位提示文字，默认为“请选择”。

**readonly** (`boolean`)
- 默认值：`false`
- 说明：是否只读，禁止用户交互修改当前值。

**required** (`boolean`)
- 默认值：`false`
- 说明：是否为必填项，影响表单验证逻辑。

**tabindex** (`number`)
- 默认值：`-1`
- 说明：组件在页面 Tab 键导航中的顺序索引，默认 -1 表示不参与 Tab 导航。

**textAlign** (`string`)
- 默认值：`left`
- 说明：文本内容对齐方式，支持左对齐、居中、右对齐，默认左对齐。
- 可选值：`left` | `middle` | `right`

**visible** (`boolean`)
- 默认值：`true`
- 说明：组件是否可见，默认为 true。

**textField** (`string`)
- 默认值：`""`
- 说明：帮助显示文本字段

**mappingFields** (`object`)
- 默认值：`{}`
- 说明：帮助字段映射

**uri** (`string`)
- 默认值：`""`
- 说明：远程数据源接口地址，用于异步加载选项数据。

**dataSource** (`object`)
- 默认值：`null`
- 说明：本地或远程返回的数据源对象，结构需符合组件要求。

**displayType** (`string`)
- 默认值：`list`
- 说明：数据显示模式，支持普通列表、树表、双列表、左树右列表等。

**onUpdate:dataMapping** (`object`)
- 默认值：`null`
- 说明：数据映射更新时触发的回调配置。

**onClear** (`object`)
- 默认值：`null`
- 说明：用户点击清除按钮后触发的回调配置。

**context** (`object`)
- 默认值：`null`
- 说明：上下文数据对象，用于传递额外参数至数据加载或事件处理函数。

**enableToSelect** (`boolean`)
- 默认值：`true`
- 说明：是否允许选择数据项，默认允许。

**idValue** (`string`)
- 默认值：`""`
- 说明：当前选中项的标识值（ID），支持受控模式传入。

**multiSelect** (`boolean`)
- 默认值：`false`
- 说明：是否允许多选，默认单选。

**separator** (`string`)
- 默认值：`,`
- 说明：多选模式下多个值之间的分隔符，默认为英文逗号。

**fitColumns** (`boolean`)
- 默认值：`true`
- 说明：是否自动调整列宽以适应容器，默认开启。

**enableFavorite** (`boolean`)
- 默认值：`false`
- 说明：是否启用收藏夹功能，允许用户保存常用选项。

**enableUserData** (`boolean`)
- 默认值：`false`
- 说明：是否启用用户自定义数据存储功能。

**showSelections** (`boolean`)
- 默认值：`true`
- 说明：是否在界面中显示已选中项的列表预览。

**treeToList** (`boolean`)
- 默认值：`false`
- 说明：树形结构数据是否扁平化为列表展示。

**navTreeToList** (`boolean`)
- 默认值：`false`
- 说明：导航树结构是否转换为列表模式展示。

**showNavigation** (`boolean`)
- 默认值：`true`
- 说明：是否显示左侧导航区域（适用于 NAVLIST / NAVTREELIST 模式）。

**dictPicking** (`object`)
- 默认值：`null`
- 说明：打开选择窗口前触发的回调函数，可用于权限校验或参数注入。

**dictPicked** (`object`)
- 默认值：`null`
- 说明：确认选中数据后触发的回调函数，用于处理最终选中结果。

**enableSearchBar** (`boolean`)
- 默认值：`true`
- 说明：是否显示顶部搜索栏，默认显示。

**searchAnyField** (`boolean`)
- 默认值：`true`
- 说明：是否允许在任意字段中搜索，默认开启。

**dialog** (`object`)
- 默认值：`null`
- 说明：弹窗配置对象，可自定义标题、尺寸、位置等。

**idField** (`string`)
- 默认值：`id`
- 说明：数据项中用作唯一标识的字段名，默认为 'id'。

**pagination** (`object`)
- 默认值：`null`
- 说明：分页配置对象，控制每页条数、总页数、分页器显示等。

**allowFreeInput** (`boolean`)
- 默认值：`false`
- 说明：是否允许用户自由输入非预设选项的值。

**loadTreeDataType** (`string`)
- 默认值：`default`
- 说明：树形数据加载方式，如懒加载或全量加载，默认为 default。

**onlySelectLeaf** (`boolean`)
- 默认值：`false`
- 说明：是否仅允许选择叶子节点（树形模式下），默认不限制。

**enableFullTree** (`boolean`)
- 默认值：`true`
- 说明：是否默认展开全部树节点，默认开启。

**beforeLoadData** (`object`)
- 默认值：`null`
- 说明：数据加载前触发的回调函数，可用于修改请求参数或取消加载。

**beforeSelectData** (`object`)
- 默认值：`null`
- 说明：确认选中数据前触发的回调函数，可用于校验或拦截操作。

**enableCascade** (`boolean`)
- 默认值：`false`
- 说明：是否启用级联选择功能（如省市区联动）。

**showCascadeControl** (`boolean`)
- 默认值：`false`
- 说明：是否显示级联控制开关（如“父子联动”复选框）。

**cascadeItems** (`object`)
- 默认值：`{"both":true,"up":true,"down":true,"disable":true}`
- 说明：级联控制项配置，包括父子双向、仅父、仅子、禁用等选项。

**cascadeStatus** (`string`)
- 默认值：`both`
- 说明：当前级联状态，默认为 'both'（父子双向联动）。

**expandLevel** (`number`)
- 默认值：`0`
- 说明：树形结构默认展开层级，0=不展开，-1=全展开，>0=展开到指定层级。

**enableClear** (`boolean`)
- 默认值：`true`
- 说明：是否显示清除按钮，允许用户一键清空已选值。

**enableTitle** (`boolean`)
- 默认值：`false`
- 说明：是否在弹窗顶部显示标题栏，默认不显示。

## 技术规范
- Schema ID: https://farris-design.gitee.io/lookup.schema.json
- 必填字段: ["type"]
- 组件类型: object