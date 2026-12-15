//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformBackingStore, an eldritch class: what Qt's platform has behind a
//  QBackingStore. Qt declares it in 'qpa/qplatformbackingstore.h' and hands
//  out its objects through its public 'QBackingStore::handle()'.
//  'surfaceAboutToBeDestroyed' has none: Qt declares it and writes it
//  nowhere. The dev tooling writes no ritual file for a class of that
//  folder.
#include <QtGui/qpa/qplatformbackingstore.h>
#include <QtGui/qpa/qplatformgraphicsbuffer.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtGui/qbackingstore.h>
#include <QtGui/qimage.h>
#include <QtGui/qpaintdevice.h>
#include <QtGui/qregion.h>
#include <QtGui/qwindow.h>
#include <QtGui/rhi/qrhi.h>

//  QWindow *QPlatformBackingStore::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_platform_backing_store_window(
    const QPlatformBackingStore *self) {
  return self->window();
}

//  QBackingStore *QPlatformBackingStore::backingStore() const
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_cute_platform_backing_store_backing_store(
    const QPlatformBackingStore *self) {
  return self->backingStore();
}

//  QPaintDevice *QPlatformBackingStore::paintDevice()
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_cute_platform_backing_store_paint_device(
    QPlatformBackingStore *self) {
  return self->paintDevice();
}

//  void QPlatformBackingStore::flush(QWindow *window, const QRegion &region,
//      const QPoint &offset)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_flush(
    QPlatformBackingStore *self,
    QWindow *window,
    const QRegion *region,
    const QPoint *offset) {
  self->flush(window, *region, *offset);
}

//  QPlatformBackingStore::FlushResult
//      QPlatformBackingStore::rhiFlush(QWindow *window, qreal
//      sourceDevicePixelRatio, const QRegion &region, const QPoint &offset,
//      QPlatformTextureList *textures, bool translucentBackground, qreal
//      sourceTransformFactor)
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_backing_store_rhi_flush(
    QPlatformBackingStore *self,
    QWindow *window,
    double sourceDevicePixelRatio,
    const QRegion *region,
    const QPoint *offset,
    QPlatformTextureList *textures,
    bool translucentBackground,
    double sourceTransformFactor) {
  return static_cast<int>(self->rhiFlush(
      window, sourceDevicePixelRatio, *region, *offset, textures,
      translucentBackground, sourceTransformFactor));
}

//  QImage QPlatformBackingStore::toImage() const
//  What Qt gives may read the memory the window is painted in, which the
//  next resize removes: the copy has pixels of its own.
extern "C" Q_DECL_EXPORT
QImage *ritual_cute_platform_backing_store_to_image(
    const QPlatformBackingStore *self) {
  return new QImage(self->toImage().copy());
}

//  QRhiTexture *QPlatformBackingStore::toTexture(QRhiResourceUpdateBatch
//      *resourceUpdates, const QRegion &dirtyRegion, TextureFlags *flags)
//      const
//  The number of the flags is left in 'flags', which Python made for it.
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_platform_backing_store_to_texture(
    const QPlatformBackingStore *self,
    QRhiResourceUpdateBatch *resourceUpdates,
    const QRegion *dirtyRegion,
    int *flags) {
  QPlatformBackingStore::TextureFlags told;
  QRhiTexture *texture = self->toTexture(
      resourceUpdates, *dirtyRegion, &told);
  *flags = static_cast<int>(told.toInt());
  return texture;
}

//  QPlatformGraphicsBuffer *QPlatformBackingStore::graphicsBuffer() const
extern "C" Q_DECL_EXPORT
QPlatformGraphicsBuffer *ritual_cute_platform_backing_store_graphics_buffer(
    const QPlatformBackingStore *self) {
  return self->graphicsBuffer();
}

//  void QPlatformBackingStore::resize(const QSize &size, const QRegion
//      &staticContents)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_resize(
    QPlatformBackingStore *self,
    const QSize *size,
    const QRegion *staticContents) {
  self->resize(*size, *staticContents);
}

//  bool QPlatformBackingStore::scroll(const QRegion &area, int dx, int dy)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_backing_store_scroll(
    QPlatformBackingStore *self,
    const QRegion *area,
    int dx,
    int dy) {
  return self->scroll(*area, dx, dy);
}

//  void QPlatformBackingStore::beginPaint(const QRegion &region)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_begin_paint(
    QPlatformBackingStore *self,
    const QRegion *region) {
  self->beginPaint(*region);
}

//  void QPlatformBackingStore::endPaint()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_end_paint(
    QPlatformBackingStore *self) {
  self->endPaint();
}

//  void QPlatformBackingStore::createRhi(QWindow *window,
//      QPlatformBackingStoreRhiConfig config)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_create_rhi(
    QPlatformBackingStore *self,
    QWindow *window,
    const QPlatformBackingStoreRhiConfig *config) {
  self->createRhi(window, *config);
}

//  QRhi *QPlatformBackingStore::rhi(QWindow *window) const
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_platform_backing_store_rhi(
    const QPlatformBackingStore *self,
    QWindow *window) {
  return self->rhi(window);
}

//  void QPlatformBackingStore::graphicsDeviceReportedLost(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_backing_store_graphics_device_reported_lost(
    QPlatformBackingStore *self,
    QWindow *window) {
  self->graphicsDeviceReportedLost(window);
}
