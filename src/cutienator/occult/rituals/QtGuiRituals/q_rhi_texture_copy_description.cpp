//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureCopyDescription, which part of which layer and level of one
//  texture is copied to where in another. Qt declares it in 'rhi/qrhi.h' and
//  takes its objects in 'QRhiResourceUpdateBatch::copyTexture'. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>

//  QRhiTextureCopyDescription::QRhiTextureCopyDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureCopyDescription *ritual_cute_rhi_copy_description_new() {
  return new QRhiTextureCopyDescription();
}

//  QRhiTextureCopyDescription::QRhiTextureCopyDescription(const
//      QRhiTextureCopyDescription &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTextureCopyDescription *ritual_cute_rhi_copy_description_copy(
    const QRhiTextureCopyDescription *other) {
  return new QRhiTextureCopyDescription(*other);
}

//  QRhiTextureCopyDescription::~QRhiTextureCopyDescription(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_drop(
    QRhiTextureCopyDescription *self) {
  delete self;
}

//  QSize QRhiTextureCopyDescription::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_copy_description_pixel_size(
    const QRhiTextureCopyDescription *self) {
  return new QSize(self->pixelSize());
}

//  void QRhiTextureCopyDescription::setPixelSize(const QSize &sz)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_pixel_size(
    QRhiTextureCopyDescription *self,
    const QSize *sz) {
  self->setPixelSize(*sz);
}

//  int QRhiTextureCopyDescription::sourceLayer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_copy_description_source_layer(
    const QRhiTextureCopyDescription *self) {
  return self->sourceLayer();
}

//  void QRhiTextureCopyDescription::setSourceLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_source_layer(
    QRhiTextureCopyDescription *self,
    int layer) {
  self->setSourceLayer(layer);
}

//  int QRhiTextureCopyDescription::sourceLevel() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_copy_description_source_level(
    const QRhiTextureCopyDescription *self) {
  return self->sourceLevel();
}

//  void QRhiTextureCopyDescription::setSourceLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_source_level(
    QRhiTextureCopyDescription *self,
    int level) {
  self->setSourceLevel(level);
}

//  QPoint QRhiTextureCopyDescription::sourceTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_rhi_copy_description_source_top_left(
    const QRhiTextureCopyDescription *self) {
  return new QPoint(self->sourceTopLeft());
}

//  void QRhiTextureCopyDescription::setSourceTopLeft(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_source_top_left(
    QRhiTextureCopyDescription *self,
    const QPoint *p) {
  self->setSourceTopLeft(*p);
}

//  int QRhiTextureCopyDescription::destinationLayer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_copy_description_destination_layer(
    const QRhiTextureCopyDescription *self) {
  return self->destinationLayer();
}

//  void QRhiTextureCopyDescription::setDestinationLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_destination_layer(
    QRhiTextureCopyDescription *self,
    int layer) {
  self->setDestinationLayer(layer);
}

//  int QRhiTextureCopyDescription::destinationLevel() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_copy_description_destination_level(
    const QRhiTextureCopyDescription *self) {
  return self->destinationLevel();
}

//  void QRhiTextureCopyDescription::setDestinationLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_destination_level(
    QRhiTextureCopyDescription *self,
    int level) {
  self->setDestinationLevel(level);
}

//  QPoint QRhiTextureCopyDescription::destinationTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_rhi_copy_description_destination_top_left(
    const QRhiTextureCopyDescription *self) {
  return new QPoint(self->destinationTopLeft());
}

//  void QRhiTextureCopyDescription::setDestinationTopLeft(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_copy_description_set_destination_top_left(
    QRhiTextureCopyDescription *self,
    const QPoint *p) {
  self->setDestinationTopLeft(*p);
}
