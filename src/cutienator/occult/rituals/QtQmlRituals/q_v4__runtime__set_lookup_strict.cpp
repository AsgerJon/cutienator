//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Runtime::SetLookupStrict::call(Function *a0, const Value &a1,
//      int a2, const Value &a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime15SetLookupStrict4callEPNS_8FunctionERKNS_5ValueEiS6_(
    QV4::Function *a0,
    const QV4::Value *a1,
    int a2,
    const QV4::Value *a3) {
  QV4::Runtime::SetLookupStrict::call(a0, *a1, a2, *a3);
}

//  QV4::Runtime::SetLookupStrict::~SetLookupStrict()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime15SetLookupStrictD1Ev(
    QV4::Runtime::SetLookupStrict *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::SetLookupStrict::SetLookupStrict()
extern "C" Q_DECL_EXPORT
QV4::Runtime::SetLookupStrict *ritual_ZN3QV47Runtime15SetLookupStrictC1Ev() {
  return new QV4::Runtime::SetLookupStrict();
}

//  QV4::Runtime::SetLookupStrict::SetLookupStrict(const
//      QV4::Runtime::SetLookupStrict &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::SetLookupStrict *ritual_ZN3QV47Runtime15SetLookupStrictC1ERKS1_(
    const QV4::Runtime::SetLookupStrict *other) {
  return new QV4::Runtime::SetLookupStrict(*other);
}
