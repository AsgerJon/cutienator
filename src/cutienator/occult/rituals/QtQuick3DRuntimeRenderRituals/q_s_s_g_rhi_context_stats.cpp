//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats &QSSGRhiContextStats::get(QSSGRhiContext &rhiCtx)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats *ritual_ZN19QSSGRhiContextStats3getER14QSSGRhiContext(
    QSSGRhiContext *rhiCtx) {
  return &(QSSGRhiContextStats::get(*rhiCtx));
}

//  const QSSGRhiContextStats &QSSGRhiContextStats::get(const QSSGRhiContext
//      &rhiCtx)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats *ritual_ZN19QSSGRhiContextStats3getERK14QSSGRhiContext(
    const QSSGRhiContext *rhiCtx) {
  return new QSSGRhiContextStats(QSSGRhiContextStats::get(*rhiCtx));
}

//  QSSGRhiContextStats::QSSGRhiContextStats(QSSGRhiContext &context)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats *ritual_ZN19QSSGRhiContextStatsC1ER14QSSGRhiContext(
    QSSGRhiContext *context) {
  return new QSSGRhiContextStats(*context);
}

//  bool QSSGRhiContextStats::profilingEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QSSGRhiContextStats16profilingEnabledEv() {
  return QSSGRhiContextStats::profilingEnabled();
}

//  bool QSSGRhiContextStats::rendererDebugEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QSSGRhiContextStats20rendererDebugEnabledEv() {
  return QSSGRhiContextStats::rendererDebugEnabled();
}

//  bool QSSGRhiContextStats::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSSGRhiContextStats9isEnabledEv(
    const QSSGRhiContextStats *self) {
  return self->isEnabled();
}

//  void QSSGRhiContextStats::drawIndexed(quint32 indexCount, quint32
//      instanceCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats11drawIndexedEjj(
    QSSGRhiContextStats *self,
    quint32 indexCount,
    quint32 instanceCount) {
  self->drawIndexed(indexCount, instanceCount);
}

//  void QSSGRhiContextStats::draw(quint32 vertexCount, quint32
//      instanceCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats4drawEjj(
    QSSGRhiContextStats *self,
    quint32 vertexCount,
    quint32 instanceCount) {
  self->draw(vertexCount, instanceCount);
}

//  void QSSGRhiContextStats::meshDataSizeChanges(quint64 newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats19meshDataSizeChangesEy(
    QSSGRhiContextStats *self,
    quint64 newSize) {
  self->meshDataSizeChanges(newSize);
}

//  void QSSGRhiContextStats::imageDataSizeChanges(quint64 newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats20imageDataSizeChangesEy(
    QSSGRhiContextStats *self,
    quint64 newSize) {
  self->imageDataSizeChanges(newSize);
}

//  void QSSGRhiContextStats::registerMaterialShaderGenerationTime(qint64 ms)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats36registerMaterialShaderGenerationTimeEx(
    QSSGRhiContextStats *self,
    qint64 ms) {
  self->registerMaterialShaderGenerationTime(ms);
}

//  void QSSGRhiContextStats::registerEffectShaderGenerationTime(qint64 ms)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats34registerEffectShaderGenerationTimeEx(
    QSSGRhiContextStats *self,
    qint64 ms) {
  self->registerEffectShaderGenerationTime(ms);
}

//  quint64 QSSGRhiContextStats::totalDrawCallCountForPass(const
//      QSSGRhiContextStats::RenderPassInfo &pass)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN19QSSGRhiContextStats25totalDrawCallCountForPassERKNS_14RenderPassInfoE(
    const QSSGRhiContextStats::RenderPassInfo *pass) {
  return QSSGRhiContextStats::totalDrawCallCountForPass(*pass);
}

//  quint64 QSSGRhiContextStats::totalVertexCountForPass(const
//      QSSGRhiContextStats::RenderPassInfo &pass)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN19QSSGRhiContextStats23totalVertexCountForPassERKNS_14RenderPassInfoE(
    const QSSGRhiContextStats::RenderPassInfo *pass) {
  return QSSGRhiContextStats::totalVertexCountForPass(*pass);
}

