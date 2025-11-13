# 拖拽规则 (Dragging Rules)

## 属性说明

**f-page** (`object`)
- 默认值：无
- 说明：The root class of page designed by farris.
- 必填字段: 无

### f-page 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

#### contents 内部属性

**f-page-header** (`string`)
- 默认值：无
- 说明：The class of page header designed by farris.

**f-page-main** (`object`)
- 默认值：无
- 说明：The class of page body designed by farris.

##### f-page-main 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

###### contents 内部属性

**f-struct-like-card** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

####### f-struct-like-card 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-struct-form** (`object`)
- 默认值：无
- 说明：The class of form component which has a hierarchical structure of component -> section -> respnse-form.

######### f-struct-form 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## contents 内部属性

**f-section-form** (`object`)
- 默认值：无
- 说明：The class of section which has wrapped a reponse-form component.

########### f-section-form 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ contents 内部属性

**f-form-layout** (`object`)
- 默认值：无
- 说明：The class of reponse form

############# f-form-layout 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

########### f-section-form 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

######### f-struct-form 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-struct-wrapper** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######### f-struct-wrapper 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## contents 内部属性

**f-section-tabs** (`object`)
- 默认值：无
- 说明：The class of section which has wrapped sub-grid tabs.

########### f-section-tabs 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ contents 内部属性

**f-tabs-in-card** (`object`)
- 默认值：无
- 说明：The class of tabs which contains sub-grid.

############# f-tabs-in-card 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## contents 内部属性

**f-struct-data-grid-in-card** (`object`)
- 默认值：无
- 说明：The class of sub-grid component

############### f-struct-data-grid-in-card 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

################ contents 内部属性

**f-grid-is-sub** (`object`)
- 默认值：无
- 说明：The class of sub-grid

################# f-grid-is-sub 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

################## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

############### f-struct-data-grid-in-card 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

################ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

############# f-tabs-in-card 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

########### f-section-tabs 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

########## contents 内部属性

**f-section-in-main** (`object`)
- 默认值：无
- 说明：The class of section which has wrapped a reponse-form component.

########### f-section-in-main 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

######### f-struct-wrapper 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

####### f-struct-like-card 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`object`)
- 默认值：
```json
{
  "allOf": [
    {
      "sibling": 0,
      "parent": {
        "f-page-main": true
      }
    }
  ]
}
```
- 说明：(Schema 中无描述)

###### contents 内部属性

**f-struct-data-grid** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

####### f-struct-data-grid 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## rules 内部属性

**canAccept** (`object`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

###### contents 内部属性

**f-page-main-content** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

####### f-page-main-content 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-page-content-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######### f-page-content-nav 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## contents 内部属性

**f-struct-data-grid-in-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########### f-struct-data-grid-in-nav 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ contents 内部属性

**f-page-content-nav-extend** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

**f-section-in-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############# f-section-in-nav 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

########### f-struct-data-grid-in-nav 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-page-content-main** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

###### contents 内部属性

**f-page-content** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

####### f-page-content 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-page-content-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######### f-page-content-nav 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## contents 内部属性

**f-list-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

**f-list-nav-left** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

**f-struct-data-grid-in-nav** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########### f-struct-data-grid-in-nav 内部属性

**contents** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ contents 内部属性

**f-section-form** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############# f-section-form 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

############ contents 内部属性

**f-section-grid** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############# f-section-grid 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

########### f-struct-data-grid-in-nav 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

############ rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

######### f-page-content-nav 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

######## contents 内部属性

**f-page-content-main** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######### f-page-content-main 内部属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

########## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

####### f-page-content 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

######## rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

##### f-page-main 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

###### rules 内部属性

**canAccept** (`object`)
- 默认值：
```json
{
  "anyOf": [
    { "children": 0 },
    { "children": { "length": { "not": 1 }, "f-struct-like-card": true } },
    { "children": { "scroll-spy": false, "f-page-content": false, "f-struct-like-card": false } }
  ]
}
```
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

#### contents 内部属性

**f-page-footer** (`string`)
- 默认值：无
- 说明：The class of page footer designed by farris.

### f-page 的 rules 属性

**rules** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

#### rules 内部属性

**canAccept** (`boolean`)
- 默认值：`false`
- 说明：(Schema 中无描述)

**fixed** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**hidePadding** (`boolean`)
- 默认值：`true`
- 说明：(Schema 中无描述)

**f-page-is-managelist** (`string`)
- 默认值：无
- 说明：The root class of mangement list page.

**f-page-card** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

**f-page-is-mainsubcard** (`object`)
- 默认值：无
- 说明：(Schema 中无描述)

## 技术规范
- Schema ID: https://farris-design.gitee.io/dragging-rules.schema.json
- 必填字段: []
- 组件类型: object