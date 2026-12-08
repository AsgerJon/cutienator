//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::TypedArrayOffsetStruct::~TypedArrayOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap22TypedArrayOffsetStructD1Ev(
    QV4::Heap::TypedArrayOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayOffsetStruct *ritual_ZN3QV44Heap22TypedArrayOffsetStructC1Ev() {
  return new QV4::Heap::TypedArrayOffsetStruct();
}

//  QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct(const
//      QV4::Heap::TypedArrayOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayOffsetStruct *ritual_ZN3QV44Heap22TypedArrayOffsetStructC1ERKS1_(
    const QV4::Heap::TypedArrayOffsetStruct *other) {
  return new QV4::Heap::TypedArrayOffsetStruct(*other);
}

//  reads the data member const TypedArrayOperations *
//      QV4::Heap::TypedArrayOffsetStruct::type
extern "C" Q_DECL_EXPORT
const QV4::TypedArrayOperations *ritual_get_3QV44Heap22TypedArrayOffsetStruct4type(
    QV4::Heap::TypedArrayOffsetStruct *self) {
  return self->type;
}

//  writes the data member const TypedArrayOperations *
//      QV4::Heap::TypedArrayOffsetStruct::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap22TypedArrayOffsetStruct4type(
    QV4::Heap::TypedArrayOffsetStruct *self,
    const QV4::TypedArrayOperations *value) {
  self->type = value;
}

//  reads the data member uint QV4::Heap::TypedArrayOffsetStruct::byteLength
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap22TypedArrayOffsetStruct10byteLength(
    QV4::Heap::TypedArrayOffsetStruct *self) {
  return self->byteLength;
}

//  writes the data member uint QV4::Heap::TypedArrayOffsetStruct::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap22TypedArrayOffsetStruct10byteLength(
    QV4::Heap::TypedArrayOffsetStruct *self,
    uint value) {
  self->byteLength = value;
}

//  reads the data member uint QV4::Heap::TypedArrayOffsetStruct::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap22TypedArrayOffsetStruct10byteOffset(
    QV4::Heap::TypedArrayOffsetStruct *self) {
  return self->byteOffset;
}

//  writes the data member uint QV4::Heap::TypedArrayOffsetStruct::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap22TypedArrayOffsetStruct10byteOffset(
    QV4::Heap::TypedArrayOffsetStruct *self,
    uint value) {
  self->byteOffset = value;
}

//  reads the data member uint QV4::Heap::TypedArrayOffsetStruct::arrayType
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap22TypedArrayOffsetStruct9arrayType(
    QV4::Heap::TypedArrayOffsetStruct *self) {
  return self->arrayType;
}

//  writes the data member uint QV4::Heap::TypedArrayOffsetStruct::arrayType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap22TypedArrayOffsetStruct9arrayType(
    QV4::Heap::TypedArrayOffsetStruct *self,
    uint value) {
  self->arrayType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::TypedArrayOffsetStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_TypedArrayOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::TypedArrayOffsetStruct>());
}
