//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiRenderBuffer::NativeRenderBuffer::~NativeRenderBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRhiRenderBuffer18NativeRenderBufferD1Ev(
    QRhiRenderBuffer::NativeRenderBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer()
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::NativeRenderBuffer *ritual_ZN16QRhiRenderBuffer18NativeRenderBufferC1Ev() {
  return new QRhiRenderBuffer::NativeRenderBuffer();
}

//  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
//      QRhiRenderBuffer::NativeRenderBuffer &other)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::NativeRenderBuffer *ritual_ZN16QRhiRenderBuffer18NativeRenderBufferC1ERKS0_(
    const QRhiRenderBuffer::NativeRenderBuffer *other) {
  return new QRhiRenderBuffer::NativeRenderBuffer(*other);
}

//  reads the data member quint64
//      QRhiRenderBuffer::NativeRenderBuffer::object
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QRhiRenderBuffer18NativeRenderBuffer6object(
    QRhiRenderBuffer::NativeRenderBuffer *self) {
  return self->object;
}

//  writes the data member quint64
//      QRhiRenderBuffer::NativeRenderBuffer::object
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer18NativeRenderBuffer6object(
    QRhiRenderBuffer::NativeRenderBuffer *self,
    quint64 value) {
  self->object = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiRenderBuffer::NativeRenderBuffer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiRenderBuffer_NativeRenderBuffer() {
  return new QMetaType(QMetaType::fromType<QRhiRenderBuffer::NativeRenderBuffer>());
}
