//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4object_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4object_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Heap::NumberObject::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap12NumberObject4initEv(QV4::Heap::NumberObject *self) {
  self->init();
}

//  void QV4::Heap::NumberObject::init(double val)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap12NumberObject4initEd(
    QV4::Heap::NumberObject *self,
    double val) {
  self->init(val);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member double QV4::Heap::NumberObject::value
extern "C" Q_DECL_EXPORT
double ritual_get_3QV44Heap12NumberObject5value(
    QV4::Heap::NumberObject *self) {
  return self->value;
}

//  writes the data member double QV4::Heap::NumberObject::value
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap12NumberObject5value(
    QV4::Heap::NumberObject *self,
    double value) {
  self->value = value;
}
