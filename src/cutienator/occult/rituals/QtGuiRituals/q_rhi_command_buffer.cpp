//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiCommandBuffer, an eldritch class. Qt declares it in
//  'rhi/qrhi.h' and hands out its objects through public functions, as
//  'QRhiWidget::render(QRhiCommandBuffer *cb)'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qcolor.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  void QRhiCommandBuffer::resourceUpdate(QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_resource_update(
    QRhiCommandBuffer *self,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->resourceUpdate(resourceUpdates);
}

//  void QRhiCommandBuffer::beginPass(QRhiRenderTarget *rt, const QColor
//      &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_begin_pass(
    QRhiCommandBuffer *self,
    QRhiRenderTarget *rt,
    const QColor *colorClearValue,
    const QRhiDepthStencilClearValue *depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginPass(
      rt,
      *colorClearValue,
      *depthStencilClearValue,
      resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags::fromInt(flags));
}

//  void QRhiCommandBuffer::endPass(QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_end_pass(
    QRhiCommandBuffer *self,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endPass(resourceUpdates);
}

//  void QRhiCommandBuffer::setBlendConstants(const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_blend_constants(
    QRhiCommandBuffer *self,
    const QColor *c) {
  self->setBlendConstants(*c);
}

//  void QRhiCommandBuffer::setStencilRef(quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_stencil_ref(
    QRhiCommandBuffer *self,
    quint32 refValue) {
  self->setStencilRef(refValue);
}

//  void QRhiCommandBuffer::setShadingRate(const QSize &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_shading_rate(
    QRhiCommandBuffer *self,
    const QSize *coarsePixelSize) {
  self->setShadingRate(*coarsePixelSize);
}

//  void QRhiCommandBuffer::draw(quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_draw(
    QRhiCommandBuffer *self,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->draw(vertexCount, instanceCount, firstVertex, firstInstance);
}

//  void QRhiCommandBuffer::drawIndexed(quint32 indexCount, quint32
//      instanceCount, quint32 firstIndex, qint32 vertexOffset, quint32
//      firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_draw_indexed(
    QRhiCommandBuffer *self,
    quint32 indexCount,
    quint32 instanceCount,
    quint32 firstIndex,
    qint32 vertexOffset,
    quint32 firstInstance) {
  self->drawIndexed(
      indexCount, instanceCount, firstIndex, vertexOffset, firstInstance);
}

//  void QRhiCommandBuffer::debugMarkBegin(const QByteArray &name)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_debug_mark_begin(
    QRhiCommandBuffer *self,
    const QByteArray *name) {
  self->debugMarkBegin(*name);
}

//  void QRhiCommandBuffer::debugMarkEnd()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_debug_mark_end(
    QRhiCommandBuffer *self) {
  self->debugMarkEnd();
}

//  void QRhiCommandBuffer::debugMarkMsg(const QByteArray &msg)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_debug_mark_msg(
    QRhiCommandBuffer *self,
    const QByteArray *msg) {
  self->debugMarkMsg(*msg);
}

//  void QRhiCommandBuffer::beginComputePass(QRhiResourceUpdateBatch
//      *resourceUpdates, BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_begin_compute_pass(
    QRhiCommandBuffer *self,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginComputePass(
      resourceUpdates, QRhiCommandBuffer::BeginPassFlags::fromInt(flags));
}

//  void QRhiCommandBuffer::endComputePass(QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_end_compute_pass(
    QRhiCommandBuffer *self,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endComputePass(resourceUpdates);
}

//  void QRhiCommandBuffer::dispatch(int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_dispatch(
    QRhiCommandBuffer *self,
    int x,
    int y,
    int z) {
  self->dispatch(x, y, z);
}

//  void QRhiCommandBuffer::beginExternal()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_begin_external(
    QRhiCommandBuffer *self) {
  self->beginExternal();
}

//  void QRhiCommandBuffer::endExternal()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_end_external(QRhiCommandBuffer *self) {
  self->endExternal();
}

//  double QRhiCommandBuffer::lastCompletedGpuTime()
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_command_buffer_last_completed_gpu_time(
    QRhiCommandBuffer *self) {
  return self->lastCompletedGpuTime();
}
