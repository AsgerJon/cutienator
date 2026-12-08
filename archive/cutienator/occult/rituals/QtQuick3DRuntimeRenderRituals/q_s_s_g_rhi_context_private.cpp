//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContext *QSSGRhiContextPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_ZN21QSSGRhiContextPrivate6q_funcEv(
    QSSGRhiContextPrivate *self) {
  return self->q_func();
}

//  const QSSGRhiContext *QSSGRhiContextPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSSGRhiContext *ritual_ZNK21QSSGRhiContextPrivate6q_funcEv(
    const QSSGRhiContextPrivate *self) {
  return self->q_func();
}

//  QSSGRhiContextPrivate::QSSGRhiContextPrivate(QSSGRhiContext &rhiCtx, QRhi
//      *rhi_)
extern "C" Q_DECL_EXPORT
QSSGRhiContextPrivate *ritual_ZN21QSSGRhiContextPrivateC1ER14QSSGRhiContextP4QRhi(
    QSSGRhiContext *rhiCtx,
    QRhi *rhi_) {
  return new QSSGRhiContextPrivate(*rhiCtx, rhi_);
}

//  QSSGRhiContextPrivate *QSSGRhiContextPrivate::get(QSSGRhiContext *q)
extern "C" Q_DECL_EXPORT
QSSGRhiContextPrivate *ritual_ZN21QSSGRhiContextPrivate3getEP14QSSGRhiContext(
    QSSGRhiContext *q) {
  return QSSGRhiContextPrivate::get(q);
}

//  const QSSGRhiContextPrivate *QSSGRhiContextPrivate::get(const
//      QSSGRhiContext *q)
extern "C" Q_DECL_EXPORT
const QSSGRhiContextPrivate *ritual_ZN21QSSGRhiContextPrivate3getEPK14QSSGRhiContext(
    const QSSGRhiContext *q) {
  return QSSGRhiContextPrivate::get(q);
}

//  bool QSSGRhiContextPrivate::shaderDebuggingEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRhiContextPrivate22shaderDebuggingEnabledEv() {
  return QSSGRhiContextPrivate::shaderDebuggingEnabled();
}

//  bool QSSGRhiContextPrivate::editorMode()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRhiContextPrivate10editorModeEv() {
  return QSSGRhiContextPrivate::editorMode();
}

//  void QSSGRhiContextPrivate::setMainRenderPassDescriptor(QRhiRenderPassDes
//      criptor *rpDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate27setMainRenderPassDescriptorEP24QRhiRenderPassDescriptor(
    QSSGRhiContextPrivate *self,
    QRhiRenderPassDescriptor *rpDesc) {
  self->setMainRenderPassDescriptor(rpDesc);
}

//  void QSSGRhiContextPrivate::setCommandBuffer(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate16setCommandBufferEP17QRhiCommandBuffer(
    QSSGRhiContextPrivate *self,
    QRhiCommandBuffer *cb) {
  self->setCommandBuffer(cb);
}

//  void QSSGRhiContextPrivate::setRenderTarget(QRhiRenderTarget *rt)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate15setRenderTargetEP16QRhiRenderTarget(
    QSSGRhiContextPrivate *self,
    QRhiRenderTarget *rt) {
  self->setRenderTarget(rt);
}

//  void QSSGRhiContextPrivate::setMainPassSampleCount(int samples)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate22setMainPassSampleCountEi(
    QSSGRhiContextPrivate *self,
    int samples) {
  self->setMainPassSampleCount(samples);
}

//  void QSSGRhiContextPrivate::setMainPassViewCount(int viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate20setMainPassViewCountEi(
    QSSGRhiContextPrivate *self,
    int viewCount) {
  self->setMainPassViewCount(viewCount);
}

//  void QSSGRhiContextPrivate::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate22releaseCachedResourcesEv(
    QSSGRhiContextPrivate *self) {
  self->releaseCachedResources();
}

//  void QSSGRhiContextPrivate::registerTexture(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate15registerTextureEP11QRhiTexture(
    QSSGRhiContextPrivate *self,
    QRhiTexture *texture) {
  self->registerTexture(texture);
}

//  void QSSGRhiContextPrivate::releaseTexture(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate14releaseTextureEP11QRhiTexture(
    QSSGRhiContextPrivate *self,
    QRhiTexture *texture) {
  self->releaseTexture(texture);
}

//  void QSSGRhiContextPrivate::registerMesh(QSSGRenderMesh *mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate12registerMeshEP14QSSGRenderMesh(
    QSSGRhiContextPrivate *self,
    QSSGRenderMesh *mesh) {
  self->registerMesh(mesh);
}

