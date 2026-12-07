//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::CETypes::~CETypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal7CETypesD1Ev(
    qdesigner_internal::CETypes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::CETypes::CETypes()
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes *ritual_ZN18qdesigner_internal7CETypesC1Ev() {
  return new qdesigner_internal::CETypes();
}

//  qdesigner_internal::CETypes::CETypes(const qdesigner_internal::CETypes
//      &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes *ritual_ZN18qdesigner_internal7CETypesC1ERKS0_(
    const qdesigner_internal::CETypes *other) {
  return new qdesigner_internal::CETypes(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::CETypes, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_CETypes() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::CETypes>());
}
