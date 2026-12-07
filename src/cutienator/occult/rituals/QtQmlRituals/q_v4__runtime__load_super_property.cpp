//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::LoadSuperProperty::call(ExecutionEngine *a0,
//      const Value &a1)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime17LoadSuperProperty4callEPNS_15ExecutionEngineERKNS_5ValueE(
    QV4::ExecutionEngine *a0,
    const QV4::Value *a1) {
  return QV4::Runtime::LoadSuperProperty::call(a0, *a1);
}

//  QV4::Runtime::LoadSuperProperty::~LoadSuperProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime17LoadSuperPropertyD1Ev(
    QV4::Runtime::LoadSuperProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::LoadSuperProperty::LoadSuperProperty()
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadSuperProperty *ritual_ZN3QV47Runtime17LoadSuperPropertyC1Ev() {
  return new QV4::Runtime::LoadSuperProperty();
}

//  QV4::Runtime::LoadSuperProperty::LoadSuperProperty(const
//      QV4::Runtime::LoadSuperProperty &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadSuperProperty *ritual_ZN3QV47Runtime17LoadSuperPropertyC1ERKS1_(
    const QV4::Runtime::LoadSuperProperty *other) {
  return new QV4::Runtime::LoadSuperProperty(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::LoadSuperProperty, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_LoadSuperProperty() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::LoadSuperProperty>());
}
