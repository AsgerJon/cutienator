//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/bufferutils_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/bufferutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::BufferInfo::BufferInfo()
extern "C" Q_DECL_EXPORT
Qt3DCore::BufferInfo *ritual_ZN8Qt3DCore10BufferInfoC1Ev() {
  return new Qt3DCore::BufferInfo();
}

//  Qt3DCore::BufferInfo::~BufferInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10BufferInfoD1Ev(Qt3DCore::BufferInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  Qt3DCore::BufferInfo::BufferInfo(const Qt3DCore::BufferInfo &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::BufferInfo *ritual_ZN8Qt3DCore10BufferInfoC1ERKS0_(
    const Qt3DCore::BufferInfo *other) {
  return new Qt3DCore::BufferInfo(*other);
}

//  reads the data member QByteArray Qt3DCore::BufferInfo::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore10BufferInfo4data(
    Qt3DCore::BufferInfo *self) {
  return &self->data;
}

//  writes the data member QByteArray Qt3DCore::BufferInfo::data
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo4data(
    Qt3DCore::BufferInfo *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DCore::BufferInfo::type
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_8Qt3DCore10BufferInfo4type(
    Qt3DCore::BufferInfo *self) {
  return self->type;
}

//  writes the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DCore::BufferInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo4type(
    Qt3DCore::BufferInfo *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->type = value;
}

//  reads the data member uint Qt3DCore::BufferInfo::dataSize
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore10BufferInfo8dataSize(Qt3DCore::BufferInfo *self) {
  return self->dataSize;
}

//  writes the data member uint Qt3DCore::BufferInfo::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo8dataSize(
    Qt3DCore::BufferInfo *self,
    uint value) {
  self->dataSize = value;
}

//  reads the data member uint Qt3DCore::BufferInfo::count
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore10BufferInfo5count(Qt3DCore::BufferInfo *self) {
  return self->count;
}

//  writes the data member uint Qt3DCore::BufferInfo::count
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo5count(
    Qt3DCore::BufferInfo *self,
    uint value) {
  self->count = value;
}

//  reads the data member uint Qt3DCore::BufferInfo::byteStride
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore10BufferInfo10byteStride(
    Qt3DCore::BufferInfo *self) {
  return self->byteStride;
}

//  writes the data member uint Qt3DCore::BufferInfo::byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo10byteStride(
    Qt3DCore::BufferInfo *self,
    uint value) {
  self->byteStride = value;
}

//  reads the data member uint Qt3DCore::BufferInfo::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore10BufferInfo10byteOffset(
    Qt3DCore::BufferInfo *self) {
  return self->byteOffset;
}

//  writes the data member uint Qt3DCore::BufferInfo::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo10byteOffset(
    Qt3DCore::BufferInfo *self,
    uint value) {
  self->byteOffset = value;
}

//  reads the data member bool Qt3DCore::BufferInfo::restartEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore10BufferInfo14restartEnabled(
    Qt3DCore::BufferInfo *self) {
  return self->restartEnabled;
}

//  writes the data member bool Qt3DCore::BufferInfo::restartEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo14restartEnabled(
    Qt3DCore::BufferInfo *self,
    bool value) {
  self->restartEnabled = value;
}

//  reads the data member int Qt3DCore::BufferInfo::restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore10BufferInfo17restartIndexValue(
    Qt3DCore::BufferInfo *self) {
  return self->restartIndexValue;
}

//  writes the data member int Qt3DCore::BufferInfo::restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10BufferInfo17restartIndexValue(
    Qt3DCore::BufferInfo *self,
    int value) {
  self->restartIndexValue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::BufferInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_BufferInfo() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::BufferInfo>());
}
