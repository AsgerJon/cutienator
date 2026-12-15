//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiReadbackDescription, which part of which layer and level of a texture
//  is read back. Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiResourceUpdateBatch::readBackTexture'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qrect.h>

//  QRhiReadbackDescription::QRhiReadbackDescription()
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_cute_rhi_readback_description_new() {
  return new QRhiReadbackDescription();
}

//  QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_cute_rhi_readback_description_new_texture(
    QRhiTexture *texture) {
  return new QRhiReadbackDescription(texture);
}

//  QRhiReadbackDescription::QRhiReadbackDescription(const
//      QRhiReadbackDescription &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_cute_rhi_readback_description_copy(
    const QRhiReadbackDescription *other) {
  return new QRhiReadbackDescription(*other);
}

//  QRhiReadbackDescription::~QRhiReadbackDescription(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_description_drop(
    QRhiReadbackDescription *self) {
  delete self;
}

//  QRhiTexture *QRhiReadbackDescription::texture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_readback_description_texture(
    const QRhiReadbackDescription *self) {
  return self->texture();
}

//  void QRhiReadbackDescription::setTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_description_set_texture(
    QRhiReadbackDescription *self,
    QRhiTexture *tex) {
  self->setTexture(tex);
}

//  int QRhiReadbackDescription::layer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_readback_description_layer(
    const QRhiReadbackDescription *self) {
  return self->layer();
}

//  void QRhiReadbackDescription::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_description_set_layer(
    QRhiReadbackDescription *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiReadbackDescription::level() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_readback_description_level(
    const QRhiReadbackDescription *self) {
  return self->level();
}

//  void QRhiReadbackDescription::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_description_set_level(
    QRhiReadbackDescription *self,
    int level) {
  self->setLevel(level);
}

//  QRect QRhiReadbackDescription::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_rhi_readback_description_rect(
    const QRhiReadbackDescription *self) {
  return new QRect(self->rect());
}

//  void QRhiReadbackDescription::setRect(const QRect &rectangle)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_description_set_rect(
    QRhiReadbackDescription *self,
    const QRect *rectangle) {
  self->setRect(*rectangle);
}
