//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ForInIteratorObjectData::~ForInIteratorObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap23ForInIteratorObjectDataD1Ev(
    QV4::Heap::ForInIteratorObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ForInIteratorObjectData::ForInIteratorObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::ForInIteratorObjectData *ritual_ZN3QV44Heap23ForInIteratorObjectDataC1Ev() {
  return new QV4::Heap::ForInIteratorObjectData();
}

//  QV4::Heap::ForInIteratorObjectData::ForInIteratorObjectData(const
//      QV4::Heap::ForInIteratorObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ForInIteratorObjectData *ritual_ZN3QV44Heap23ForInIteratorObjectDataC1ERKS1_(
    const QV4::Heap::ForInIteratorObjectData *other) {
  return new QV4::Heap::ForInIteratorObjectData(*other);
}

//  reads the data member OwnPropertyKeyIterator *
//      QV4::Heap::ForInIteratorObjectData::iterator
extern "C" Q_DECL_EXPORT
QV4::OwnPropertyKeyIterator *ritual_get_3QV44Heap23ForInIteratorObjectData8iterator(
    QV4::Heap::ForInIteratorObjectData *self) {
  return self->iterator;
}

//  writes the data member OwnPropertyKeyIterator *
//      QV4::Heap::ForInIteratorObjectData::iterator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap23ForInIteratorObjectData8iterator(
    QV4::Heap::ForInIteratorObjectData *self,
    QV4::OwnPropertyKeyIterator *value) {
  self->iterator = value;
}
