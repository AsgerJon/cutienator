//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanag
//  er_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QSSGRenderSkyMaterialManager::PrefilterResourceCache::PrefilterResourceCa
//      che()
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterialManager::PrefilterResourceCache *ritual_ZN28QSSGRenderSkyMaterialManager22PrefilterResourceCacheC1Ev() {
  return new QSSGRenderSkyMaterialManager::PrefilterResourceCache();
}

//  reads the data member QSize
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::environmentMapS
//      ize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18environmentMapSize(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->environmentMapSize;
}

//  writes the data member QSize
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::environmentMapS
//      ize
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18environmentMapSize(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QSize *value) {
  self->environmentMapSize = *value;
}

//  reads the data member bool
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache9enableIBL(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->enableIBL;
}

//  writes the data member bool
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache9enableIBL(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    bool value) {
  self->enableIBL = value;
}

//  reads the data member int QSSGRenderSkyMaterialManager::PrefilterResource
//      Cache::prefilterTotalMipCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache22prefilterTotalMipCount(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->prefilterTotalMipCount;
}

//  writes the data member int QSSGRenderSkyMaterialManager::PrefilterResourc
//      eCache::prefilterTotalMipCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache22prefilterTotalMipCount(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    int value) {
  self->prefilterTotalMipCount = value;
}

//  reads the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache10envCubeMap(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->envCubeMap;
}

//  writes the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache10envCubeMap(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiTexture *value) {
  self->envCubeMap = value;
}

//  reads the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilteredCube
//      Map
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18prefilteredCubeMap(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->prefilteredCubeMap;
}

//  writes the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilteredCube
//      Map
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18prefilteredCubeMap(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiTexture *value) {
  self->prefilteredCubeMap = value;
}

//  reads the data member QList<QRhiTexture *> QSSGRenderSkyMaterialManager::
//      PrefilterResourceCache::prefilterAccumulators
extern "C" Q_DECL_EXPORT
QList<QRhiTexture *> *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21prefilterAccumulators(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->prefilterAccumulators;
}

//  writes the data member QList<QRhiTexture *> QSSGRenderSkyMaterialManager:
//      :PrefilterResourceCache::prefilterAccumulators
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21prefilterAccumulators(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QList<QRhiTexture *> *value) {
  self->prefilterAccumulators = *value;
}

//  reads the data member QSSGRhiShaderPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envShaderPipeli
//      ne
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache17envShaderPipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->envShaderPipeline;
}

//  writes the data member QSSGRhiShaderPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envShaderPipeli
//      ne
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache17envShaderPipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QSSGRhiShaderPipeline *value) {
  self->envShaderPipeline = value;
}

//  reads the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::vertexBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache12vertexBuffer(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->vertexBuffer;
}

//  writes the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache12vertexBuffer(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiBuffer *value) {
  self->vertexBuffer = value;
}

//  reads the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache4uBuf(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->uBuf;
}

//  writes the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache4uBuf(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiBuffer *value) {
  self->uBuf = value;
}

//  reads the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache9uBufSlice(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->uBufSlice;
}

//  writes the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache9uBufSlice(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiBuffer *value) {
  self->uBufSlice = value;
}

//  reads the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufNormalize
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13uBufNormalize(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->uBufNormalize;
}

//  writes the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufNormalize
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13uBufNormalize(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiBuffer *value) {
  self->uBufNormalize = value;
}

//  reads the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufIrradiance
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14uBufIrradiance(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->uBufIrradiance;
}

//  writes the data member QRhiBuffer *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufIrradiance
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14uBufIrradiance(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiBuffer *value) {
  self->uBufIrradiance = value;
}

//  reads the data member QSSGSkyIblFaceTargets
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envFaceTargets
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14envFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->envFaceTargets;
}

//  writes the data member QSSGSkyIblFaceTargets
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envFaceTargets
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14envFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QSSGSkyIblFaceTargets *value) {
  self->envFaceTargets = *value;
}

//  reads the data member QSSGSkyIblPrefilterTargets
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTarget
//      s
extern "C" Q_DECL_EXPORT
QSSGSkyIblPrefilterTargets *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache16prefilterTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->prefilterTargets;
}

//  writes the data member QSSGSkyIblPrefilterTargets
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTarget
//      s
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache16prefilterTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QSSGSkyIblPrefilterTargets *value) {
  self->prefilterTargets = *value;
}

//  reads the data member QList<QSSGSkyIblFaceTargets> QSSGRenderSkyMaterialM
//      anager::PrefilterResourceCache::accumPreserveFaceTargets
extern "C" Q_DECL_EXPORT
QList<QSSGSkyIblFaceTargets> *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache24accumPreserveFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->accumPreserveFaceTargets;
}

//  writes the data member QList<QSSGSkyIblFaceTargets> QSSGRenderSkyMaterial
//      Manager::PrefilterResourceCache::accumPreserveFaceTargets
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache24accumPreserveFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QList<QSSGSkyIblFaceTargets> *value) {
  self->accumPreserveFaceTargets = *value;
}

//  reads the data member QList<QSSGSkyIblFaceTargets> QSSGRenderSkyMaterialM
//      anager::PrefilterResourceCache::accumClearFaceTargets
extern "C" Q_DECL_EXPORT
QList<QSSGSkyIblFaceTargets> *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21accumClearFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return &self->accumClearFaceTargets;
}

//  writes the data member QList<QSSGSkyIblFaceTargets> QSSGRenderSkyMaterial
//      Manager::PrefilterResourceCache::accumClearFaceTargets
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21accumClearFaceTargets(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    const QList<QSSGSkyIblFaceTargets> *value) {
  self->accumClearFaceTargets = *value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache8sliceSrb(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->sliceSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache8sliceSrb(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiShaderResourceBindings *value) {
  self->sliceSrb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradianceSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13irradianceSrb(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->irradianceSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradianceSrb
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13irradianceSrb(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiShaderResourceBindings *value) {
  self->irradianceSrb = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envMapPipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14envMapPipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->envMapPipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envMapPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache14envMapPipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiGraphicsPipeline *value) {
  self->envMapPipeline = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::slicePipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13slicePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->slicePipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::slicePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache13slicePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiGraphicsPipeline *value) {
  self->slicePipeline = value;
}

//  reads the data member QRhiGraphicsPipeline * QSSGRenderSkyMaterialManager
//      ::PrefilterResourceCache::normalizeCubePipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21normalizeCubePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->normalizeCubePipeline;
}

//  writes the data member QRhiGraphicsPipeline * QSSGRenderSkyMaterialManage
//      r::PrefilterResourceCache::normalizeCubePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache21normalizeCubePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiGraphicsPipeline *value) {
  self->normalizeCubePipeline = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradiancePipel
//      ine
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18irradiancePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  return self->irradiancePipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradiancePipel
//      ine
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCache18irradiancePipeline(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self,
    QRhiGraphicsPipeline *value) {
  self->irradiancePipeline = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRenderSkyMaterialManager::PrefilterResourceCache::~PrefilterResourceC
//      ache()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager22PrefilterResourceCacheD1Ev(
    QSSGRenderSkyMaterialManager::PrefilterResourceCache *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSkyMaterialManager::PrefilterResourceCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSkyMaterialManager_PrefilterResourceCache() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSkyMaterialManager::PrefilterResourceCache>());
}
