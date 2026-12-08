//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue(int v,
//      const DesignerMetaEnum &me)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetEnumValue *ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1EiRKNS_16DesignerMetaEnumE(
    int v,
    const qdesigner_internal::DesignerMetaEnum *me) {
  return new qdesigner_internal::PropertySheetEnumValue(v, *me);
}

//  qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue()
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetEnumValue *ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1Ev() {
  return new qdesigner_internal::PropertySheetEnumValue();
}

//  qdesigner_internal::PropertySheetEnumValue::~PropertySheetEnumValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22PropertySheetEnumValueD1Ev(
    qdesigner_internal::PropertySheetEnumValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue(const
//      qdesigner_internal::PropertySheetEnumValue &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetEnumValue *ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1ERKS0_(
    const qdesigner_internal::PropertySheetEnumValue *other) {
  return new qdesigner_internal::PropertySheetEnumValue(*other);
}

//  reads the data member int
//      qdesigner_internal::PropertySheetEnumValue::value
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal22PropertySheetEnumValue5value(
    qdesigner_internal::PropertySheetEnumValue *self) {
  return self->value;
}

//  writes the data member int
//      qdesigner_internal::PropertySheetEnumValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22PropertySheetEnumValue5value(
    qdesigner_internal::PropertySheetEnumValue *self,
    int value) {
  self->value = value;
}

//  reads the data member DesignerMetaEnum
//      qdesigner_internal::PropertySheetEnumValue::metaEnum
extern "C" Q_DECL_EXPORT
qdesigner_internal::DesignerMetaEnum *ritual_get_18qdesigner_internal22PropertySheetEnumValue8metaEnum(
    qdesigner_internal::PropertySheetEnumValue *self) {
  return &self->metaEnum;
}

//  writes the data member DesignerMetaEnum
//      qdesigner_internal::PropertySheetEnumValue::metaEnum
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22PropertySheetEnumValue8metaEnum(
    qdesigner_internal::PropertySheetEnumValue *self,
    const qdesigner_internal::DesignerMetaEnum *value) {
  self->metaEnum = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of qdesigner_internal::PropertySheetEnumValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_PropertySheetEnumValue() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::PropertySheetEnumValue>());
}
#endif  // !defined(Q_OS_WIN)
