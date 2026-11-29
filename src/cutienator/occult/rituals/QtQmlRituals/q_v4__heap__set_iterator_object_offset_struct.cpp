//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4setiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4setiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::SetIteratorObjectOffsetStruct::~SetIteratorObjectOffsetStruct(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap29SetIteratorObjectOffsetStructD1Ev(
    QV4::Heap::SetIteratorObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::SetIteratorObjectOffsetStruct::SetIteratorObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::SetIteratorObjectOffsetStruct *ritual_ZN3QV44Heap29SetIteratorObjectOffsetStructC1Ev() {
  return new QV4::Heap::SetIteratorObjectOffsetStruct();
}

//  QV4::Heap::SetIteratorObjectOffsetStruct::SetIteratorObjectOffsetStruct(c
//      onst QV4::Heap::SetIteratorObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::SetIteratorObjectOffsetStruct *ritual_ZN3QV44Heap29SetIteratorObjectOffsetStructC1ERKS1_(
    const QV4::Heap::SetIteratorObjectOffsetStruct *other) {
  return new QV4::Heap::SetIteratorObjectOffsetStruct(*other);
}

//  reads the data member IteratorKind
//      QV4::Heap::SetIteratorObjectOffsetStruct::iterationKind
extern "C" Q_DECL_EXPORT
QV4::IteratorKind ritual_get_3QV44Heap29SetIteratorObjectOffsetStruct13iterationKind(
    QV4::Heap::SetIteratorObjectOffsetStruct *self) {
  return self->iterationKind;
}

//  writes the data member IteratorKind
//      QV4::Heap::SetIteratorObjectOffsetStruct::iterationKind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap29SetIteratorObjectOffsetStruct13iterationKind(
    QV4::Heap::SetIteratorObjectOffsetStruct *self,
    QV4::IteratorKind value) {
  self->iterationKind = value;
}

//  reads the data member quint32
//      QV4::Heap::SetIteratorObjectOffsetStruct::setNextIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV44Heap29SetIteratorObjectOffsetStruct12setNextIndex(
    QV4::Heap::SetIteratorObjectOffsetStruct *self) {
  return self->setNextIndex;
}

//  writes the data member quint32
//      QV4::Heap::SetIteratorObjectOffsetStruct::setNextIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap29SetIteratorObjectOffsetStruct12setNextIndex(
    QV4::Heap::SetIteratorObjectOffsetStruct *self,
    quint32 value) {
  self->setNextIndex = value;
}
