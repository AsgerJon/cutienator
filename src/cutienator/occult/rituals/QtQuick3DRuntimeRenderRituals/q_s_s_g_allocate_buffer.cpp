//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGAllocateBuffer::QSSGAllocateBuffer()
extern "C" Q_DECL_EXPORT
QSSGAllocateBuffer *ritual_ZN18QSSGAllocateBufferC1Ev() {
  return new QSSGAllocateBuffer();
}

//  QSSGAllocateBuffer::QSSGAllocateBuffer(const QByteArray &inName,
//      QSSGRenderTextureFormat inFormat, QSSGRenderTextureFilterOp
//      inFilterOp, QSSGRenderTextureCoordOp inCoordOp, float inMultiplier,
//      QSSGAllocateBufferFlags inFlags)
extern "C" Q_DECL_EXPORT
QSSGAllocateBuffer *ritual_ZN18QSSGAllocateBufferC1ERK10QByteArray23QSSGRenderTextureFormat25QSSGRenderTextureFilterOp24QSSGRenderTextureCoordOpf23QSSGAllocateBufferFlags(
    const QByteArray *inName,
    const QSSGRenderTextureFormat *inFormat,
    QSSGRenderTextureFilterOp inFilterOp,
    QSSGRenderTextureCoordOp inCoordOp,
    float inMultiplier,
    const QSSGAllocateBufferFlags *inFlags) {
  return new QSSGAllocateBuffer(
      *inName,
      *inFormat,
      inFilterOp,
      inCoordOp,
      inMultiplier,
      *inFlags);
}

//  QSSGAllocateBuffer::QSSGAllocateBuffer(const QSSGAllocateBuffer &command)
extern "C" Q_DECL_EXPORT
QSSGAllocateBuffer *ritual_ZN18QSSGAllocateBufferC1ERKS_(
    const QSSGAllocateBuffer *command) {
  return new QSSGAllocateBuffer(*command);
}

//  void QSSGAllocateBuffer::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QSSGAllocateBuffer8addDebugER6QDebug(
    const QSSGAllocateBuffer *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGAllocateBuffer::~QSSGAllocateBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGAllocateBufferD1Ev(QSSGAllocateBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGAllocateBuffer::m_name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSSGAllocateBuffer6m_name(
    QSSGAllocateBuffer *self) {
  return &self->m_name;
}

//  writes the data member QByteArray QSSGAllocateBuffer::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer6m_name(
    QSSGAllocateBuffer *self,
    const QByteArray *value) {
  self->m_name = *value;
}

//  reads the data member QSSGRenderTextureFormat
//      QSSGAllocateBuffer::m_format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_18QSSGAllocateBuffer8m_format(
    QSSGAllocateBuffer *self) {
  return &self->m_format;
}

//  writes the data member QSSGRenderTextureFormat
//      QSSGAllocateBuffer::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer8m_format(
    QSSGAllocateBuffer *self,
    const QSSGRenderTextureFormat *value) {
  self->m_format = *value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGAllocateBuffer::m_filterOp
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_18QSSGAllocateBuffer10m_filterOp(
    QSSGAllocateBuffer *self) {
  return self->m_filterOp;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGAllocateBuffer::m_filterOp
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer10m_filterOp(
    QSSGAllocateBuffer *self,
    QSSGRenderTextureFilterOp value) {
  self->m_filterOp = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGAllocateBuffer::m_texCoordOp
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_18QSSGAllocateBuffer12m_texCoordOp(
    QSSGAllocateBuffer *self) {
  return self->m_texCoordOp;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGAllocateBuffer::m_texCoordOp
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer12m_texCoordOp(
    QSSGAllocateBuffer *self,
    QSSGRenderTextureCoordOp value) {
  self->m_texCoordOp = value;
}

//  reads the data member float QSSGAllocateBuffer::m_sizeMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGAllocateBuffer16m_sizeMultiplier(
    QSSGAllocateBuffer *self) {
  return self->m_sizeMultiplier;
}

//  writes the data member float QSSGAllocateBuffer::m_sizeMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer16m_sizeMultiplier(
    QSSGAllocateBuffer *self,
    float value) {
  self->m_sizeMultiplier = value;
}

//  reads the data member QSSGAllocateBufferFlags
//      QSSGAllocateBuffer::m_bufferFlags
extern "C" Q_DECL_EXPORT
QSSGAllocateBufferFlags *ritual_get_18QSSGAllocateBuffer13m_bufferFlags(
    QSSGAllocateBuffer *self) {
  return &self->m_bufferFlags;
}

//  writes the data member QSSGAllocateBufferFlags
//      QSSGAllocateBuffer::m_bufferFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGAllocateBuffer13m_bufferFlags(
    QSSGAllocateBuffer *self,
    const QSSGAllocateBufferFlags *value) {
  self->m_bufferFlags = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAllocateBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAllocateBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGAllocateBuffer>());
}
