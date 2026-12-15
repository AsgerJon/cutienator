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

//  void QRhiCommandBuffer::setVertexInput(int startBinding, int
//      bindingCount, const VertexInput *bindings, QRhiBuffer *indexBuf,
//      quint32 indexOffset, IndexFormat indexFormat)
//  A VertexInput is a std::pair of a buffer and an offset. Python hands
//  the buffers and the offsets in two arrays of 'bindingCount' each,
//  which are paired up here. Qt reads the pairs before it returns.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_vertex_input(
    QRhiCommandBuffer *self,
    int startBinding,
    int bindingCount,
    QRhiBuffer *const *buffers,
    const quint32 *offsets,
    QRhiBuffer *indexBuf,
    quint32 indexOffset,
    int indexFormat) {
  QVarLengthArray<QRhiCommandBuffer::VertexInput, 8> bindings;
  bindings.reserve(bindingCount);
  for (int i = 0; i < bindingCount; ++i)
    bindings.append(QRhiCommandBuffer::VertexInput(buffers[i], offsets[i]));
  self->setVertexInput(
      startBinding, bindingCount, bindings.constData(), indexBuf,
      indexOffset, static_cast<QRhiCommandBuffer::IndexFormat>(indexFormat));
}

//  void QRhiCommandBuffer::setViewport(const QRhiViewport &viewport)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_viewport(
    QRhiCommandBuffer *self,
    const QRhiViewport *viewport) {
  self->setViewport(*viewport);
}

//  void QRhiCommandBuffer::setScissor(const QRhiScissor &scissor)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_scissor(
    QRhiCommandBuffer *self,
    const QRhiScissor *scissor) {
  self->setScissor(*scissor);
}

//  void QRhiCommandBuffer::drawIndirect(QRhiBuffer *indirectBuffer,
//      quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_draw_indirect(
    QRhiCommandBuffer *self,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->drawIndirect(
      indirectBuffer, indirectBufferOffset, drawCount, stride);
}

//  void QRhiCommandBuffer::drawIndexedIndirect(QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_draw_indexed_indirect(
    QRhiCommandBuffer *self,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->drawIndexedIndirect(
      indirectBuffer, indirectBufferOffset, drawCount, stride);
}

//  void QRhiCommandBuffer::setGraphicsPipeline(QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_graphics_pipeline(
    QRhiCommandBuffer *self,
    QRhiGraphicsPipeline *ps) {
  self->setGraphicsPipeline(ps);
}

//  void QRhiCommandBuffer::setShaderResources(QRhiShaderResourceBindings
//      *srb, int dynamicOffsetCount, const DynamicOffset *dynamicOffsets)
//  A DynamicOffset is a std::pair of a binding and an offset. Python
//  hands the bindings and the offsets in two arrays of
//  'dynamicOffsetCount' each, which are paired up here. Qt reads the
//  pairs before it returns.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_shader_resources(
    QRhiCommandBuffer *self,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const int *bindings,
    const quint32 *offsets) {
  QVarLengthArray<QRhiCommandBuffer::DynamicOffset, 8> pairs;
  pairs.reserve(dynamicOffsetCount);
  for (int i = 0; i < dynamicOffsetCount; ++i)
    pairs.append(QRhiCommandBuffer::DynamicOffset(bindings[i], offsets[i]));
  self->setShaderResources(
      srb, dynamicOffsetCount,
      dynamicOffsetCount ? pairs.constData() : nullptr);
}

//  void QRhiCommandBuffer::setComputePipeline(QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_command_buffer_set_compute_pipeline(
    QRhiCommandBuffer *self,
    QRhiComputePipeline *ps) {
  self->setComputePipeline(ps);
}

//  const QRhiNativeHandles *QRhiCommandBuffer::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_cute_rhi_command_buffer_native_handles(
    QRhiCommandBuffer *self) {
  return self->nativeHandles();
}
