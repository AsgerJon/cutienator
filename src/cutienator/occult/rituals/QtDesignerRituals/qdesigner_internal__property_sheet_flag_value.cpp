//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue(int v,
//      const DesignerMetaFlags &mf)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetFlagValue *ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1EiRKNS_17DesignerMetaFlagsE(
    int v,
    const qdesigner_internal::DesignerMetaFlags *mf) {
  return new qdesigner_internal::PropertySheetFlagValue(v, *mf);
}

//  qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue()
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetFlagValue *ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1Ev() {
  return new qdesigner_internal::PropertySheetFlagValue();
}

//  qdesigner_internal::PropertySheetFlagValue::~PropertySheetFlagValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22PropertySheetFlagValueD1Ev(
    qdesigner_internal::PropertySheetFlagValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue(const
//      qdesigner_internal::PropertySheetFlagValue &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetFlagValue *ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1ERKS0_(
    const qdesigner_internal::PropertySheetFlagValue *other) {
  return new qdesigner_internal::PropertySheetFlagValue(*other);
}

//  reads the data member int
//      qdesigner_internal::PropertySheetFlagValue::value
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal22PropertySheetFlagValue5value(
    qdesigner_internal::PropertySheetFlagValue *self) {
  return self->value;
}

//  writes the data member int
//      qdesigner_internal::PropertySheetFlagValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22PropertySheetFlagValue5value(
    qdesigner_internal::PropertySheetFlagValue *self,
    int value) {
  self->value = value;
}

//  reads the data member DesignerMetaFlags
//      qdesigner_internal::PropertySheetFlagValue::metaFlags
extern "C" Q_DECL_EXPORT
qdesigner_internal::DesignerMetaFlags *ritual_get_18qdesigner_internal22PropertySheetFlagValue9metaFlags(
    qdesigner_internal::PropertySheetFlagValue *self) {
  return &self->metaFlags;
}

//  writes the data member DesignerMetaFlags
//      qdesigner_internal::PropertySheetFlagValue::metaFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22PropertySheetFlagValue9metaFlags(
    qdesigner_internal::PropertySheetFlagValue *self,
    const qdesigner_internal::DesignerMetaFlags *value) {
  self->metaFlags = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of qdesigner_internal::PropertySheetFlagValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_PropertySheetFlagValue() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::PropertySheetFlagValue>());
}
#endif  // !defined(Q_OS_WIN)
