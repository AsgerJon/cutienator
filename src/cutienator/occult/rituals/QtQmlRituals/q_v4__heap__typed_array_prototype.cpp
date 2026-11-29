//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Heap::TypedArrayPrototype::init(TypedArray::Type t)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap19TypedArrayPrototype4initENS_14TypedArrayTypeE(
    QV4::Heap::TypedArrayPrototype *self,
    QV4::Heap::TypedArray::Type t) {
  self->init(t);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TypedArray::Type
//      QV4::Heap::TypedArrayPrototype::type
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArray::Type ritual_get_3QV44Heap19TypedArrayPrototype4type(
    QV4::Heap::TypedArrayPrototype *self) {
  return self->type;
}

//  writes the data member TypedArray::Type
//      QV4::Heap::TypedArrayPrototype::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap19TypedArrayPrototype4type(
    QV4::Heap::TypedArrayPrototype *self,
    QV4::Heap::TypedArray::Type value) {
  self->type = value;
}
