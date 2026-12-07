//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_tabwidget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_tabwidget_p.h>
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTabWidgetPropertySheet::PageData::PageData()
extern "C" Q_DECL_EXPORT
QTabWidgetPropertySheet::PageData *ritual_ZN23QTabWidgetPropertySheet8PageDataC1Ev() {
  return new QTabWidgetPropertySheet::PageData();
}

//  reads the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::text
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_get_23QTabWidgetPropertySheet8PageData4text(
    QTabWidgetPropertySheet::PageData *self) {
  return &self->text;
}

//  writes the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::text
extern "C" Q_DECL_EXPORT
void ritual_set_23QTabWidgetPropertySheet8PageData4text(
    QTabWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetStringValue *value) {
  self->text = *value;
}

//  reads the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::tooltip
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_get_23QTabWidgetPropertySheet8PageData7tooltip(
    QTabWidgetPropertySheet::PageData *self) {
  return &self->tooltip;
}

//  writes the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::tooltip
extern "C" Q_DECL_EXPORT
void ritual_set_23QTabWidgetPropertySheet8PageData7tooltip(
    QTabWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetStringValue *value) {
  self->tooltip = *value;
}

//  reads the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::whatsthis
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_get_23QTabWidgetPropertySheet8PageData9whatsthis(
    QTabWidgetPropertySheet::PageData *self) {
  return &self->whatsthis;
}

//  writes the data member qdesigner_internal::PropertySheetStringValue
//      QTabWidgetPropertySheet::PageData::whatsthis
extern "C" Q_DECL_EXPORT
void ritual_set_23QTabWidgetPropertySheet8PageData9whatsthis(
    QTabWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetStringValue *value) {
  self->whatsthis = *value;
}

//  reads the data member qdesigner_internal::PropertySheetIconValue
//      QTabWidgetPropertySheet::PageData::icon
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetIconValue *ritual_get_23QTabWidgetPropertySheet8PageData4icon(
    QTabWidgetPropertySheet::PageData *self) {
  return &self->icon;
}

//  writes the data member qdesigner_internal::PropertySheetIconValue
//      QTabWidgetPropertySheet::PageData::icon
extern "C" Q_DECL_EXPORT
void ritual_set_23QTabWidgetPropertySheet8PageData4icon(
    QTabWidgetPropertySheet::PageData *self,
    const qdesigner_internal::PropertySheetIconValue *value) {
  self->icon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QTabWidgetPropertySheet::PageData::~PageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTabWidgetPropertySheet8PageDataD1Ev(
    QTabWidgetPropertySheet::PageData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTabWidgetPropertySheet::PageData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTabWidgetPropertySheet_PageData() {
  return new QMetaType(QMetaType::fromType<QTabWidgetPropertySheet::PageData>());
}
