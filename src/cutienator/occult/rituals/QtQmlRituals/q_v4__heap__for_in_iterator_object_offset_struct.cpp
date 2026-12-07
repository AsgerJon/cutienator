//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4objectiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ForInIteratorObjectOffsetStruct::~ForInIteratorObjectOffsetStr
//      uct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructD1Ev(
    QV4::Heap::ForInIteratorObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ForInIteratorObjectOffsetStruct::ForInIteratorObjectOffsetStru
//      ct()
extern "C" Q_DECL_EXPORT
QV4::Heap::ForInIteratorObjectOffsetStruct *ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructC1Ev() {
  return new QV4::Heap::ForInIteratorObjectOffsetStruct();
}

//  QV4::Heap::ForInIteratorObjectOffsetStruct::ForInIteratorObjectOffsetStru
//      ct(const QV4::Heap::ForInIteratorObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ForInIteratorObjectOffsetStruct *ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructC1ERKS1_(
    const QV4::Heap::ForInIteratorObjectOffsetStruct *other) {
  return new QV4::Heap::ForInIteratorObjectOffsetStruct(*other);
}

//  reads the data member OwnPropertyKeyIterator *
//      QV4::Heap::ForInIteratorObjectOffsetStruct::iterator
extern "C" Q_DECL_EXPORT
QV4::OwnPropertyKeyIterator *ritual_get_3QV44Heap31ForInIteratorObjectOffsetStruct8iterator(
    QV4::Heap::ForInIteratorObjectOffsetStruct *self) {
  return self->iterator;
}

//  writes the data member OwnPropertyKeyIterator *
//      QV4::Heap::ForInIteratorObjectOffsetStruct::iterator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap31ForInIteratorObjectOffsetStruct8iterator(
    QV4::Heap::ForInIteratorObjectOffsetStruct *self,
    QV4::OwnPropertyKeyIterator *value) {
  self->iterator = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ForInIteratorObjectOffsetStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ForInIteratorObjectOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ForInIteratorObjectOffsetStruct>());
}
