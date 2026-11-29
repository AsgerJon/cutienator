//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::TypedArrayData::~TypedArrayData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14TypedArrayDataD1Ev(
    QV4::Heap::TypedArrayData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::TypedArrayData::TypedArrayData()
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayData *ritual_ZN3QV44Heap14TypedArrayDataC1Ev() {
  return new QV4::Heap::TypedArrayData();
}

//  QV4::Heap::TypedArrayData::TypedArrayData(const QV4::Heap::TypedArrayData
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayData *ritual_ZN3QV44Heap14TypedArrayDataC1ERKS1_(
    const QV4::Heap::TypedArrayData *other) {
  return new QV4::Heap::TypedArrayData(*other);
}

//  reads the data member const TypedArrayOperations *
//      QV4::Heap::TypedArrayData::type
extern "C" Q_DECL_EXPORT
const QV4::TypedArrayOperations *ritual_get_3QV44Heap14TypedArrayData4type(
    QV4::Heap::TypedArrayData *self) {
  return self->type;
}

//  writes the data member const TypedArrayOperations *
//      QV4::Heap::TypedArrayData::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14TypedArrayData4type(
    QV4::Heap::TypedArrayData *self,
    const QV4::TypedArrayOperations *value) {
  self->type = value;
}

//  reads the data member uint QV4::Heap::TypedArrayData::byteLength
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap14TypedArrayData10byteLength(
    QV4::Heap::TypedArrayData *self) {
  return self->byteLength;
}

//  writes the data member uint QV4::Heap::TypedArrayData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14TypedArrayData10byteLength(
    QV4::Heap::TypedArrayData *self,
    uint value) {
  self->byteLength = value;
}

//  reads the data member uint QV4::Heap::TypedArrayData::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap14TypedArrayData10byteOffset(
    QV4::Heap::TypedArrayData *self) {
  return self->byteOffset;
}

//  writes the data member uint QV4::Heap::TypedArrayData::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14TypedArrayData10byteOffset(
    QV4::Heap::TypedArrayData *self,
    uint value) {
  self->byteOffset = value;
}

//  reads the data member uint QV4::Heap::TypedArrayData::arrayType
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap14TypedArrayData9arrayType(
    QV4::Heap::TypedArrayData *self) {
  return self->arrayType;
}

//  writes the data member uint QV4::Heap::TypedArrayData::arrayType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14TypedArrayData9arrayType(
    QV4::Heap::TypedArrayData *self,
    uint value) {
  self->arrayType = value;
}
