//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiGraphicsPipeline, an eldritch class: everything about how
//  shapes are drawn, fixed in one object: the shaders, the layout of the
//  corners, what the shaders read, what is drawn into, and the settings
//  of culling, depth and stencil. Qt declares it in 'rhi/qrhi.h' and
//  hands out its objects by 'QRhi::newGraphicsPipeline'. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qvarlengtharray.h>

//  Flags QRhiGraphicsPipeline::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_flags(const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QRhiGraphicsPipeline::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_flags(QRhiGraphicsPipeline *self, int f) {
  self->setFlags(QRhiGraphicsPipeline::Flags::fromInt(f));
}

//  Topology QRhiGraphicsPipeline::topology() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_topology(const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->topology());
}

//  void QRhiGraphicsPipeline::setTopology(Topology t)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_topology(
    QRhiGraphicsPipeline *self,
    int t) {
  self->setTopology(static_cast<QRhiGraphicsPipeline::Topology>(t));
}

//  CullMode QRhiGraphicsPipeline::cullMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_cull_mode(const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->cullMode());
}

//  void QRhiGraphicsPipeline::setCullMode(CullMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_cull_mode(
    QRhiGraphicsPipeline *self,
    int mode) {
  self->setCullMode(static_cast<QRhiGraphicsPipeline::CullMode>(mode));
}

//  FrontFace QRhiGraphicsPipeline::frontFace() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_front_face(const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->frontFace());
}

//  void QRhiGraphicsPipeline::setFrontFace(FrontFace f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_front_face(
    QRhiGraphicsPipeline *self,
    int f) {
  self->setFrontFace(static_cast<QRhiGraphicsPipeline::FrontFace>(f));
}

//  bool QRhiGraphicsPipeline::hasDepthTest() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_pipeline_has_depth_test(
    const QRhiGraphicsPipeline *self) {
  return self->hasDepthTest();
}

//  void QRhiGraphicsPipeline::setDepthTest(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_depth_test(
    QRhiGraphicsPipeline *self,
    bool enable) {
  self->setDepthTest(enable);
}

//  bool QRhiGraphicsPipeline::hasDepthWrite() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_pipeline_has_depth_write(
    const QRhiGraphicsPipeline *self) {
  return self->hasDepthWrite();
}

//  void QRhiGraphicsPipeline::setDepthWrite(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_depth_write(
    QRhiGraphicsPipeline *self,
    bool enable) {
  self->setDepthWrite(enable);
}

//  bool QRhiGraphicsPipeline::hasDepthClamp() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_pipeline_has_depth_clamp(
    const QRhiGraphicsPipeline *self) {
  return self->hasDepthClamp();
}

//  void QRhiGraphicsPipeline::setDepthClamp(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_depth_clamp(
    QRhiGraphicsPipeline *self,
    bool enable) {
  self->setDepthClamp(enable);
}

//  CompareOp QRhiGraphicsPipeline::depthOp() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_depth_op(const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->depthOp());
}

//  void QRhiGraphicsPipeline::setDepthOp(CompareOp op)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_depth_op(
    QRhiGraphicsPipeline *self,
    int op) {
  self->setDepthOp(static_cast<QRhiGraphicsPipeline::CompareOp>(op));
}

//  bool QRhiGraphicsPipeline::hasStencilTest() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_pipeline_has_stencil_test(
    const QRhiGraphicsPipeline *self) {
  return self->hasStencilTest();
}

//  void QRhiGraphicsPipeline::setStencilTest(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_stencil_test(
    QRhiGraphicsPipeline *self,
    bool enable) {
  self->setStencilTest(enable);
}

//  quint32 QRhiGraphicsPipeline::stencilReadMask() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_pipeline_stencil_read_mask(
    const QRhiGraphicsPipeline *self) {
  return self->stencilReadMask();
}

//  void QRhiGraphicsPipeline::setStencilReadMask(quint32 mask)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_stencil_read_mask(
    QRhiGraphicsPipeline *self,
    quint32 mask) {
  self->setStencilReadMask(mask);
}

//  quint32 QRhiGraphicsPipeline::stencilWriteMask() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_pipeline_stencil_write_mask(
    const QRhiGraphicsPipeline *self) {
  return self->stencilWriteMask();
}

