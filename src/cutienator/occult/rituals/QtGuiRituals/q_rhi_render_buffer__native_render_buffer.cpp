//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiRenderBuffer::NativeRenderBuffer, a struct Qt writes inside
//  QRhiRenderBuffer: what a render buffer another library made is to the
//  graphics API, as a number that API knows it by. Qt declares it in
//  'rhi/qrhi.h' and takes its objects in 'QRhiRenderBuffer::createFrom'. It
//  has one data member alone, read and written by rituals of its own. The
//  dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(), which the
//      compiler writes; made with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::NativeRenderBuffer *
ritual_cute_rhi_native_render_buffer_new() {
  return new QRhiRenderBuffer::NativeRenderBuffer();
}

//  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
//      QRhiRenderBuffer::NativeRenderBuffer &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::NativeRenderBuffer *
ritual_cute_rhi_native_render_buffer_copy(
    const QRhiRenderBuffer::NativeRenderBuffer *other) {
  return new QRhiRenderBuffer::NativeRenderBuffer(*other);
}

//  QRhiRenderBuffer::NativeRenderBuffer::~NativeRenderBuffer(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_render_buffer_drop(
    QRhiRenderBuffer::NativeRenderBuffer *self) {
  delete self;
}

//  reads the data member quint64
//      QRhiRenderBuffer::NativeRenderBuffer::object
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_native_render_buffer_object(
    const QRhiRenderBuffer::NativeRenderBuffer *self) {
  return self->object;
}

//  writes the data member quint64
//      QRhiRenderBuffer::NativeRenderBuffer::object
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_render_buffer_set_object(
    QRhiRenderBuffer::NativeRenderBuffer *self,
    quint64 value) {
  self->object = value;
}
