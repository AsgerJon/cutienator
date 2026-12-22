//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P197): what an extension of Qt Quick 3D draws with. Here are the rituals
//  of QSSGRenderContextInterface, QSSGRhiContext,
//  QSSGRhiSamplerDescription, QSSGRhiGraphicsPipelineState,
//  QSSGRenderPickResult and QSSGLightmapperOptions, which Qt declares in
//  the folder 'ssg' of QtQuick3DRuntimeRender. The last four are structs of
//  data members and nothing else, so each is read and written by a ritual
//  taking the place of the member, in the order Qt declares them.
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderpickresult.h>
#include <QtQuick3DRuntimeRender/ssg/qssglightmapper.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtGui/qvectornd.h>

//  --------------------------------------------------------------------
//  QSSGRenderContextInterface
//  --------------------------------------------------------------------

//  QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_cute_render_context_make(QRhi *rhi) {
  return new QSSGRenderContextInterface(rhi);
}

//  QSSGRenderContextInterface::~QSSGRenderContextInterface()
extern "C" Q_DECL_EXPORT
void ritual_cute_render_context_drop(QSSGRenderContextInterface *self) {
  delete self;
}

//  const std::unique_ptr<QSSGRhiContext>
//      &QSSGRenderContextInterface::rhiContext() const
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_cute_render_context_rhi_context(
    const QSSGRenderContextInterface *self) {
  return self->rhiContext().get();
}

//  --------------------------------------------------------------------
//  QSSGRhiContext
//  --------------------------------------------------------------------

//  QSSGRhiContext::QSSGRhiContext(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_cute_rhi_context_make(QRhi *rhi) {
  return new QSSGRhiContext(rhi);
}

//  QSSGRhiContext::~QSSGRhiContext()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_context_drop(QSSGRhiContext *self) {
  delete self;
}

//  QRhi *QSSGRhiContext::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_rhi_context_rhi(const QSSGRhiContext *self) {
  return self->rhi();
}

//  bool QSSGRhiContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_context_is_valid(const QSSGRhiContext *self) {
  return self->isValid();
}

//  QRhiRenderPassDescriptor *QSSGRhiContext::mainRenderPassDescriptor()
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_context_main_descriptor(
    const QSSGRhiContext *self) {
  return self->mainRenderPassDescriptor();
}

//  QRhiCommandBuffer *QSSGRhiContext::commandBuffer() const
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_cute_rhi_context_command_buffer(
    const QSSGRhiContext *self) {
  return self->commandBuffer();
}

//  QRhiRenderTarget *QSSGRhiContext::renderTarget() const
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_rhi_context_render_target(
    const QSSGRhiContext *self) {
  return self->renderTarget();
}

//  int QSSGRhiContext::mainPassSampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_context_main_pass_sample_count(
    const QSSGRhiContext *self) {
  return self->mainPassSampleCount();
}

//  int QSSGRhiContext::mainPassViewCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_context_main_pass_view_count(
    const QSSGRhiContext *self) {
  return self->mainPassViewCount();
}

//  QRhiSampler *QSSGRhiContext::sampler(const QSSGRhiSamplerDescription
//      &samplerDescription)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_cute_rhi_context_sampler(
    QSSGRhiContext *self,
    const QSSGRhiSamplerDescription *samplerDescription) {
  return self->sampler(*samplerDescription);
}

//  void QSSGRhiContext::checkAndAdjustForNPoT(QRhiTexture *texture,
//      QSSGRhiSamplerDescription *samplerDescription)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_context_check_and_adjust_for_npot(
    QSSGRhiContext *self,
    QRhiTexture *texture,
    QSSGRhiSamplerDescription *samplerDescription) {
  self->checkAndAdjustForNPoT(texture, samplerDescription);
}