//  void QRhiGraphicsPipeline::setStencilWriteMask(quint32 mask)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_stencil_write_mask(
    QRhiGraphicsPipeline *self,
    quint32 mask) {
  self->setStencilWriteMask(mask);
}

//  int QRhiGraphicsPipeline::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_sample_count(
    const QRhiGraphicsPipeline *self) {
  return self->sampleCount();
}

//  void QRhiGraphicsPipeline::setSampleCount(int s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_sample_count(
    QRhiGraphicsPipeline *self,
    int s) {
  self->setSampleCount(s);
}

//  float QRhiGraphicsPipeline::lineWidth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_pipeline_line_width(
    const QRhiGraphicsPipeline *self) {
  return static_cast<double>(self->lineWidth());
}

//  void QRhiGraphicsPipeline::setLineWidth(float width)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_line_width(
    QRhiGraphicsPipeline *self,
    double width) {
  self->setLineWidth(static_cast<float>(width));
}

//  int QRhiGraphicsPipeline::depthBias() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_depth_bias(const QRhiGraphicsPipeline *self) {
  return self->depthBias();
}

//  void QRhiGraphicsPipeline::setDepthBias(int bias)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_depth_bias(
    QRhiGraphicsPipeline *self,
    int bias) {
  self->setDepthBias(bias);
}

//  float QRhiGraphicsPipeline::slopeScaledDepthBias() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_pipeline_slope_scaled_depth_bias(
    const QRhiGraphicsPipeline *self) {
  return static_cast<double>(self->slopeScaledDepthBias());
}

//  void QRhiGraphicsPipeline::setSlopeScaledDepthBias(float bias)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_slope_scaled_depth_bias(
    QRhiGraphicsPipeline *self,
    double bias) {
  self->setSlopeScaledDepthBias(static_cast<float>(bias));
}

//  template<typename InputIterator> void
//      QRhiGraphicsPipeline::setShaderStages(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' stages in an array; a copy of
//  each goes into the pipeline.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_shader_stages(
    QRhiGraphicsPipeline *self,
    const QRhiShaderStage *const *list,
    int count) {
  QVarLengthArray<QRhiShaderStage, 4> stages;
  stages.reserve(count);
  for (int i = 0; i < count; ++i)
    stages.append(*list[i]);
  self->setShaderStages(stages.cbegin(), stages.cend());
}

//  const QRhiShaderStage *QRhiGraphicsPipeline::shaderStageAt(qsizetype
//      index) const
//  Gives a copy, which Python owns: Qt's pointer is into the pipeline,
//  and is good only until its stages change. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_cute_rhi_pipeline_shader_stage_at(
    const QRhiGraphicsPipeline *self,
    qsizetype index) {
  return new QRhiShaderStage(*self->shaderStageAt(index));
}

//  qsizetype QRhiGraphicsPipeline::shaderStageCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_pipeline_shader_stage_count(
    const QRhiGraphicsPipeline *self) {
  return self->shaderStageCount();
}

//  QRhiVertexInputLayout QRhiGraphicsPipeline::vertexInputLayout() const
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_cute_rhi_pipeline_vertex_input_layout(
    const QRhiGraphicsPipeline *self) {
  return new QRhiVertexInputLayout(self->vertexInputLayout());
}

//  void QRhiGraphicsPipeline::setVertexInputLayout(const
//      QRhiVertexInputLayout &layout)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_vertex_input_layout(
    QRhiGraphicsPipeline *self,
    const QRhiVertexInputLayout *layout) {
  self->setVertexInputLayout(*layout);
}

//  QRhiShaderResourceBindings
//      *QRhiGraphicsPipeline::shaderResourceBindings() const
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_cute_rhi_pipeline_bindings(
    const QRhiGraphicsPipeline *self) {
  return self->shaderResourceBindings();
}

//  void QRhiGraphicsPipeline::setShaderResourceBindings(
//      QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_bindings(
    QRhiGraphicsPipeline *self,
    QRhiShaderResourceBindings *srb) {
  self->setShaderResourceBindings(srb);
}

