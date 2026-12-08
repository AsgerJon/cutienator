//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiBuffer::QSSGRhiBuffer(QSSGRhiContext &context, QRhiBuffer::Type
//      type, QRhiBuffer::UsageFlags usageMask, quint32 stride, qsizetype
//      size, QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
QSSGRhiBuffer *ritual_ZN13QSSGRhiBufferC1ER14QSSGRhiContextN10QRhiBuffer4TypeE6QFlagsINS2_9UsageFlagEEjxN17QRhiCommandBuffer11IndexFormatE(
    QSSGRhiContext *context,
    QRhiBuffer::Type type,
    int usageMask,
    quint32 stride,
    qsizetype size,
    QRhiCommandBuffer::IndexFormat indexFormat) {
  return new QSSGRhiBuffer(
      *context,
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usageMask),
      stride,
      size,
      indexFormat);
}

//  QSSGRhiBuffer::~QSSGRhiBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGRhiBufferD1Ev(QSSGRhiBuffer *self) {
  delete self;
}

//  QRhiBuffer *QSSGRhiBuffer::buffer() const
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_ZNK13QSSGRhiBuffer6bufferEv(const QSSGRhiBuffer *self) {
  return self->buffer();
}

//  quint32 QSSGRhiBuffer::stride() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK13QSSGRhiBuffer6strideEv(const QSSGRhiBuffer *self) {
  return self->stride();
}

//  quint32 QSSGRhiBuffer::numVertices() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK13QSSGRhiBuffer11numVerticesEv(const QSSGRhiBuffer *self) {
  return self->numVertices();
}

//  QRhiCommandBuffer::IndexFormat QSSGRhiBuffer::indexFormat() const
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer::IndexFormat ritual_ZNK13QSSGRhiBuffer11indexFormatEv(
    const QSSGRhiBuffer *self) {
  return self->indexFormat();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRhiContext & QSSGRhiBuffer::m_context
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_get_13QSSGRhiBuffer9m_context(QSSGRhiBuffer *self) {
  return &(self->m_context);
}

//  reads the data member QRhiBuffer * QSSGRhiBuffer::m_buffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_13QSSGRhiBuffer8m_buffer(QSSGRhiBuffer *self) {
  return self->m_buffer;
}

//  writes the data member QRhiBuffer * QSSGRhiBuffer::m_buffer
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRhiBuffer8m_buffer(
    QSSGRhiBuffer *self,
    QRhiBuffer *value) {
  self->m_buffer = value;
}

//  reads the data member quint32 QSSGRhiBuffer::m_stride
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13QSSGRhiBuffer8m_stride(QSSGRhiBuffer *self) {
  return self->m_stride;
}

//  writes the data member quint32 QSSGRhiBuffer::m_stride
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRhiBuffer8m_stride(
    QSSGRhiBuffer *self,
    quint32 value) {
  self->m_stride = value;
}

//  reads the data member QRhiCommandBuffer::IndexFormat
//      QSSGRhiBuffer::m_indexFormat
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer::IndexFormat ritual_get_13QSSGRhiBuffer13m_indexFormat(
    QSSGRhiBuffer *self) {
  return self->m_indexFormat;
}

//  writes the data member QRhiCommandBuffer::IndexFormat
//      QSSGRhiBuffer::m_indexFormat
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRhiBuffer13m_indexFormat(
    QSSGRhiBuffer *self,
    QRhiCommandBuffer::IndexFormat value) {
  self->m_indexFormat = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGRhiBuffer>());
}
