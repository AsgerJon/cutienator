//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformGraphicsBuffer, an eldritch class: the memory the picture of a
//  window is painted in. Qt declares it in 'qpa/qplatformgraphicsbuffer.h'
//  and hands out its objects through
//  'QPlatformBackingStore::graphicsBuffer()'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/qpa/qplatformgraphicsbuffer.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtGui/qpixelformat.h>

//  const QMetaObject *QPlatformGraphicsBuffer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_platform_graphics_buffer_meta_object(
    const QPlatformGraphicsBuffer *self) {
  return self->metaObject();
}

//  static QString QPlatformGraphicsBuffer::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_graphics_buffer_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformGraphicsBuffer::tr(s, c, n));
}

//  AccessTypes QPlatformGraphicsBuffer::isLocked() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_graphics_buffer_is_locked(
    const QPlatformGraphicsBuffer *self) {
  return static_cast<int>(self->isLocked().toInt());
}

//  bool QPlatformGraphicsBuffer::lock(AccessTypes access, const QRect &rect)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_graphics_buffer_lock(
    QPlatformGraphicsBuffer *self,
    int access,
    const QRect *rect) {
  return self->lock(
      QPlatformGraphicsBuffer::AccessTypes::fromInt(access), *rect);
}

//  void QPlatformGraphicsBuffer::unlock()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_graphics_buffer_unlock(
    QPlatformGraphicsBuffer *self) {
  self->unlock();
}

//  bool QPlatformGraphicsBuffer::bindToTexture(const QRect &rect) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_graphics_buffer_bind_to_texture(
    const QPlatformGraphicsBuffer *self,
    const QRect *rect) {
  return self->bindToTexture(*rect);
}

//  uchar *QPlatformGraphicsBuffer::data()
extern "C" Q_DECL_EXPORT
uchar *ritual_cute_platform_graphics_buffer_data(
    QPlatformGraphicsBuffer *self) {
  return self->data();
}

//  int QPlatformGraphicsBuffer::bytesPerLine() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_graphics_buffer_bytes_per_line(
    const QPlatformGraphicsBuffer *self) {
  return self->bytesPerLine();
}

//  int QPlatformGraphicsBuffer::byteCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_graphics_buffer_byte_count(
    const QPlatformGraphicsBuffer *self) {
  return self->byteCount();
}

//  Origin QPlatformGraphicsBuffer::origin() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_graphics_buffer_origin(
    const QPlatformGraphicsBuffer *self) {
  return static_cast<int>(self->origin());
}

//  QSize QPlatformGraphicsBuffer::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_graphics_buffer_size(
    const QPlatformGraphicsBuffer *self) {
  return new QSize(self->size());
}

//  QPixelFormat QPlatformGraphicsBuffer::format() const
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_platform_graphics_buffer_format(
    const QPlatformGraphicsBuffer *self) {
  return new QPixelFormat(self->format());
}

//  void QPlatformGraphicsBuffer::unlocked(AccessTypes previousAccessTypes)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_graphics_buffer_unlocked(
    QPlatformGraphicsBuffer *self,
    int previousAccessTypes) {
  self->unlocked(QPlatformGraphicsBuffer::AccessTypes::fromInt(
      previousAccessTypes));
}
