//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Bool QV4::Runtime::CompareInstanceof::call(ExecutionEngine *a0, const
//      Value &a1, const Value &a2)
extern "C" Q_DECL_EXPORT
QV4::Bool ritual_ZN3QV47Runtime17CompareInstanceof4callEPNS_15ExecutionEngineERKNS_5ValueES6_(
    QV4::ExecutionEngine *a0,
    const QV4::Value *a1,
    const QV4::Value *a2) {
  return QV4::Runtime::CompareInstanceof::call(a0, *a1, *a2);
}

//  QV4::Runtime::CompareInstanceof::~CompareInstanceof()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime17CompareInstanceofD1Ev(
    QV4::Runtime::CompareInstanceof *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::CompareInstanceof::CompareInstanceof()
extern "C" Q_DECL_EXPORT
QV4::Runtime::CompareInstanceof *ritual_ZN3QV47Runtime17CompareInstanceofC1Ev() {
  return new QV4::Runtime::CompareInstanceof();
}

//  QV4::Runtime::CompareInstanceof::CompareInstanceof(const
//      QV4::Runtime::CompareInstanceof &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::CompareInstanceof *ritual_ZN3QV47Runtime17CompareInstanceofC1ERKS1_(
    const QV4::Runtime::CompareInstanceof *other) {
  return new QV4::Runtime::CompareInstanceof(*other);
}
