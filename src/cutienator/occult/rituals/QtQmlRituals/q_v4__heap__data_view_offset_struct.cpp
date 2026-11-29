//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4dataview_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4dataview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::DataViewOffsetStruct::~DataViewOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap20DataViewOffsetStructD1Ev(
    QV4::Heap::DataViewOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::DataViewOffsetStruct *ritual_ZN3QV44Heap20DataViewOffsetStructC1Ev() {
  return new QV4::Heap::DataViewOffsetStruct();
}

//  QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct(const
//      QV4::Heap::DataViewOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::DataViewOffsetStruct *ritual_ZN3QV44Heap20DataViewOffsetStructC1ERKS1_(
    const QV4::Heap::DataViewOffsetStruct *other) {
  return new QV4::Heap::DataViewOffsetStruct(*other);
}

//  reads the data member uint QV4::Heap::DataViewOffsetStruct::byteLength
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap20DataViewOffsetStruct10byteLength(
    QV4::Heap::DataViewOffsetStruct *self) {
  return self->byteLength;
}

//  writes the data member uint QV4::Heap::DataViewOffsetStruct::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap20DataViewOffsetStruct10byteLength(
    QV4::Heap::DataViewOffsetStruct *self,
    uint value) {
  self->byteLength = value;
}

//  reads the data member uint QV4::Heap::DataViewOffsetStruct::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap20DataViewOffsetStruct10byteOffset(
    QV4::Heap::DataViewOffsetStruct *self) {
  return self->byteOffset;
}

//  writes the data member uint QV4::Heap::DataViewOffsetStruct::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap20DataViewOffsetStruct10byteOffset(
    QV4::Heap::DataViewOffsetStruct *self,
    uint value) {
  self->byteOffset = value;
}