//  void QSSGRhiContextPrivate::releaseMesh(QSSGRenderMesh *mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate11releaseMeshEP14QSSGRenderMesh(
    QSSGRhiContextPrivate *self,
    QSSGRenderMesh *mesh) {
  self->releaseMesh(mesh);
}

//  QRhiShaderResourceBindings *QSSGRhiContextPrivate::srb(const
//      QSSGRhiShaderResourceBindingList &bindings)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZN21QSSGRhiContextPrivate3srbERK32QSSGRhiShaderResourceBindingList(
    QSSGRhiContextPrivate *self,
    const QSSGRhiShaderResourceBindingList *bindings) {
  return self->srb(*bindings);
}

//  void
//      QSSGRhiContextPrivate::releaseCachedSrb(QSSGRhiShaderResourceBindingL
//      ist &bindings)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate16releaseCachedSrbER32QSSGRhiShaderResourceBindingList(
    QSSGRhiContextPrivate *self,
    QSSGRhiShaderResourceBindingList *bindings) {
  self->releaseCachedSrb(*bindings);
}

//  QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
//      QSSGRhiGraphicsPipelineState &ps, QRhiRenderPassDescriptor *rpDesc,
//      QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN21QSSGRhiContextPrivate8pipelineERK28QSSGRhiGraphicsPipelineStateP24QRhiRenderPassDescriptorP26QRhiShaderResourceBindings(
    QSSGRhiContextPrivate *self,
    const QSSGRhiGraphicsPipelineState *ps,
    QRhiRenderPassDescriptor *rpDesc,
    QRhiShaderResourceBindings *srb) {
  return self->pipeline(*ps, rpDesc, srb);
}

//  QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
//      QSSGGraphicsPipelineStateKey &key, QRhiRenderPassDescriptor *rpDesc,
//      QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN21QSSGRhiContextPrivate8pipelineERK28QSSGGraphicsPipelineStateKeyP24QRhiRenderPassDescriptorP26QRhiShaderResourceBindings(
    QSSGRhiContextPrivate *self,
    const QSSGGraphicsPipelineStateKey *key,
    QRhiRenderPassDescriptor *rpDesc,
    QRhiShaderResourceBindings *srb) {
  return self->pipeline(*key, rpDesc, srb);
}

//  QRhiComputePipeline *QSSGRhiContextPrivate::computePipeline(const QShader
//      &shader, QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_ZN21QSSGRhiContextPrivate15computePipelineERK7QShaderP26QRhiShaderResourceBindings(
    QSSGRhiContextPrivate *self,
    const QShader *shader,
    QRhiShaderResourceBindings *srb) {
  return self->computePipeline(*shader, srb);
}

//  QRhiComputePipeline *QSSGRhiContextPrivate::computePipeline(const
//      QSSGComputePipelineStateKey &key, QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_ZN21QSSGRhiContextPrivate15computePipelineERK27QSSGComputePipelineStateKeyP26QRhiShaderResourceBindings(
    QSSGRhiContextPrivate *self,
    const QSSGComputePipelineStateKey *key,
    QRhiShaderResourceBindings *srb) {
  return self->computePipeline(*key, srb);
}

//  QSSGRhiDrawCallData &QSSGRhiContextPrivate::drawCallData(const
//      QSSGRhiDrawCallDataKey &key)
extern "C" Q_DECL_EXPORT
QSSGRhiDrawCallData *ritual_ZN21QSSGRhiContextPrivate12drawCallDataERK22QSSGRhiDrawCallDataKey(
    QSSGRhiContextPrivate *self,
    const QSSGRhiDrawCallDataKey *key) {
  return &(self->drawCallData(*key));
}

//  void QSSGRhiContextPrivate::releaseDrawCallData(QSSGRhiDrawCallData &dcd)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate19releaseDrawCallDataER19QSSGRhiDrawCallData(
    QSSGRhiContextPrivate *self,
    QSSGRhiDrawCallData *dcd) {
  self->releaseDrawCallData(*dcd);
}

//  void QSSGRhiContextPrivate::cleanupDrawCallData(const QSSGRenderModel
//      *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate19cleanupDrawCallDataEPK15QSSGRenderModel(
    QSSGRhiContextPrivate *self,
    const QSSGRenderModel *model) {
  self->cleanupDrawCallData(model);
}

//  QSSGRhiInstanceBufferData
//      &QSSGRhiContextPrivate::instanceBufferData(QSSGRenderInstanceTable
//      *instanceTable)
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_ZN21QSSGRhiContextPrivate18instanceBufferDataEP23QSSGRenderInstanceTable(
    QSSGRhiContextPrivate *self,
    QSSGRenderInstanceTable *instanceTable) {
  return &(self->instanceBufferData(instanceTable));
}

