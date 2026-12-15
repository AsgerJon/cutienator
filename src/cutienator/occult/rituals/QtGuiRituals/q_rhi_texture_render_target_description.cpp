//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureRenderTargetDescription, all a pass draws into: the color
//  attachments, and where the depth and the stencil go. Qt declares it in
//  'rhi/qrhi.h', takes its objects in 'QRhi::newTextureRenderTarget' and
//  'QRhiTextureRenderTarget::setDescription' and gives them in
//  'QRhiTextureRenderTarget::description'. The dev tooling writes no ritual
//  file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qvarlengtharray.h>

//  QRhiTextureRenderTargetDescription::
//      QRhiTextureRenderTargetDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *
ritual_cute_rhi_target_description_new() {
  return new QRhiTextureRenderTargetDescription();
}

//  QRhiTextureRenderTargetDescription::
//      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
//      &colorAttachment)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *
ritual_cute_rhi_target_description_new_of_color(
    const QRhiColorAttachment *colorAttachment) {
  return new QRhiTextureRenderTargetDescription(*colorAttachment);
}

//  QRhiTextureRenderTargetDescription::
//      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
//      &colorAttachment, QRhiRenderBuffer *depthStencilBuffer)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *
ritual_cute_rhi_target_description_new_of_color_and_buffer(
    const QRhiColorAttachment *colorAttachment,
    QRhiRenderBuffer *depthStencilBuffer) {
  return new QRhiTextureRenderTargetDescription(
      *colorAttachment, depthStencilBuffer);
}

//  QRhiTextureRenderTargetDescription::
//      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
//      &colorAttachment, QRhiTexture *depthTexture)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *
ritual_cute_rhi_target_description_new_of_color_and_texture(
    const QRhiColorAttachment *colorAttachment,
    QRhiTexture *depthTexture) {
  return new QRhiTextureRenderTargetDescription(
      *colorAttachment, depthTexture);
}

//  QRhiTextureRenderTargetDescription::
//      QRhiTextureRenderTargetDescription(const
//      QRhiTextureRenderTargetDescription &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_cute_rhi_target_description_copy(
    const QRhiTextureRenderTargetDescription *other) {
  return new QRhiTextureRenderTargetDescription(*other);
}

//  QRhiTextureRenderTargetDescription::
//      ~QRhiTextureRenderTargetDescription(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_drop(
    QRhiTextureRenderTargetDescription *self) {
  delete self;
}

//  template<typename InputIterator> void
//      QRhiTextureRenderTargetDescription::setColorAttachments(InputIterator
//      first, InputIterator last)
//  Python hands the addresses of 'count' attachments in an array; a copy of
//  each goes into the description. Qt's form taking a list in braces does
//  the same.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_color_attachments(
    QRhiTextureRenderTargetDescription *self,
    const QRhiColorAttachment *const *list,
    int count) {
  QVarLengthArray<QRhiColorAttachment, 8> attachments;
  attachments.reserve(count);
  for (int i = 0; i < count; ++i)
    attachments.append(*list[i]);
  self->setColorAttachments(attachments.cbegin(), attachments.cend());
}

//  const QRhiColorAttachment
//      *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype
//      index) const
//  Gives a copy, which Python owns: Qt's pointer is into the description,
//  and is good only until its attachments change. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_cute_rhi_target_description_color_attachment_at(
    const QRhiTextureRenderTargetDescription *self,
    qsizetype index) {
  return new QRhiColorAttachment(*self->colorAttachmentAt(index));
}

//  qsizetype QRhiTextureRenderTargetDescription::colorAttachmentCount()
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_target_description_color_attachment_count(
    const QRhiTextureRenderTargetDescription *self) {
  return self->colorAttachmentCount();
}

//  QRhiRenderBuffer
//      *QRhiTextureRenderTargetDescription::depthStencilBuffer() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_target_description_depth_stencil_buffer(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthStencilBuffer();
}

//  void QRhiTextureRenderTargetDescription::
//      setDepthStencilBuffer(QRhiRenderBuffer *renderBuffer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_depth_stencil_buffer(
    QRhiTextureRenderTargetDescription *self,
    QRhiRenderBuffer *renderBuffer) {
  self->setDepthStencilBuffer(renderBuffer);
}

//  QRhiTexture *QRhiTextureRenderTargetDescription::depthTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_target_description_depth_texture(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthTexture();
}

//  void QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
//      *texture)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_depth_texture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *texture) {
  self->setDepthTexture(texture);
}

//  int QRhiTextureRenderTargetDescription::depthLayer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_description_depth_layer(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthLayer();
}

//  void QRhiTextureRenderTargetDescription::setDepthLayer(int depthLayer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_depth_layer(
    QRhiTextureRenderTargetDescription *self,
    int depthLayer) {
  self->setDepthLayer(depthLayer);
}

//  QRhiTexture *QRhiTextureRenderTargetDescription::depthResolveTexture()
//      const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_target_description_depth_resolve_texture(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthResolveTexture();
}

//  void QRhiTextureRenderTargetDescription::
//      setDepthResolveTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_depth_resolve_texture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *tex) {
  self->setDepthResolveTexture(tex);
}

//  QRhiShadingRateMap *QRhiTextureRenderTargetDescription::shadingRateMap()
//      const
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_cute_rhi_target_description_shading_rate_map(
    const QRhiTextureRenderTargetDescription *self) {
  return self->shadingRateMap();
}

//  void QRhiTextureRenderTargetDescription::
//      setShadingRateMap(QRhiShadingRateMap *map)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_description_set_shading_rate_map(
    QRhiTextureRenderTargetDescription *self,
    QRhiShadingRateMap *map) {
  self->setShadingRateMap(map);
}
