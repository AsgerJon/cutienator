//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Runtime::PushBlockContext::call(ExecutionEngine *a0, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime16PushBlockContext4callEPNS_15ExecutionEngineEi(
    QV4::ExecutionEngine *a0,
    int a1) {
  QV4::Runtime::PushBlockContext::call(a0, a1);
}

//  QV4::Runtime::PushBlockContext::~PushBlockContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime16PushBlockContextD1Ev(
    QV4::Runtime::PushBlockContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::PushBlockContext::PushBlockContext()
extern "C" Q_DECL_EXPORT
QV4::Runtime::PushBlockContext *ritual_ZN3QV47Runtime16PushBlockContextC1Ev() {
  return new QV4::Runtime::PushBlockContext();
}

//  QV4::Runtime::PushBlockContext::PushBlockContext(const
//      QV4::Runtime::PushBlockContext &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::PushBlockContext *ritual_ZN3QV47Runtime16PushBlockContextC1ERKS1_(
    const QV4::Runtime::PushBlockContext *other) {
  return new QV4::Runtime::PushBlockContext(*other);
}
