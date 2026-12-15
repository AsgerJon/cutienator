//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiBuffer::NativeBuffer, a struct Qt writes inside QRhiBuffer: what a
//  buffer is to the graphics API under Qt's rendering layer: up to three
//  addresses, each of what that API knows one buffer of its own by, and how
//  many of the three are in use. Qt declares it in 'rhi/qrhi.h' and gives
//  its objects in 'QRhiBuffer::nativeBuffer'. It has data members alone,
//  each read and written by rituals of its own; the three addresses are read
//  and written one at a time. The dev tooling writes no ritual file for a
//  class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiBuffer::NativeBuffer::NativeBuffer(), which the compiler writes; made
//      with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiBuffer::NativeBuffer *ritual_cute_rhi_native_buffer_new() {
  return new QRhiBuffer::NativeBuffer();
}

//  QRhiBuffer::NativeBuffer::NativeBuffer(const QRhiBuffer::NativeBuffer
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiBuffer::NativeBuffer *ritual_cute_rhi_native_buffer_copy(
    const QRhiBuffer::NativeBuffer *other) {
  return new QRhiBuffer::NativeBuffer(*other);
}

//  QRhiBuffer::NativeBuffer::~NativeBuffer(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_buffer_drop(QRhiBuffer::NativeBuffer *self) {
  delete self;
}

//  reads one of the three of the data member 'const void
//      *QRhiBuffer::NativeBuffer::objects[3]'; Python hands 0, 1 or 2
extern "C" Q_DECL_EXPORT
const void *ritual_cute_rhi_native_buffer_object_at(
    const QRhiBuffer::NativeBuffer *self,
    int index) {
  return self->objects[index];
}

//  writes one of the three of the data member 'const void
//      *QRhiBuffer::NativeBuffer::objects[3]'; Python hands 0, 1 or 2
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_buffer_set_object_at(
    QRhiBuffer::NativeBuffer *self,
    int index,
    const void *value) {
  self->objects[index] = value;
}

//  reads the data member int QRhiBuffer::NativeBuffer::slotCount
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_native_buffer_slot_count(
    const QRhiBuffer::NativeBuffer *self) {
  return self->slotCount;
}

//  writes the data member int QRhiBuffer::NativeBuffer::slotCount
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_buffer_set_slot_count(
    QRhiBuffer::NativeBuffer *self,
    int value) {
  self->slotCount = value;
}
