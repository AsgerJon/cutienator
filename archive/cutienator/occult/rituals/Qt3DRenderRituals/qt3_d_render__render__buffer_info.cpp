//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/bufferutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/bufferutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::BufferInfo::BufferInfo()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferInfo *ritual_ZN10Qt3DRender6Render10BufferInfoC1Ev() {
  return new Qt3DRender::Render::BufferInfo();
}

//  Qt3DRender::Render::BufferInfo::~BufferInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10BufferInfoD1Ev(
    Qt3DRender::Render::BufferInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  Qt3DRender::Render::BufferInfo::BufferInfo(const
//      Qt3DRender::Render::BufferInfo &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferInfo *ritual_ZN10Qt3DRender6Render10BufferInfoC1ERKS1_(
    const Qt3DRender::Render::BufferInfo *other) {
  return new Qt3DRender::Render::BufferInfo(*other);
}

//  reads the data member QByteArray Qt3DRender::Render::BufferInfo::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender6Render10BufferInfo4data(
    Qt3DRender::Render::BufferInfo *self) {
  return &self->data;
}

//  writes the data member QByteArray Qt3DRender::Render::BufferInfo::data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo4data(
    Qt3DRender::Render::BufferInfo *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::BufferInfo::type
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_10Qt3DRender6Render10BufferInfo4type(
    Qt3DRender::Render::BufferInfo *self) {
  return self->type;
}

//  writes the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::BufferInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo4type(
    Qt3DRender::Render::BufferInfo *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->type = value;
}

//  reads the data member uint Qt3DRender::Render::BufferInfo::dataSize
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render10BufferInfo8dataSize(
    Qt3DRender::Render::BufferInfo *self) {
  return self->dataSize;
}

//  writes the data member uint Qt3DRender::Render::BufferInfo::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo8dataSize(
    Qt3DRender::Render::BufferInfo *self,
    uint value) {
  self->dataSize = value;
}

//  reads the data member uint Qt3DRender::Render::BufferInfo::count
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render10BufferInfo5count(
    Qt3DRender::Render::BufferInfo *self) {
  return self->count;
}

//  writes the data member uint Qt3DRender::Render::BufferInfo::count
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo5count(
    Qt3DRender::Render::BufferInfo *self,
    uint value) {
  self->count = value;
}

//  reads the data member uint Qt3DRender::Render::BufferInfo::byteStride
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render10BufferInfo10byteStride(
    Qt3DRender::Render::BufferInfo *self) {
  return self->byteStride;
}

//  writes the data member uint Qt3DRender::Render::BufferInfo::byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo10byteStride(
    Qt3DRender::Render::BufferInfo *self,
    uint value) {
  self->byteStride = value;
}

//  reads the data member uint Qt3DRender::Render::BufferInfo::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render10BufferInfo10byteOffset(
    Qt3DRender::Render::BufferInfo *self) {
  return self->byteOffset;
}

//  writes the data member uint Qt3DRender::Render::BufferInfo::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo10byteOffset(
    Qt3DRender::Render::BufferInfo *self,
    uint value) {
  self->byteOffset = value;
}

//  reads the data member bool Qt3DRender::Render::BufferInfo::restartEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render10BufferInfo14restartEnabled(
    Qt3DRender::Render::BufferInfo *self) {
  return self->restartEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::BufferInfo::restartEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo14restartEnabled(
    Qt3DRender::Render::BufferInfo *self,
    bool value) {
  self->restartEnabled = value;
}

//  reads the data member int
//      Qt3DRender::Render::BufferInfo::restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render10BufferInfo17restartIndexValue(
    Qt3DRender::Render::BufferInfo *self) {
  return self->restartIndexValue;
}

//  writes the data member int
//      Qt3DRender::Render::BufferInfo::restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10BufferInfo17restartIndexValue(
    Qt3DRender::Render::BufferInfo *self,
    int value) {
  self->restartIndexValue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::BufferInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_BufferInfo() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::BufferInfo>());
}
