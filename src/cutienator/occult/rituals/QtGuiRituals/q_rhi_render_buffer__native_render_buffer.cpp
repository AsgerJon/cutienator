//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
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