//  void QSSGRhiContextPrivate::releaseInstanceBuffer(QSSGRenderInstanceTable
//      *instanceTable)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivate21releaseInstanceBufferEP23QSSGRenderInstanceTable(
    QSSGRhiContextPrivate *self,
    QSSGRenderInstanceTable *instanceTable) {
  self->releaseInstanceBuffer(instanceTable);
}

//  QSSGRhiInstanceBufferData
//      &QSSGRhiContextPrivate::instanceBufferData(const QSSGRenderModel
//      *model)
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_ZN21QSSGRhiContextPrivate18instanceBufferDataEPK15QSSGRenderModel(
    QSSGRhiContextPrivate *self,
    const QSSGRenderModel *model) {
  return &(self->instanceBufferData(model));
}

//  QSSGRhiParticleData &QSSGRhiContextPrivate::particleData(const
//      QSSGRenderGraphObject *particlesOrModel)
extern "C" Q_DECL_EXPORT
QSSGRhiParticleData *ritual_ZN21QSSGRhiContextPrivate12particleDataEPK21QSSGRenderGraphObject(
    QSSGRhiContextPrivate *self,
    const QSSGRenderGraphObject *particlesOrModel) {
  return &(self->particleData(particlesOrModel));
}

//  QSSGRhiContextPrivate::~QSSGRhiContextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiContextPrivateD1Ev(QSSGRhiContextPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiContextPrivate::QSSGRhiContextPrivate(const QSSGRhiContextPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextPrivate *ritual_ZN21QSSGRhiContextPrivateC1ERKS_(
    const QSSGRhiContextPrivate *other) {
  return new QSSGRhiContextPrivate(*other);
}

//  reads the data member QSSGRhiContext * QSSGRhiContextPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_get_21QSSGRhiContextPrivate5q_ptr(
    QSSGRhiContextPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QSSGRhiContext * QSSGRhiContextPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate5q_ptr(
    QSSGRhiContextPrivate *self,
    QSSGRhiContext *value) {
  self->q_ptr = value;
}

//  reads the data member QRhi * QSSGRhiContextPrivate::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_21QSSGRhiContextPrivate5m_rhi(QSSGRhiContextPrivate *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * QSSGRhiContextPrivate::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate5m_rhi(
    QSSGRhiContextPrivate *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGRhiContextPrivate::m_mainRpDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QSSGRhiContextPrivate12m_mainRpDesc(
    QSSGRhiContextPrivate *self) {
  return self->m_mainRpDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGRhiContextPrivate::m_mainRpDesc
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate12m_mainRpDesc(
    QSSGRhiContextPrivate *self,
    QRhiRenderPassDescriptor *value) {
  self->m_mainRpDesc = value;
}

//  reads the data member QRhiCommandBuffer * QSSGRhiContextPrivate::m_cb
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_get_21QSSGRhiContextPrivate4m_cb(
    QSSGRhiContextPrivate *self) {
  return self->m_cb;
}

//  writes the data member QRhiCommandBuffer * QSSGRhiContextPrivate::m_cb
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate4m_cb(
    QSSGRhiContextPrivate *self,
    QRhiCommandBuffer *value) {
  self->m_cb = value;
}

//  reads the data member QRhiRenderTarget * QSSGRhiContextPrivate::m_rt
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_get_21QSSGRhiContextPrivate4m_rt(
    QSSGRhiContextPrivate *self) {
  return self->m_rt;
}

//  writes the data member QRhiRenderTarget * QSSGRhiContextPrivate::m_rt
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate4m_rt(
    QSSGRhiContextPrivate *self,
    QRhiRenderTarget *value) {
  self->m_rt = value;
}

//  reads the data member int QSSGRhiContextPrivate::m_mainSamples
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiContextPrivate13m_mainSamples(
    QSSGRhiContextPrivate *self) {
  return self->m_mainSamples;
}

//  writes the data member int QSSGRhiContextPrivate::m_mainSamples
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate13m_mainSamples(
    QSSGRhiContextPrivate *self,
    int value) {
  self->m_mainSamples = value;
}

//  reads the data member int QSSGRhiContextPrivate::m_mainViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiContextPrivate15m_mainViewCount(
    QSSGRhiContextPrivate *self) {
  return self->m_mainViewCount;
}

//  writes the data member int QSSGRhiContextPrivate::m_mainViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate15m_mainViewCount(
    QSSGRhiContextPrivate *self,
    int value) {
  self->m_mainViewCount = value;
}

