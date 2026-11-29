//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::UMinus::call(const Value &a0)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime6UMinus4callERKNS_5ValueE(
    const QV4::Value *a0) {
  return QV4::Runtime::UMinus::call(*a0);
}

//  QV4::Runtime::UMinus::~UMinus()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime6UMinusD1Ev(QV4::Runtime::UMinus *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::UMinus::UMinus()
extern "C" Q_DECL_EXPORT
QV4::Runtime::UMinus *ritual_ZN3QV47Runtime6UMinusC1Ev() {
  return new QV4::Runtime::UMinus();
}

//  QV4::Runtime::UMinus::UMinus(const QV4::Runtime::UMinus &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::UMinus *ritual_ZN3QV47Runtime6UMinusC1ERKS1_(
    const QV4::Runtime::UMinus *other) {
  return new QV4::Runtime::UMinus(*other);
}