//  QRhiTexture *QSSGRhiContext::dummyTexture(QRhiTexture::Flags flags,
//      QRhiResourceUpdateBatch *rub, const QSize &size, const QColor
//      &fillColor, int arraySize)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_context_dummy_texture(
    QSSGRhiContext *self,
    int flags,
    QRhiResourceUpdateBatch *rub,
    const QSize *size,
    const QColor *fillColor,
    int arraySize) {
  return self->dummyTexture(
      QRhiTexture::Flags::fromInt(flags), rub, *size, *fillColor,
      arraySize);
}

//  QRhiCommandBuffer::BeginPassFlags QSSGRhiContext::commonPassFlags()
//      const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_context_common_pass_flags(const QSSGRhiContext *self) {
  return static_cast<int>(self->commonPassFlags().toInt());
}

//  --------------------------------------------------------------------
//  QSSGRhiSamplerDescription
//  --------------------------------------------------------------------

//  QSSGRhiSamplerDescription{minFilter, magFilter, mipmap, hTiling, vTiling,
//      zTiling}
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_cute_sampler_description_make(
    int minFilter,
    int magFilter,
    int mipmap,
    int hTiling,
    int vTiling,
    int zTiling) {
  return new QSSGRhiSamplerDescription{
      static_cast<QRhiSampler::Filter>(minFilter),
      static_cast<QRhiSampler::Filter>(magFilter),
      static_cast<QRhiSampler::Filter>(mipmap),
      static_cast<QRhiSampler::AddressMode>(hTiling),
      static_cast<QRhiSampler::AddressMode>(vTiling),
      static_cast<QRhiSampler::AddressMode>(zTiling),
  };
}

//  QSSGRhiSamplerDescription(const QSSGRhiSamplerDescription &other)
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_cute_sampler_description_copy(
    const QSSGRhiSamplerDescription *other) {
  return new QSSGRhiSamplerDescription(*other);
}

//  ~QSSGRhiSamplerDescription()
extern "C" Q_DECL_EXPORT
void ritual_cute_sampler_description_drop(QSSGRhiSamplerDescription *self) {
  delete self;
}

//  The data member of QSSGRhiSamplerDescription at a place
extern "C" Q_DECL_EXPORT
int ritual_cute_sampler_description_get(
    const QSSGRhiSamplerDescription *self,
    int place) {
  switch (place) {
  case 0:
    return self->minFilter;
  case 1:
    return self->magFilter;
  case 2:
    return self->mipmap;
  case 3:
    return self->hTiling;
  case 4:
    return self->vTiling;
  default:
    return self->zTiling;
  }
}

//  Writes the data member of QSSGRhiSamplerDescription at a place
extern "C" Q_DECL_EXPORT
void ritual_cute_sampler_description_set(
    QSSGRhiSamplerDescription *self,
    int place,
    int value) {
  switch (place) {
  case 0:
    self->minFilter = static_cast<QRhiSampler::Filter>(value);
    return;
  case 1:
    self->magFilter = static_cast<QRhiSampler::Filter>(value);
    return;
  case 2:
    self->mipmap = static_cast<QRhiSampler::Filter>(value);
    return;
  case 3:
    self->hTiling = static_cast<QRhiSampler::AddressMode>(value);
    return;
  case 4:
    self->vTiling = static_cast<QRhiSampler::AddressMode>(value);
    return;
  default:
    self->zTiling = static_cast<QRhiSampler::AddressMode>(value);
  }
}

//  --------------------------------------------------------------------
//  QSSGRhiGraphicsPipelineState
//  --------------------------------------------------------------------

//  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_cute_pipeline_state_make() {
  return new QSSGRhiGraphicsPipelineState();
}

//  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
//      QSSGRhiGraphicsPipelineState &other)
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_cute_pipeline_state_copy(
    const QSSGRhiGraphicsPipelineState *other) {
  return new QSSGRhiGraphicsPipelineState(*other);
}

//  QSSGRhiGraphicsPipelineState::~QSSGRhiGraphicsPipelineState()
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_drop(QSSGRhiGraphicsPipelineState *self) {
  delete self;
}

