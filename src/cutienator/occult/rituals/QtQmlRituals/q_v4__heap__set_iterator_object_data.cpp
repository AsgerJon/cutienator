//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4setiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4setiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::SetIteratorObjectData::~SetIteratorObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap21SetIteratorObjectDataD1Ev(
    QV4::Heap::SetIteratorObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::SetIteratorObjectData::SetIteratorObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::SetIteratorObjectData *ritual_ZN3QV44Heap21SetIteratorObjectDataC1Ev() {
  return new QV4::Heap::SetIteratorObjectData();
}

//  QV4::Heap::SetIteratorObjectData::SetIteratorObjectData(const
//      QV4::Heap::SetIteratorObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::SetIteratorObjectData *ritual_ZN3QV44Heap21SetIteratorObjectDataC1ERKS1_(
    const QV4::Heap::SetIteratorObjectData *other) {
  return new QV4::Heap::SetIteratorObjectData(*other);
}

//  reads the data member IteratorKind
//      QV4::Heap::SetIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
QV4::IteratorKind ritual_get_3QV44Heap21SetIteratorObjectData13iterationKind(
    QV4::Heap::SetIteratorObjectData *self) {
  return self->iterationKind;
}

//  writes the data member IteratorKind
//      QV4::Heap::SetIteratorObjectData::iterationKind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21SetIteratorObjectData13iterationKind(
    QV4::Heap::SetIteratorObjectData *self,
    QV4::IteratorKind value) {
  self->iterationKind = value;
}

//  reads the data member quint32
//      QV4::Heap::SetIteratorObjectData::setNextIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV44Heap21SetIteratorObjectData12setNextIndex(
    QV4::Heap::SetIteratorObjectData *self) {
  return self->setNextIndex;
}

//  writes the data member quint32
//      QV4::Heap::SetIteratorObjectData::setNextIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21SetIteratorObjectData12setNextIndex(
    QV4::Heap::SetIteratorObjectData *self,
    quint32 value) {
  self->setNextIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::SetIteratorObjectData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_SetIteratorObjectData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::SetIteratorObjectData>());
}
