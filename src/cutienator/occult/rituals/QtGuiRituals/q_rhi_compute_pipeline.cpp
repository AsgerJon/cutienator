//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiComputePipeline, an eldritch class: a shader that calculates and
//  draws nothing, with what it reads and writes. Qt declares it in
//  'rhi/qrhi.h', makes its objects in 'QRhi::newComputePipeline' and takes
//  them in 'QRhiCommandBuffer::setComputePipeline'. The dev tooling writes
//  no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  Flags QRhiComputePipeline::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_compute_pipeline_flags(const QRhiComputePipeline *self) {
  return self->flags().toInt();
}

//  void QRhiComputePipeline::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_compute_pipeline_set_flags(
    QRhiComputePipeline *self,
    int f) {
  self->setFlags(QRhiComputePipeline::Flags::fromInt(f));
}

//  QRhiShaderStage QRhiComputePipeline::shaderStage() const
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_cute_rhi_compute_pipeline_shader_stage(
    const QRhiComputePipeline *self) {
  return new QRhiShaderStage(self->shaderStage());
}

//  void QRhiComputePipeline::setShaderStage(const QRhiShaderStage &stage)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_compute_pipeline_set_shader_stage(
    QRhiComputePipeline *self,
    const QRhiShaderStage *stage) {
  self->setShaderStage(*stage);
}

//  QRhiShaderResourceBindings *QRhiComputePipeline::shaderResourceBindings()
//      const
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *
ritual_cute_rhi_compute_pipeline_shader_resource_bindings(
    const QRhiComputePipeline *self) {
  return self->shaderResourceBindings();
}

//  void QRhiComputePipeline::
//      setShaderResourceBindings(QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_compute_pipeline_set_shader_resource_bindings(
    QRhiComputePipeline *self,
    QRhiShaderResourceBindings *srb) {
  self->setShaderResourceBindings(srb);
}

//  bool QRhiComputePipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_compute_pipeline_create(QRhiComputePipeline *self) {
  return self->create();
}
