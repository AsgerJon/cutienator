//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::LoadProperty::call(ExecutionEngine *a0, const
//      Value &a1, int a2)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime12LoadProperty4callEPNS_15ExecutionEngineERKNS_5ValueEi(
    QV4::ExecutionEngine *a0,
    const QV4::Value *a1,
    int a2) {
  return QV4::Runtime::LoadProperty::call(a0, *a1, a2);
}

//  QV4::Runtime::LoadProperty::~LoadProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime12LoadPropertyD1Ev(
    QV4::Runtime::LoadProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::LoadProperty::LoadProperty()
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadProperty *ritual_ZN3QV47Runtime12LoadPropertyC1Ev() {
  return new QV4::Runtime::LoadProperty();
}

//  QV4::Runtime::LoadProperty::LoadProperty(const QV4::Runtime::LoadProperty
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadProperty *ritual_ZN3QV47Runtime12LoadPropertyC1ERKS1_(
    const QV4::Runtime::LoadProperty *other) {
  return new QV4::Runtime::LoadProperty(*other);
}
