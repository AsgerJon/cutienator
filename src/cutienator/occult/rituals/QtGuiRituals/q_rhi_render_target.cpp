//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiRenderTarget, an eldritch class. Qt declares it in 'rhi/qrhi.h'
//  and hands out its objects through public functions, as
//  'QRhiWidget::renderTarget()'. The dev tooling writes no ritual file
//  for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qsize.h>

//  QSize QRhiRenderTarget::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_render_target_pixel_size(
    const QRhiRenderTarget *self) {
  return new QSize(self->pixelSize());
}

//  float QRhiRenderTarget::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_render_target_device_pixel_ratio(
    const QRhiRenderTarget *self) {
  return static_cast<double>(self->devicePixelRatio());
}

//  int QRhiRenderTarget::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_render_target_sample_count(
    const QRhiRenderTarget *self) {
  return self->sampleCount();
}

//  QRhiRenderPassDescriptor *QRhiRenderTarget::renderPassDescriptor()
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_render_target_render_pass(
    const QRhiRenderTarget *self) {
  return self->renderPassDescriptor();
}

//  void QRhiRenderTarget::setRenderPassDescriptor(
//      QRhiRenderPassDescriptor *desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_render_target_set_render_pass(
    QRhiRenderTarget *self,
    QRhiRenderPassDescriptor *desc) {
  self->setRenderPassDescriptor(desc);
}
