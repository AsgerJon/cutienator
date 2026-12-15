//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureRenderTarget, an eldritch class: a render target made of
//  textures and render buffers, so that a pass draws into a texture. Qt
//  declares it in 'rhi/qrhi.h' and makes its objects in
//  'QRhi::newTextureRenderTarget'. The dev tooling writes no ritual file for
//  a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiTextureRenderTargetDescription QRhiTextureRenderTarget::description()
//      const
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *
ritual_cute_rhi_texture_target_description(
    const QRhiTextureRenderTarget *self) {
  return new QRhiTextureRenderTargetDescription(self->description());
}

//  void QRhiTextureRenderTarget::setDescription(const
//      QRhiTextureRenderTargetDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_target_set_description(
    QRhiTextureRenderTarget *self,
    const QRhiTextureRenderTargetDescription *desc) {
  self->setDescription(*desc);
}

//  Flags QRhiTextureRenderTarget::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_target_flags(
    const QRhiTextureRenderTarget *self) {
  return self->flags().toInt();
}

//  void QRhiTextureRenderTarget::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_target_set_flags(
    QRhiTextureRenderTarget *self,
    int f) {
  self->setFlags(QRhiTextureRenderTarget::Flags::fromInt(f));
}

//  QRhiRenderPassDescriptor
//      *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_texture_target_new_render_pass(
    QRhiTextureRenderTarget *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  bool QRhiTextureRenderTarget::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_texture_target_create(QRhiTextureRenderTarget *self) {
  return self->create();
}
