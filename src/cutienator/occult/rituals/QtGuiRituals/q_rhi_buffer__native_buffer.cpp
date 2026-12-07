//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiBuffer::NativeBuffer::~NativeBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiBuffer12NativeBufferD1Ev(
    QRhiBuffer::NativeBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiBuffer::NativeBuffer::NativeBuffer()
extern "C" Q_DECL_EXPORT
QRhiBuffer::NativeBuffer *ritual_ZN10QRhiBuffer12NativeBufferC1Ev() {
  return new QRhiBuffer::NativeBuffer();
}

//  QRhiBuffer::NativeBuffer::NativeBuffer(const QRhiBuffer::NativeBuffer
//      &other)
extern "C" Q_DECL_EXPORT
QRhiBuffer::NativeBuffer *ritual_ZN10QRhiBuffer12NativeBufferC1ERKS0_(
    const QRhiBuffer::NativeBuffer *other) {
  return new QRhiBuffer::NativeBuffer(*other);
}

//  reads the data member int QRhiBuffer::NativeBuffer::slotCount
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiBuffer12NativeBuffer9slotCount(
    QRhiBuffer::NativeBuffer *self) {
  return self->slotCount;
}

//  writes the data member int QRhiBuffer::NativeBuffer::slotCount
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiBuffer12NativeBuffer9slotCount(
    QRhiBuffer::NativeBuffer *self,
    int value) {
  self->slotCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiBuffer::NativeBuffer, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiBuffer_NativeBuffer() {
  return new QMetaType(QMetaType::fromType<QRhiBuffer::NativeBuffer>());
}
