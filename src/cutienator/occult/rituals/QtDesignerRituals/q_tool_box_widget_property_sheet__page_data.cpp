//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_toolbox_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_toolbox_p.h>
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QToolBoxWidgetPropertySheet::PageData::PageData()
extern "C" Q_DECL_EXPORT
QToolBoxWidgetPropertySheet::PageData *ritual_ZN27QToolBoxWidgetPropertySheet8PageDataC1Ev() {
  return new QToolBoxWidgetPropertySheet::PageData();
}

//  reads the data member qdesigner_internal::PropertySheetStringValue
//      QToolBoxWidgetPropertySheet::PageData::text
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_get_27QToolBoxWidgetPropertySheet8PageData4text(
    QToolBoxWidgetPropertySheet::PageData *self) {
  return &self->text;
}

//  writes the data member qdesigner_internal::PropertySheetStringValue
//      QToolBoxWidgetPropertySheet::PageData::text
extern "C" Q_DECL_EXPORT
void ritual_set_27QToolBoxWidgetPropertySheet8PageData4text(
    QToolBoxWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetStringValue *value) {
  self->text = *value;
}

//  reads the data member qdesigner_internal::PropertySheetStringValue
//      QToolBoxWidgetPropertySheet::PageData::tooltip
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_get_27QToolBoxWidgetPropertySheet8PageData7tooltip(
    QToolBoxWidgetPropertySheet::PageData *self) {
  return &self->tooltip;
}

//  writes the data member qdesigner_internal::PropertySheetStringValue
//      QToolBoxWidgetPropertySheet::PageData::tooltip
extern "C" Q_DECL_EXPORT
void ritual_set_27QToolBoxWidgetPropertySheet8PageData7tooltip(
    QToolBoxWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetStringValue *value) {
  self->tooltip = *value;
}

//  reads the data member qdesigner_internal::PropertySheetIconValue
//      QToolBoxWidgetPropertySheet::PageData::icon
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetIconValue *ritual_get_27QToolBoxWidgetPropertySheet8PageData4icon(
    QToolBoxWidgetPropertySheet::PageData *self) {
  return &self->icon;
}

//  writes the data member qdesigner_internal::PropertySheetIconValue
//      QToolBoxWidgetPropertySheet::PageData::icon
extern "C" Q_DECL_EXPORT
void ritual_set_27QToolBoxWidgetPropertySheet8PageData4icon(
    QToolBoxWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetIconValue *value) {
  self->icon = *value;
}