//  The data member of QSSGRhiGraphicsPipelineState at a place, of those
//  that are a whole number, an enum or a bool
extern "C" Q_DECL_EXPORT
long long ritual_cute_pipeline_state_get(
    const QSSGRhiGraphicsPipelineState *self,
    int place) {
  switch (place) {
  case 0:
    return self->depthFunc;
  case 1:
    return self->cullMode;
  case 2:
    return self->polygonMode;
  case 3:
    return self->stencilWriteMask;
  case 4:
    return self->stencilRef;
  case 5:
    return self->depthBias;
  case 6:
    return self->samples;
  case 7:
    return self->colorAttachmentCount;
  case 8:
    return self->viewCount;
  case 9:
    return self->flags.toInt();
  default:
    return self->userSetCullMode ? 1 : 0;
  }
}

//  Writes the data member of QSSGRhiGraphicsPipelineState at a place, of
//  those that are a whole number, an enum or a bool
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set(
    QSSGRhiGraphicsPipelineState *self,
    int place,
    long long value) {
  switch (place) {
  case 0:
    self->depthFunc = static_cast<QRhiGraphicsPipeline::CompareOp>(value);
    return;
  case 1:
    self->cullMode = static_cast<QRhiGraphicsPipeline::CullMode>(value);
    return;
  case 2:
    self->polygonMode =
        static_cast<QRhiGraphicsPipeline::PolygonMode>(value);
    return;
  case 3:
    self->stencilWriteMask = static_cast<quint32>(value);
    return;
  case 4:
    self->stencilRef = static_cast<quint32>(value);
    return;
  case 5:
    self->depthBias = static_cast<int>(value);
    return;
  case 6:
    self->samples = static_cast<int>(value);
    return;
  case 7:
    self->colorAttachmentCount = static_cast<int>(value);
    return;
  case 8:
    self->viewCount = static_cast<int>(value);
    return;
  case 9:
    self->flags = QSSGRhiGraphicsPipelineState::Flags::fromInt(
        static_cast<quint32>(value));
    return;
  default:
    self->userSetCullMode = value != 0;
  }
}

//  float QSSGRhiGraphicsPipelineState::slopeScaledDepthBias, or lineWidth
extern "C" Q_DECL_EXPORT
float ritual_cute_pipeline_state_get_real(
    const QSSGRhiGraphicsPipelineState *self,
    int place) {
  return place == 0 ? self->slopeScaledDepthBias : self->lineWidth;
}

//  Writes float QSSGRhiGraphicsPipelineState::slopeScaledDepthBias, or
//  lineWidth
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set_real(
    QSSGRhiGraphicsPipelineState *self,
    int place,
    float value) {
  (place == 0 ? self->slopeScaledDepthBias : self->lineWidth) = value;
}

//  TargetBlend QSSGRhiGraphicsPipelineState::targetBlend[place], in place
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_cute_pipeline_state_target_blend(
    QSSGRhiGraphicsPipelineState *self,
    int place) {
  return &self->targetBlend.at(static_cast<size_t>(place));
}

//  Writes TargetBlend QSSGRhiGraphicsPipelineState::targetBlend[place]
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set_target_blend(
    QSSGRhiGraphicsPipelineState *self,
    int place,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->targetBlend.at(static_cast<size_t>(place)) = *value;
}

//  StencilOpState QSSGRhiGraphicsPipelineState::stencilOpFrontState, in
//  place
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_cute_pipeline_state_stencil(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->stencilOpFrontState;
}

//  Writes StencilOpState QSSGRhiGraphicsPipelineState::stencilOpFrontState
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set_stencil(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiGraphicsPipeline::StencilOpState *value) {
  self->stencilOpFrontState = *value;
}

//  QRhiViewport QSSGRhiGraphicsPipelineState::viewport, in place
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_cute_pipeline_state_viewport(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->viewport;
}

//  Writes QRhiViewport QSSGRhiGraphicsPipelineState::viewport
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set_viewport(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiViewport *value) {
  self->viewport = *value;
}

