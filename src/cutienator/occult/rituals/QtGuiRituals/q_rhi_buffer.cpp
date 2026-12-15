//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiBuffer, an eldritch class: bytes on the graphics card. Qt
//  declares it in 'rhi/qrhi.h' and hands out its objects by
//  'QRhi::newBuffer'. The dev tooling writes no ritual file for a class
//  of that folder.
#include <QtGui/rhi/qrhi.h>

//  Type QRhiBuffer::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_buffer_type(const QRhiBuffer *self) {
  return static_cast<int>(self->type());
}

//  void QRhiBuffer::setType(Type t)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_buffer_set_type(QRhiBuffer *self, int t) {
  self->setType(static_cast<QRhiBuffer::Type>(t));
}

//  UsageFlags QRhiBuffer::usage() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_buffer_usage(const QRhiBuffer *self) {
  return static_cast<int>(self->usage().toInt());
}

//  void QRhiBuffer::setUsage(UsageFlags u)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_buffer_set_usage(QRhiBuffer *self, int u) {
  self->setUsage(QRhiBuffer::UsageFlags::fromInt(u));
}

//  quint32 QRhiBuffer::size() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_buffer_size(const QRhiBuffer *self) {
  return self->size();
}

//  void QRhiBuffer::setSize(quint32 sz)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_buffer_set_size(QRhiBuffer *self, quint32 sz) {
  self->setSize(sz);
}

//  bool QRhiBuffer::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_buffer_create(QRhiBuffer *self) {
  return self->create();
}

//  char *QRhiBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
extern "C" Q_DECL_EXPORT
char *ritual_cute_rhi_buffer_begin_full_update(QRhiBuffer *self) {
  return self->beginFullDynamicBufferUpdateForCurrentFrame();
}

//  void QRhiBuffer::endFullDynamicBufferUpdateForCurrentFrame()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_buffer_end_full_update(QRhiBuffer *self) {
  self->endFullDynamicBufferUpdateForCurrentFrame();
}

//  void QRhiBuffer::fullDynamicBufferUpdateForCurrentFrame(const void
//      *data, quint32 size)
//  Python has made sure that the memory at 'data' holds 'size' bytes,
//  'size' being more than none, and that the buffer takes that many.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_buffer_full_update(
    QRhiBuffer *self,
    const void *data,
    quint32 size) {
  self->fullDynamicBufferUpdateForCurrentFrame(data, size);
}

//  NativeBuffer QRhiBuffer::nativeBuffer()
//  Qt gives a struct by value; Python gets a copy of its own.
extern "C" Q_DECL_EXPORT
QRhiBuffer::NativeBuffer *ritual_cute_rhi_buffer_native_buffer(
    QRhiBuffer *self) {
  return new QRhiBuffer::NativeBuffer(self->nativeBuffer());
}
