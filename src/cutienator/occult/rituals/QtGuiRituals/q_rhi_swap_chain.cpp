//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiSwapChain, an eldritch class: the pictures a window shows one after
//  another, of which one is drawn while another is shown. Qt declares it in
//  'rhi/qrhi.h', makes its objects in 'QRhi::newSwapChain' and hands out
//  those of its own in 'QQuickWindow::swapChain'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qwindow.h>
#include <QtCore/qsize.h>

//  QWindow *QRhiSwapChain::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_rhi_swap_chain_window(const QRhiSwapChain *self) {
  return self->window();
}

//  void QRhiSwapChain::setWindow(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_window(
    QRhiSwapChain *self,
    QWindow *window) {
  self->setWindow(window);
}

//  QRhiSwapChainProxyData QRhiSwapChain::proxyData() const
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_cute_rhi_swap_chain_proxy_data(
    const QRhiSwapChain *self) {
  return new QRhiSwapChainProxyData(self->proxyData());
}

//  void QRhiSwapChain::setProxyData(const QRhiSwapChainProxyData &d)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_proxy_data(
    QRhiSwapChain *self,
    const QRhiSwapChainProxyData *d) {
  self->setProxyData(*d);
}

//  Flags QRhiSwapChain::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_swap_chain_flags(const QRhiSwapChain *self) {
  return self->flags().toInt();
}

//  void QRhiSwapChain::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_flags(QRhiSwapChain *self, int f) {
  self->setFlags(QRhiSwapChain::Flags::fromInt(f));
}

//  Format QRhiSwapChain::format() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_swap_chain_format(const QRhiSwapChain *self) {
  return static_cast<int>(self->format());
}

//  void QRhiSwapChain::setFormat(Format f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_format(QRhiSwapChain *self, int f) {
  self->setFormat(static_cast<QRhiSwapChain::Format>(f));
}

//  QRhiRenderBuffer *QRhiSwapChain::depthStencil() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_swap_chain_depth_stencil(
    const QRhiSwapChain *self) {
  return self->depthStencil();
}

//  void QRhiSwapChain::setDepthStencil(QRhiRenderBuffer *ds)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_depth_stencil(
    QRhiSwapChain *self,
    QRhiRenderBuffer *ds) {
  self->setDepthStencil(ds);
}

//  int QRhiSwapChain::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_swap_chain_sample_count(const QRhiSwapChain *self) {
  return self->sampleCount();
}

//  void QRhiSwapChain::setSampleCount(int samples)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_sample_count(
    QRhiSwapChain *self,
    int samples) {
  self->setSampleCount(samples);
}

//  QRhiRenderPassDescriptor *QRhiSwapChain::renderPassDescriptor() const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_swap_chain_render_pass_descriptor(
    const QRhiSwapChain *self) {
  return self->renderPassDescriptor();
}

//  void QRhiSwapChain::setRenderPassDescriptor(QRhiRenderPassDescriptor
//      *desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_render_pass_descriptor(
    QRhiSwapChain *self,
    QRhiRenderPassDescriptor *desc) {
  self->setRenderPassDescriptor(desc);
}

//  QRhiShadingRateMap *QRhiSwapChain::shadingRateMap() const
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_cute_rhi_swap_chain_shading_rate_map(
    const QRhiSwapChain *self) {
  return self->shadingRateMap();
}

//  void QRhiSwapChain::setShadingRateMap(QRhiShadingRateMap *map)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_swap_chain_set_shading_rate_map(
    QRhiSwapChain *self,
    QRhiShadingRateMap *map) {
  self->setShadingRateMap(map);
}

//  QSize QRhiSwapChain::currentPixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_swap_chain_current_pixel_size(
    const QRhiSwapChain *self) {
  return new QSize(self->currentPixelSize());
}

//  QSize QRhiSwapChain::surfacePixelSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_swap_chain_surface_pixel_size(QRhiSwapChain *self) {
  return new QSize(self->surfacePixelSize());
}

//  bool QRhiSwapChain::isFormatSupported(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_swap_chain_is_format_supported(
    QRhiSwapChain *self,
    int f) {
  return self->isFormatSupported(static_cast<QRhiSwapChain::Format>(f));
}

//  QRhiCommandBuffer *QRhiSwapChain::currentFrameCommandBuffer()
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_cute_rhi_swap_chain_command_buffer(
    QRhiSwapChain *self) {
  return self->currentFrameCommandBuffer();
}

//  QRhiRenderTarget *QRhiSwapChain::currentFrameRenderTarget()
//  What it gives is a QRhiSwapChainRenderTarget, as Qt documents it; Python
//  makes the cute object of that class.
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_rhi_swap_chain_render_target(
    QRhiSwapChain *self) {
  return self->currentFrameRenderTarget();
}

//  QRhiRenderTarget
//      *QRhiSwapChain::currentFrameRenderTarget(StereoTargetBuffer
//      targetBuffer)
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_rhi_swap_chain_render_target_of_buffer(
    QRhiSwapChain *self,
    int targetBuffer) {
  return self->currentFrameRenderTarget(
      static_cast<QRhiSwapChain::StereoTargetBuffer>(targetBuffer));
}

//  QRhiRenderPassDescriptor
//      *QRhiSwapChain::newCompatibleRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_swap_chain_new_render_pass(
    QRhiSwapChain *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  bool QRhiSwapChain::createOrResize()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_swap_chain_create_or_resize(QRhiSwapChain *self) {
  return self->createOrResize();
}

//  QRhiSwapChainHdrInfo QRhiSwapChain::hdrInfo()
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_cute_rhi_swap_chain_hdr_info(
    QRhiSwapChain *self) {
  return new QRhiSwapChainHdrInfo(self->hdrInfo());
}