//  QRhiScissor QSSGRhiGraphicsPipelineState::scissor, in place
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_cute_pipeline_state_scissor(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->scissor;
}

//  Writes QRhiScissor QSSGRhiGraphicsPipelineState::scissor
extern "C" Q_DECL_EXPORT
void ritual_cute_pipeline_state_set_scissor(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiScissor *value) {
  self->scissor = *value;
}

//  --------------------------------------------------------------------
//  QSSGRenderPickResult
//  --------------------------------------------------------------------

//  QSSGRenderPickResult::QSSGRenderPickResult()
extern "C" Q_DECL_EXPORT
QSSGRenderPickResult *ritual_cute_pick_result_make() {
  return new QSSGRenderPickResult();
}

//  QSSGRenderPickResult::QSSGRenderPickResult(const QSSGRenderPickResult
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderPickResult *ritual_cute_pick_result_copy(
    const QSSGRenderPickResult *other) {
  return new QSSGRenderPickResult(*other);
}

//  QSSGRenderPickResult::~QSSGRenderPickResult()
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_drop(QSSGRenderPickResult *self) {
  delete self;
}

//  const QSSGRenderGraphObject *QSSGRenderPickResult::m_hitObject
extern "C" Q_DECL_EXPORT
const QSSGRenderGraphObject *ritual_cute_pick_result_hit_object(
    const QSSGRenderPickResult *self) {
  return self->m_hitObject;
}

//  Writes const QSSGRenderGraphObject *QSSGRenderPickResult::m_hitObject
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_set_hit_object(
    QSSGRenderPickResult *self,
    const QSSGRenderGraphObject *value) {
  self->m_hitObject = value;
}

//  float QSSGRenderPickResult::m_distanceSq
extern "C" Q_DECL_EXPORT
float ritual_cute_pick_result_distance(const QSSGRenderPickResult *self) {
  return self->m_distanceSq;
}

//  Writes float QSSGRenderPickResult::m_distanceSq
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_set_distance(
    QSSGRenderPickResult *self,
    float value) {
  self->m_distanceSq = value;
}

//  QVector2D QSSGRenderPickResult::m_localUVCoords, in place
extern "C" Q_DECL_EXPORT
QVector2D *ritual_cute_pick_result_coords(QSSGRenderPickResult *self) {
  return &self->m_localUVCoords;
}

//  Writes QVector2D QSSGRenderPickResult::m_localUVCoords
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_set_coords(
    QSSGRenderPickResult *self,
    const QVector2D *value) {
  self->m_localUVCoords = *value;
}

//  The QVector3D of QSSGRenderPickResult at a place, in place
//  Of m_scenePosition, m_localPosition, m_faceNormal and m_sceneNormal.
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_pick_result_vector(
    QSSGRenderPickResult *self,
    int place) {
  switch (place) {
  case 0:
    return &self->m_scenePosition;
  case 1:
    return &self->m_localPosition;
  case 2:
    return &self->m_faceNormal;
  default:
    return &self->m_sceneNormal;
  }
}

//  Writes a QVector3D at an address the ritual above gave
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_set_vector(
    QVector3D *self,
    const QVector3D *value) {
  *self = *value;
}

//  int QSSGRenderPickResult::m_subset, or m_instanceIndex
extern "C" Q_DECL_EXPORT
int ritual_cute_pick_result_index(
    const QSSGRenderPickResult *self,
    int place) {
  return place == 0 ? self->m_subset : self->m_instanceIndex;
}

//  Writes int QSSGRenderPickResult::m_subset, or m_instanceIndex
extern "C" Q_DECL_EXPORT
void ritual_cute_pick_result_set_index(
    QSSGRenderPickResult *self,
    int place,
    int value) {
  (place == 0 ? self->m_subset : self->m_instanceIndex) = value;
}

//  --------------------------------------------------------------------
//  QSSGLightmapperOptions
//  --------------------------------------------------------------------

