//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Heap::ConstructorFunction::markObjects(Heap::Base *b, MarkStack
//      *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap19ConstructorFunction11markObjectsEPNS0_4BaseEPNS_9MarkStackE(
    QV4::Heap::Base *b,
    QV4::MarkStack *stack) {
  QV4::Heap::ConstructorFunction::markObjects(b, stack);
}

//  QV4::Heap::ConstructorFunction as the QV4::Heap::ConstructorFunctionData
//      it is built on
extern "C" Q_DECL_EXPORT
QV4::Heap::ConstructorFunctionData *ritual_cast_QV4_Heap_ConstructorFunction_QV4_Heap_ConstructorFunctionData(
    QV4::Heap::ConstructorFunction *self) {
  return static_cast<QV4::Heap::ConstructorFunctionData *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QV4::Heap::ConstructorFunction::isDerivedConstructor
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Heap19ConstructorFunction20isDerivedConstructor(
    QV4::Heap::ConstructorFunction *self) {
  return self->isDerivedConstructor;
}

//  writes the data member bool
//      QV4::Heap::ConstructorFunction::isDerivedConstructor
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap19ConstructorFunction20isDerivedConstructor(
    QV4::Heap::ConstructorFunction *self,
    bool value) {
  self->isDerivedConstructor = value;
}
