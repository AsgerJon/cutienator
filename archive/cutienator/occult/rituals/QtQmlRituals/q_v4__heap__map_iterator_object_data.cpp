//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mapiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mapiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::MapIteratorObjectData::~MapIteratorObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap21MapIteratorObjectDataD1Ev(
    QV4::Heap::MapIteratorObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::MapIteratorObjectData::MapIteratorObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::MapIteratorObjectData *ritual_ZN3QV44Heap21MapIteratorObjectDataC1Ev() {
  return new QV4::Heap::MapIteratorObjectData();
}

//  QV4::Heap::MapIteratorObjectData::MapIteratorObjectData(const
//      QV4::Heap::MapIteratorObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::MapIteratorObjectData *ritual_ZN3QV44Heap21MapIteratorObjectDataC1ERKS1_(
    const QV4::Heap::MapIteratorObjectData *other) {
  return new QV4::Heap::MapIteratorObjectData(*other);
}

//  reads the data member IteratorKind
//      QV4::Heap::MapIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
QV4::IteratorKind ritual_get_3QV44Heap21MapIteratorObjectData13iterationKind(
    QV4::Heap::MapIteratorObjectData *self) {
  return self->iterationKind;
}

//  writes the data member IteratorKind
//      QV4::Heap::MapIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21MapIteratorObjectData13iterationKind(
    QV4::Heap::MapIteratorObjectData *self,
    QV4::IteratorKind value) {
  self->iterationKind = value;
}

//  reads the data member quint32
//      QV4::Heap::MapIteratorObjectData::mapNextIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV44Heap21MapIteratorObjectData12mapNextIndex(
    QV4::Heap::MapIteratorObjectData *self) {
  return self->mapNextIndex;
}

//  writes the data member quint32
//      QV4::Heap::MapIteratorObjectData::mapNextIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21MapIteratorObjectData12mapNextIndex(
    QV4::Heap::MapIteratorObjectData *self,
    quint32 value) {
  self->mapNextIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::MapIteratorObjectData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_MapIteratorObjectData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::MapIteratorObjectData>());
}