//  reads the data member QSSGRhiContextStats QSSGRhiContextPrivate::m_stats
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats *ritual_get_21QSSGRhiContextPrivate7m_stats(
    QSSGRhiContextPrivate *self) {
  return &self->m_stats;
}

//  writes the data member QSSGRhiContextStats QSSGRhiContextPrivate::m_stats
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate7m_stats(
    QSSGRhiContextPrivate *self,
    const QSSGRhiContextStats *value) {
  self->m_stats = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/rhi/qrhi.h>
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member Textures QSSGRhiContextPrivate::m_textures
extern "C" Q_DECL_EXPORT
QSet<QRhiTexture *> *ritual_get_21QSSGRhiContextPrivate10m_textures(
    QSSGRhiContextPrivate *self) {
  return &self->m_textures;
}

//  writes the data member Textures QSSGRhiContextPrivate::m_textures
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate10m_textures(
    QSSGRhiContextPrivate *self,
    const QSet<QRhiTexture *> *value) {
  self->m_textures = *value;
}

//  reads the data member Meshes QSSGRhiContextPrivate::m_meshes
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderMesh *> *ritual_get_21QSSGRhiContextPrivate8m_meshes(
    QSSGRhiContextPrivate *self) {
  return &self->m_meshes;
}

//  writes the data member Meshes QSSGRhiContextPrivate::m_meshes
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate8m_meshes(
    QSSGRhiContextPrivate *self,
    const QSet<QSSGRenderMesh *> *value) {
  self->m_meshes = *value;
}

//  reads the data member QHash<QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData>
//      QSSGRhiContextPrivate::m_drawCallData
extern "C" Q_DECL_EXPORT
QHash<QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData> *ritual_get_21QSSGRhiContextPrivate14m_drawCallData(
    QSSGRhiContextPrivate *self) {
  return &self->m_drawCallData;
}

//  writes the data member QHash<QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData>
//      QSSGRhiContextPrivate::m_drawCallData
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate14m_drawCallData(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData> *value) {
  self->m_drawCallData = *value;
}

//  reads the data member QHash<QSSGRhiShaderResourceBindingList,
//      QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache
extern "C" Q_DECL_EXPORT
QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *ritual_get_21QSSGRhiContextPrivate10m_srbCache(
    QSSGRhiContextPrivate *self) {
  return &self->m_srbCache;
}

//  writes the data member QHash<QSSGRhiShaderResourceBindingList,
//      QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate10m_srbCache(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *value) {
  self->m_srbCache = *value;
}

//  reads the data member QHash<QSSGGraphicsPipelineStateKey,
//      QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines
extern "C" Q_DECL_EXPORT
QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *ritual_get_21QSSGRhiContextPrivate11m_pipelines(
    QSSGRhiContextPrivate *self) {
  return &self->m_pipelines;
}

//  writes the data member QHash<QSSGGraphicsPipelineStateKey,
//      QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate11m_pipelines(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *value) {
  self->m_pipelines = *value;
}

//  reads the data member QHash<QSSGComputePipelineStateKey,
//      QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines
extern "C" Q_DECL_EXPORT
QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *ritual_get_21QSSGRhiContextPrivate18m_computePipelines(
    QSSGRhiContextPrivate *self) {
  return &self->m_computePipelines;
}

//  writes the data member QHash<QSSGComputePipelineStateKey,
//      QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate18m_computePipelines(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *value) {
  self->m_computePipelines = *value;
}

//  reads the data member QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
//      QSSGRhiContextPrivate::m_dummyTextures
extern "C" Q_DECL_EXPORT
QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *ritual_get_21QSSGRhiContextPrivate15m_dummyTextures(
    QSSGRhiContextPrivate *self) {
  return &self->m_dummyTextures;
}

//  writes the data member QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
//      QSSGRhiContextPrivate::m_dummyTextures
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate15m_dummyTextures(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *value) {
  self->m_dummyTextures = *value;
}

//  reads the data member QHash<QSSGRenderInstanceTable *,
//      QSSGRhiInstanceBufferData> QSSGRhiContextPrivate::m_instanceBuffers
extern "C" Q_DECL_EXPORT
QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *ritual_get_21QSSGRhiContextPrivate17m_instanceBuffers(
    QSSGRhiContextPrivate *self) {
  return &self->m_instanceBuffers;
}

//  writes the data member QHash<QSSGRenderInstanceTable *,
//      QSSGRhiInstanceBufferData> QSSGRhiContextPrivate::m_instanceBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiContextPrivate17m_instanceBuffers(
    QSSGRhiContextPrivate *self,
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *value) {
  self->m_instanceBuffers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextPrivate() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextPrivate>());
}
