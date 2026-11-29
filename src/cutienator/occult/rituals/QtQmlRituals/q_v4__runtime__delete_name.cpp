//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::DeleteName::call(ExecutionEngine *a0,
//      Function *a1, int a2)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime10DeleteName4callEPNS_15ExecutionEngineEPNS_8FunctionEi(
    QV4::ExecutionEngine *a0,
    QV4::Function *a1,
    int a2) {
  return QV4::Runtime::DeleteName::call(a0, a1, a2);
}

//  QV4::Runtime::DeleteName::~DeleteName()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime10DeleteNameD1Ev(QV4::Runtime::DeleteName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::DeleteName::DeleteName()
extern "C" Q_DECL_EXPORT
QV4::Runtime::DeleteName *ritual_ZN3QV47Runtime10DeleteNameC1Ev() {
  return new QV4::Runtime::DeleteName();
}

//  QV4::Runtime::DeleteName::DeleteName(const QV4::Runtime::DeleteName
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::DeleteName *ritual_ZN3QV47Runtime10DeleteNameC1ERKS1_(
    const QV4::Runtime::DeleteName *other) {
  return new QV4::Runtime::DeleteName(*other);
}