//  QSSGLightmapperOptions::QSSGLightmapperOptions()
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_cute_lightmapper_options_make() {
  return new QSSGLightmapperOptions();
}

//  QSSGLightmapperOptions::QSSGLightmapperOptions(const
//      QSSGLightmapperOptions &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_cute_lightmapper_options_copy(
    const QSSGLightmapperOptions *other) {
  return new QSSGLightmapperOptions(*other);
}

//  QSSGLightmapperOptions::~QSSGLightmapperOptions()
extern "C" Q_DECL_EXPORT
void ritual_cute_lightmapper_options_drop(QSSGLightmapperOptions *self) {
  delete self;
}

//  The float of QSSGLightmapperOptions at a place
//  Of opacityThreshold, bias, indirectLightFactor, sigma, texelsPerUnit.
static float *cuteLightReal(QSSGLightmapperOptions *self, int place) {
  switch (place) {
  case 0:
    return &self->opacityThreshold;
  case 1:
    return &self->bias;
  case 2:
    return &self->indirectLightFactor;
  case 3:
    return &self->sigma;
  default:
    return &self->texelsPerUnit;
  }
}

//  The int of QSSGLightmapperOptions at a place
//  Of indirectLightSamples, indirectLightWorkgroupSize and
//  indirectLightBounces.
static int *cuteLightWhole(QSSGLightmapperOptions *self, int place) {
  switch (place) {
  case 0:
    return &self->indirectLightSamples;
  case 1:
    return &self->indirectLightWorkgroupSize;
  default:
    return &self->indirectLightBounces;
  }
}

//  Reads a float of QSSGLightmapperOptions; see 'cuteLightReal'
extern "C" Q_DECL_EXPORT
float ritual_cute_lightmapper_options_get_real(
    QSSGLightmapperOptions *self,
    int place) {
  return *cuteLightReal(self, place);
}

//  Writes a float of QSSGLightmapperOptions; see 'cuteLightReal'
extern "C" Q_DECL_EXPORT
void ritual_cute_lightmapper_options_set_real(
    QSSGLightmapperOptions *self,
    int place,
    float value) {
  *cuteLightReal(self, place) = value;
}

//  Reads an int of QSSGLightmapperOptions; see 'cuteLightWhole'
extern "C" Q_DECL_EXPORT
int ritual_cute_lightmapper_options_get_whole(
    QSSGLightmapperOptions *self,
    int place) {
  return *cuteLightWhole(self, place);
}

//  Writes an int of QSSGLightmapperOptions; see 'cuteLightWhole'
extern "C" Q_DECL_EXPORT
void ritual_cute_lightmapper_options_set_whole(
    QSSGLightmapperOptions *self,
    int place,
    int value) {
  *cuteLightWhole(self, place) = value;
}

//  bool QSSGLightmapperOptions::useAdaptiveBias, or indirectLightEnabled
extern "C" Q_DECL_EXPORT
bool ritual_cute_lightmapper_options_get_choice(
    const QSSGLightmapperOptions *self,
    int place) {
  return place == 0 ? self->useAdaptiveBias : self->indirectLightEnabled;
}

//  Writes bool QSSGLightmapperOptions::useAdaptiveBias, or
//  indirectLightEnabled
extern "C" Q_DECL_EXPORT
void ritual_cute_lightmapper_options_set_choice(
    QSSGLightmapperOptions *self,
    int place,
    bool value) {
  (place == 0 ? self->useAdaptiveBias : self->indirectLightEnabled) = value;
}

//  QString QSSGLightmapperOptions::source
extern "C" Q_DECL_EXPORT
QString *ritual_cute_lightmapper_options_source(
    const QSSGLightmapperOptions *self) {
  return new QString(self->source);
}

//  Writes QString QSSGLightmapperOptions::source
extern "C" Q_DECL_EXPORT
void ritual_cute_lightmapper_options_set_source(
    QSSGLightmapperOptions *self,
    const QString *value) {
  self->source = *value;
}
