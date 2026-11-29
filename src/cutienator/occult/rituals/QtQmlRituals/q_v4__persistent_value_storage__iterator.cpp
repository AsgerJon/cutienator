//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4persistent_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4persistent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::PersistentValueStorage::Iterator::operator!=(const Iterator
//      &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV422PersistentValueStorage8IteratorneERKS1_(
    QV4::PersistentValueStorage::Iterator *self,
    const QV4::PersistentValueStorage::Iterator *other) {
  return self->operator!=(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void * QV4::PersistentValueStorage::Iterator::p
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV422PersistentValueStorage8Iterator1p(
    QV4::PersistentValueStorage::Iterator *self) {
  return self->p;
}

//  writes the data member void * QV4::PersistentValueStorage::Iterator::p
extern "C" Q_DECL_EXPORT
void ritual_set_3QV422PersistentValueStorage8Iterator1p(
    QV4::PersistentValueStorage::Iterator *self,
    void *value) {
  self->p = value;
}

//  reads the data member int QV4::PersistentValueStorage::Iterator::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV422PersistentValueStorage8Iterator5index(
    QV4::PersistentValueStorage::Iterator *self) {
  return self->index;
}

//  writes the data member int QV4::PersistentValueStorage::Iterator::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV422PersistentValueStorage8Iterator5index(
    QV4::PersistentValueStorage::Iterator *self,
    int value) {
  self->index = value;
}
