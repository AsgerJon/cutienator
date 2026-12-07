//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mapiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mapiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::MapIteratorObjectOffsetStruct::~MapIteratorObjectOffsetStruct(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap29MapIteratorObjectOffsetStructD1Ev(
    QV4::Heap::MapIteratorObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::MapIteratorObjectOffsetStruct::MapIteratorObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::MapIteratorObjectOffsetStruct *ritual_ZN3QV44Heap29MapIteratorObjectOffsetStructC1Ev() {
  return new QV4::Heap::MapIteratorObjectOffsetStruct();
}

//  QV4::Heap::MapIteratorObjectOffsetStruct::MapIteratorObjectOffsetStruct(c
//      onst QV4::Heap::MapIteratorObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::MapIteratorObjectOffsetStruct *ritual_ZN3QV44Heap29MapIteratorObjectOffsetStructC1ERKS1_(
    const QV4::Heap::MapIteratorObjectOffsetStruct *other) {
  return new QV4::Heap::MapIteratorObjectOffsetStruct(*other);
}

//  reads the data member IteratorKind
//      QV4::Heap::MapIteratorObjectOffsetStruct::iterationKind
extern "C" Q_DECL_EXPORT
QV4::IteratorKind ritual_get_3QV44Heap29MapIteratorObjectOffsetStruct13iterationKind(
    QV4::Heap::MapIteratorObjectOffsetStruct *self) {
  return self->iterationKind;
}

//  writes the data member IteratorKind
//      QV4::Heap::MapIteratorObjectOffsetStruct::iterationKind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap29MapIteratorObjectOffsetStruct13iterationKind(
    QV4::Heap::MapIteratorObjectOffsetStruct *self,
    QV4::IteratorKind value) {
  self->iterationKind = value;
}

//  reads the data member quint32
//      QV4::Heap::MapIteratorObjectOffsetStruct::mapNextIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV44Heap29MapIteratorObjectOffsetStruct12mapNextIndex(
    QV4::Heap::MapIteratorObjectOffsetStruct *self) {
  return self->mapNextIndex;
}

//  writes the data member quint32
//      QV4::Heap::MapIteratorObjectOffsetStruct::mapNextIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap29MapIteratorObjectOffsetStruct12mapNextIndex(
    QV4::Heap::MapIteratorObjectOffsetStruct *self,
    quint32 value) {
  self->mapNextIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::MapIteratorObjectOffsetStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_MapIteratorObjectOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::MapIteratorObjectOffsetStruct>());
}
