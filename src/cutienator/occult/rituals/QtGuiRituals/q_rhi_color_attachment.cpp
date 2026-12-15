//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiColorAttachment, one texture or one render buffer a pass draws its
//  colors into, with the layer and the level of it. Qt declares it in
//  'rhi/qrhi.h' and takes its objects in QRhiTextureRenderTargetDescription.
//  The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiColorAttachment::QRhiColorAttachment()
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_cute_rhi_color_attachment_new() {
  return new QRhiColorAttachment();
}

//  QRhiColorAttachment::QRhiColorAttachment(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_cute_rhi_color_attachment_new_of_texture(
    QRhiTexture *texture) {
  return new QRhiColorAttachment(texture);
}

//  QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer *renderBuffer)
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_cute_rhi_color_attachment_new_of_render_buffer(
    QRhiRenderBuffer *renderBuffer) {
  return new QRhiColorAttachment(renderBuffer);
}

//  QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_cute_rhi_color_attachment_copy(
    const QRhiColorAttachment *other) {
  return new QRhiColorAttachment(*other);
}

//  QRhiColorAttachment::~QRhiColorAttachment(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_drop(QRhiColorAttachment *self) {
  delete self;
}

//  QRhiTexture *QRhiColorAttachment::texture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_color_attachment_texture(
    const QRhiColorAttachment *self) {
  return self->texture();
}

//  void QRhiColorAttachment::setTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_texture(
    QRhiColorAttachment *self,
    QRhiTexture *tex) {
  self->setTexture(tex);
}

//  QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_color_attachment_render_buffer(
    const QRhiColorAttachment *self) {
  return self->renderBuffer();
}

//  void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer *rb)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_render_buffer(
    QRhiColorAttachment *self,
    QRhiRenderBuffer *rb) {
  self->setRenderBuffer(rb);
}

//  int QRhiColorAttachment::layer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_color_attachment_layer(const QRhiColorAttachment *self) {
  return self->layer();
}

//  void QRhiColorAttachment::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_layer(
    QRhiColorAttachment *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiColorAttachment::level() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_color_attachment_level(const QRhiColorAttachment *self) {
  return self->level();
}

//  void QRhiColorAttachment::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_level(
    QRhiColorAttachment *self,
    int level) {
  self->setLevel(level);
}

//  QRhiTexture *QRhiColorAttachment::resolveTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_color_attachment_resolve_texture(
    const QRhiColorAttachment *self) {
  return self->resolveTexture();
}

//  void QRhiColorAttachment::setResolveTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_resolve_texture(
    QRhiColorAttachment *self,
    QRhiTexture *tex) {
  self->setResolveTexture(tex);
}

//  int QRhiColorAttachment::resolveLayer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_color_attachment_resolve_layer(
    const QRhiColorAttachment *self) {
  return self->resolveLayer();
}

//  void QRhiColorAttachment::setResolveLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_resolve_layer(
    QRhiColorAttachment *self,
    int layer) {
  self->setResolveLayer(layer);
}

//  int QRhiColorAttachment::resolveLevel() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_color_attachment_resolve_level(
    const QRhiColorAttachment *self) {
  return self->resolveLevel();
}

//  void QRhiColorAttachment::setResolveLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_resolve_level(
    QRhiColorAttachment *self,
    int level) {
  self->setResolveLevel(level);
}

//  int QRhiColorAttachment::multiViewCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_color_attachment_multi_view_count(
    const QRhiColorAttachment *self) {
  return self->multiViewCount();
}

//  void QRhiColorAttachment::setMultiViewCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_color_attachment_set_multi_view_count(
    QRhiColorAttachment *self,
    int count) {
  self->setMultiViewCount(count);
}