//  void QSSGRhiContextStats::start(QSSGRenderLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats5startEP15QSSGRenderLayer(
    QSSGRhiContextStats *self,
    QSSGRenderLayer *layer) {
  self->start(layer);
}

//  void QSSGRhiContextStats::stop(QSSGRenderLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats4stopEP15QSSGRenderLayer(
    QSSGRhiContextStats *self,
    QSSGRenderLayer *layer) {
  self->stop(layer);
}

//  void QSSGRhiContextStats::beginRenderPass(QRhiTextureRenderTarget *rt)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats15beginRenderPassEP23QRhiTextureRenderTarget(
    QSSGRhiContextStats *self,
    QRhiTextureRenderTarget *rt) {
  self->beginRenderPass(rt);
}

//  void QSSGRhiContextStats::endRenderPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats13endRenderPassEv(
    QSSGRhiContextStats *self) {
  self->endRenderPass();
}

//  void QSSGRhiContextStats::printRenderPass(const RenderPassInfo &rp)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats15printRenderPassERKNS_14RenderPassInfoE(
    QSSGRhiContextStats *self,
    const QSSGRhiContextStats::RenderPassInfo *rp) {
  self->printRenderPass(*rp);
}

//  void QSSGRhiContextStats::cleanupLayerInfo(QSSGRenderLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats16cleanupLayerInfoEP15QSSGRenderLayer(
    QSSGRhiContextStats *self,
    QSSGRenderLayer *layer) {
  self->cleanupLayerInfo(layer);
}

//  QSSGRhiContextStats::~QSSGRhiContextStats()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStatsD1Ev(QSSGRhiContextStats *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiContextStats::QSSGRhiContextStats(const QSSGRhiContextStats
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats *ritual_ZN19QSSGRhiContextStatsC1ERKS_(
    const QSSGRhiContextStats *other) {
  return new QSSGRhiContextStats(*other);
}

//  reads the data member GlobalInfo QSSGRhiContextStats::globalInfo
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::GlobalInfo *ritual_get_19QSSGRhiContextStats10globalInfo(
    QSSGRhiContextStats *self) {
  return &self->globalInfo;
}

//  writes the data member GlobalInfo QSSGRhiContextStats::globalInfo
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats10globalInfo(
    QSSGRhiContextStats *self,
    const QSSGRhiContextStats::GlobalInfo *value) {
  self->globalInfo = *value;
}

//  reads the data member QSSGRhiContext * QSSGRhiContextStats::rhiCtx
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_get_19QSSGRhiContextStats6rhiCtx(
    QSSGRhiContextStats *self) {
  return self->rhiCtx;
}

//  writes the data member QSSGRhiContext * QSSGRhiContextStats::rhiCtx
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats6rhiCtx(
    QSSGRhiContextStats *self,
    QSSGRhiContext *value) {
  self->rhiCtx = value;
}

//  reads the data member QSSGRenderLayer * QSSGRhiContextStats::layerKey
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_get_19QSSGRhiContextStats8layerKey(
    QSSGRhiContextStats *self) {
  return self->layerKey;
}

//  writes the data member QSSGRenderLayer * QSSGRhiContextStats::layerKey
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats8layerKey(
    QSSGRhiContextStats *self,
    QSSGRenderLayer *value) {
  self->layerKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtCore/qlist.h>

//  reads the data member QSet<QSSGRenderLayer *>
//      QSSGRhiContextStats::dynamicDataSources
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderLayer *> *ritual_get_19QSSGRhiContextStats18dynamicDataSources(
    QSSGRhiContextStats *self) {
  return &self->dynamicDataSources;
}

//  writes the data member QSet<QSSGRenderLayer *>
//      QSSGRhiContextStats::dynamicDataSources
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats18dynamicDataSources(
    QSSGRhiContextStats *self,
    const QSet<QSSGRenderLayer *> *value) {
  self->dynamicDataSources = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats>());
}
