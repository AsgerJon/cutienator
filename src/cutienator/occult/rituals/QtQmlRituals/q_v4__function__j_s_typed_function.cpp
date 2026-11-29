//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4function_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4function_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Function::JSTypedFunction::~JSTypedFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Function15JSTypedFunctionD1Ev(
    QV4::Function::JSTypedFunction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Function::JSTypedFunction::JSTypedFunction()
extern "C" Q_DECL_EXPORT
QV4::Function::JSTypedFunction *ritual_ZN3QV48Function15JSTypedFunctionC1Ev() {
  return new QV4::Function::JSTypedFunction();
}

//  QV4::Function::JSTypedFunction::JSTypedFunction(const
//      QV4::Function::JSTypedFunction &other)
extern "C" Q_DECL_EXPORT
QV4::Function::JSTypedFunction *ritual_ZN3QV48Function15JSTypedFunctionC1ERKS1_(
    const QV4::Function::JSTypedFunction *other) {
  return new QV4::Function::JSTypedFunction(*other);
}
