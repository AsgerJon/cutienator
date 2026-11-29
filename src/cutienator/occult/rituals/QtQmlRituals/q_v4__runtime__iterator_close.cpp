//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::IteratorClose::call(ExecutionEngine *a0,
//      const Value &a1)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime13IteratorClose4callEPNS_15ExecutionEngineERKNS_5ValueE(
    QV4::ExecutionEngine *a0,
    const QV4::Value *a1) {
  return QV4::Runtime::IteratorClose::call(a0, *a1);
}

//  QV4::Runtime::IteratorClose::~IteratorClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime13IteratorCloseD1Ev(
    QV4::Runtime::IteratorClose *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::IteratorClose::IteratorClose()
extern "C" Q_DECL_EXPORT
QV4::Runtime::IteratorClose *ritual_ZN3QV47Runtime13IteratorCloseC1Ev() {
  return new QV4::Runtime::IteratorClose();
}

//  QV4::Runtime::IteratorClose::IteratorClose(const
//      QV4::Runtime::IteratorClose &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::IteratorClose *ritual_ZN3QV47Runtime13IteratorCloseC1ERKS1_(
    const QV4::Runtime::IteratorClose *other) {
  return new QV4::Runtime::IteratorClose(*other);
}
