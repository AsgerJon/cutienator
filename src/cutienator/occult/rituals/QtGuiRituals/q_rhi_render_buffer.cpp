//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiRenderBuffer, an eldritch class: what a pass draws its depth and
//  stencil into, or its colors with several samples a point, and no shader
//  reads. Qt declares it in 'rhi/qrhi.h' and hands out its objects through
//  public functions, as 'QRhiWidget::depthStencilBuffer()'. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qsize.h>

//  Type QRhiRenderBuffer::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_render_buffer_type(const QRhiRenderBuffer *self) {
  return static_cast<int>(self->type());
}

//  void QRhiRenderBuffer::setType(Type t)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_render_buffer_set_type(QRhiRenderBuffer *self, int t) {
  self->setType(static_cast<QRhiRenderBuffer::Type>(t));
}

//  QSize QRhiRenderBuffer::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_render_buffer_pixel_size(
    const QRhiRenderBuffer *self) {
  return new QSize(self->pixelSize());
}

//  void QRhiRenderBuffer::setPixelSize(const QSize &sz)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_render_buffer_set_pixel_size(
    QRhiRenderBuffer *self,
    const QSize *sz) {
  self->setPixelSize(*sz);
}

//  int QRhiRenderBuffer::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_render_buffer_sample_count(
    const QRhiRenderBuffer *self) {
  return self->sampleCount();
}

//  void QRhiRenderBuffer::setSampleCount(int s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_render_buffer_set_sample_count(
    QRhiRenderBuffer *self,
    int s) {
  self->setSampleCount(s);
}

//  Flags QRhiRenderBuffer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_render_buffer_flags(const QRhiRenderBuffer *self) {
  return self->flags().toInt();
}

//  void QRhiRenderBuffer::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_render_buffer_set_flags(QRhiRenderBuffer *self, int f) {
  self->setFlags(QRhiRenderBuffer::Flags::fromInt(f));
}

//  bool QRhiRenderBuffer::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_render_buffer_create(QRhiRenderBuffer *self) {
  return self->create();
}

//  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_render_buffer_create_from(
    QRhiRenderBuffer *self,
    const QRhiRenderBuffer::NativeRenderBuffer *src) {
  return self->createFrom(*src);
}

//  QRhiTexture::Format QRhiRenderBuffer::backingFormat() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_render_buffer_backing_format(
    const QRhiRenderBuffer *self) {
  return static_cast<int>(self->backingFormat());
}
