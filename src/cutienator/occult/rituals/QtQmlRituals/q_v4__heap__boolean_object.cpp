//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4object_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4object_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Heap::BooleanObject::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13BooleanObject4initEv(
    QV4::Heap::BooleanObject *self) {
  self->init();
}

//  void QV4::Heap::BooleanObject::init(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13BooleanObject4initEb(
    QV4::Heap::BooleanObject *self,
    bool b) {
  self->init(b);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QV4::Heap::BooleanObject::b
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Heap13BooleanObject1b(QV4::Heap::BooleanObject *self) {
  return self->b;
}

//  writes the data member bool QV4::Heap::BooleanObject::b
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13BooleanObject1b(
    QV4::Heap::BooleanObject *self,
    bool value) {
  self->b = value;
}
