//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiMetalCommandBufferNativeHandles, a struct: what Metal records the
//  drawing of a QRhiCommandBuffer into. Qt declares it in
//  'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in, and gives its
//  objects in 'QRhiCommandBuffer::nativeHandles'. Each data member is read
//  and written by rituals of its own. The dev tooling writes no ritual file
//  for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(metal)

//  QRhiMetalCommandBufferNativeHandles::
//      QRhiMetalCommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiMetalCommandBufferNativeHandles *ritual_cute_rhi_metal_cb_handles_new() {
  return new QRhiMetalCommandBufferNativeHandles();
}

//  QRhiMetalCommandBufferNativeHandles::
//      QRhiMetalCommandBufferNativeHandles(const
//      QRhiMetalCommandBufferNativeHandles &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiMetalCommandBufferNativeHandles *ritual_cute_rhi_metal_cb_handles_copy(
    const QRhiMetalCommandBufferNativeHandles *other) {
  return new QRhiMetalCommandBufferNativeHandles(*other);
}

//  QRhiMetalCommandBufferNativeHandles::
//      ~QRhiMetalCommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_cb_handles_drop(
    QRhiMetalCommandBufferNativeHandles *self) {
  delete self;
}

//  reads the data member MTLCommandBuffer
//      *QRhiMetalCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
MTLCommandBuffer *ritual_cute_rhi_metal_cb_handles_command_buffer(
    const QRhiMetalCommandBufferNativeHandles *self) {
  return self->commandBuffer;
}

//  writes the data member MTLCommandBuffer
//      *QRhiMetalCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_cb_handles_set_command_buffer(
    QRhiMetalCommandBufferNativeHandles *self,
    MTLCommandBuffer *value) {
  self->commandBuffer = value;
}

//  reads the data member MTLRenderCommandEncoder
//      *QRhiMetalCommandBufferNativeHandles::encoder
extern "C" Q_DECL_EXPORT
MTLRenderCommandEncoder *ritual_cute_rhi_metal_cb_handles_encoder(
    const QRhiMetalCommandBufferNativeHandles *self) {
  return self->encoder;
}

//  writes the data member MTLRenderCommandEncoder
//      *QRhiMetalCommandBufferNativeHandles::encoder
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_cb_handles_set_encoder(
    QRhiMetalCommandBufferNativeHandles *self,
    MTLRenderCommandEncoder *value) {
  self->encoder = value;
}

#endif  // QT_CONFIG(metal)
