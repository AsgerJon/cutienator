//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Runtime::PushCatchContext::call(ExecutionEngine *a0, int a1,
//      int a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime16PushCatchContext4callEPNS_15ExecutionEngineEii(
    QV4::ExecutionEngine *a0,
    int a1,
    int a2) {
  QV4::Runtime::PushCatchContext::call(a0, a1, a2);
}

//  QV4::Runtime::PushCatchContext::~PushCatchContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime16PushCatchContextD1Ev(
    QV4::Runtime::PushCatchContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::PushCatchContext::PushCatchContext()
extern "C" Q_DECL_EXPORT
QV4::Runtime::PushCatchContext *ritual_ZN3QV47Runtime16PushCatchContextC1Ev() {
  return new QV4::Runtime::PushCatchContext();
}

//  QV4::Runtime::PushCatchContext::PushCatchContext(const
//      QV4::Runtime::PushCatchContext &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::PushCatchContext *ritual_ZN3QV47Runtime16PushCatchContextC1ERKS1_(
    const QV4::Runtime::PushCatchContext *other) {
  return new QV4::Runtime::PushCatchContext(*other);
}
