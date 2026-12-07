//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4arrayiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4arrayiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ArrayIteratorObjectData::~ArrayIteratorObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap23ArrayIteratorObjectDataD1Ev(
    QV4::Heap::ArrayIteratorObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ArrayIteratorObjectData::ArrayIteratorObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrayIteratorObjectData *ritual_ZN3QV44Heap23ArrayIteratorObjectDataC1Ev() {
  return new QV4::Heap::ArrayIteratorObjectData();
}

//  QV4::Heap::ArrayIteratorObjectData::ArrayIteratorObjectData(const
//      QV4::Heap::ArrayIteratorObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrayIteratorObjectData *ritual_ZN3QV44Heap23ArrayIteratorObjectDataC1ERKS1_(
    const QV4::Heap::ArrayIteratorObjectData *other) {
  return new QV4::Heap::ArrayIteratorObjectData(*other);
}

//  reads the data member IteratorKind
//      QV4::Heap::ArrayIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
QV4::IteratorKind ritual_get_3QV44Heap23ArrayIteratorObjectData13iterationKind(
    QV4::Heap::ArrayIteratorObjectData *self) {
  return self->iterationKind;
}

//  writes the data member IteratorKind
//      QV4::Heap::ArrayIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap23ArrayIteratorObjectData13iterationKind(
    QV4::Heap::ArrayIteratorObjectData *self,
    QV4::IteratorKind value) {
  self->iterationKind = value;
}

//  reads the data member quint32
//      QV4::Heap::ArrayIteratorObjectData::nextIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV44Heap23ArrayIteratorObjectData9nextIndex(
    QV4::Heap::ArrayIteratorObjectData *self) {
  return self->nextIndex;
}

//  writes the data member quint32
//      QV4::Heap::ArrayIteratorObjectData::nextIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap23ArrayIteratorObjectData9nextIndex(
    QV4::Heap::ArrayIteratorObjectData *self,
    quint32 value) {
  self->nextIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ArrayIteratorObjectData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ArrayIteratorObjectData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ArrayIteratorObjectData>());
}