//  QRhiRenderPassDescriptor *QRhiGraphicsPipeline::renderPassDescriptor()
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_pipeline_render_pass_descriptor(
    const QRhiGraphicsPipeline *self) {
  return self->renderPassDescriptor();
}

//  void QRhiGraphicsPipeline::setRenderPassDescriptor(
//      QRhiRenderPassDescriptor *desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_render_pass_descriptor(
    QRhiGraphicsPipeline *self,
    QRhiRenderPassDescriptor *desc) {
  self->setRenderPassDescriptor(desc);
}

//  int QRhiGraphicsPipeline::patchControlPointCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_patch_control_point_count(
    const QRhiGraphicsPipeline *self) {
  return self->patchControlPointCount();
}

//  void QRhiGraphicsPipeline::setPatchControlPointCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_patch_control_point_count(
    QRhiGraphicsPipeline *self,
    int count) {
  self->setPatchControlPointCount(count);
}

//  PolygonMode QRhiGraphicsPipeline::polygonMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_polygon_mode(
    const QRhiGraphicsPipeline *self) {
  return static_cast<int>(self->polygonMode());
}

//  void QRhiGraphicsPipeline::setPolygonMode(PolygonMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_polygon_mode(
    QRhiGraphicsPipeline *self,
    int mode) {
  self->setPolygonMode(
      static_cast<QRhiGraphicsPipeline::PolygonMode>(mode));
}

//  int QRhiGraphicsPipeline::multiViewCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_pipeline_multi_view_count(
    const QRhiGraphicsPipeline *self) {
  return self->multiViewCount();
}

//  void QRhiGraphicsPipeline::setMultiViewCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_multi_view_count(
    QRhiGraphicsPipeline *self,
    int count) {
  self->setMultiViewCount(count);
}

//  bool QRhiGraphicsPipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_pipeline_create(QRhiGraphicsPipeline *self) {
  return self->create();
}

//  template<typename InputIterator> void
//      QRhiGraphicsPipeline::setTargetBlends(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' blends in an array; a copy of
//  each goes into the pipeline.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_target_blends(
    QRhiGraphicsPipeline *self,
    const QRhiGraphicsPipeline::TargetBlend *const *list,
    int count) {
  QVarLengthArray<QRhiGraphicsPipeline::TargetBlend, 8> blends;
  blends.reserve(count);
  for (int i = 0; i < count; ++i)
    blends.append(*list[i]);
  self->setTargetBlends(blends.cbegin(), blends.cend());
}

//  const TargetBlend *QRhiGraphicsPipeline::targetBlendAt(qsizetype
//      index) const
//  Gives a copy, which Python owns: Qt's pointer is into the pipeline,
//  and is good only until its blends change. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_cute_rhi_pipeline_target_blend_at(
    const QRhiGraphicsPipeline *self,
    qsizetype index) {
  return new QRhiGraphicsPipeline::TargetBlend(*self->targetBlendAt(index));
}

//  qsizetype QRhiGraphicsPipeline::targetBlendCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_pipeline_target_blend_count(
    const QRhiGraphicsPipeline *self) {
  return self->targetBlendCount();
}

//  StencilOpState QRhiGraphicsPipeline::stencilFront() const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_cute_rhi_pipeline_stencil_front(
    const QRhiGraphicsPipeline *self) {
  return new QRhiGraphicsPipeline::StencilOpState(self->stencilFront());
}

//  void QRhiGraphicsPipeline::setStencilFront(const StencilOpState
//      &state)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_stencil_front(
    QRhiGraphicsPipeline *self,
    const QRhiGraphicsPipeline::StencilOpState *state) {
  self->setStencilFront(*state);
}

//  StencilOpState QRhiGraphicsPipeline::stencilBack() const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_cute_rhi_pipeline_stencil_back(
    const QRhiGraphicsPipeline *self) {
  return new QRhiGraphicsPipeline::StencilOpState(self->stencilBack());
}

//  void QRhiGraphicsPipeline::setStencilBack(const StencilOpState &state)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_pipeline_set_stencil_back(
    QRhiGraphicsPipeline *self,
    const QRhiGraphicsPipeline::StencilOpState *state) {
  self->setStencilBack(*state);
}
