//  Written by hand on 2026-11-25 from
//  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  The private functions that take the private FrameState are written
//  with its full name, QSSGRenderSkyMaterialManager::FrameState, handed
//  as an address.
//  The class is exported, has no virtual function and no Q_OBJECT, so it
//  has no Cute class.
//  Not written: renderEnvironmentCube (takes a std::shared_ptr).
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h>

//  QSSGRenderSkyMaterialManager::QSSGRenderSkyMaterialManager(const QSSGRenderContextInterface &inContext)
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterialManager *ritual_ZN28QSSGRenderSkyMaterialManagerC1ERK26QSSGRenderContextInterface(
    const QSSGRenderContextInterface *inContext) {
  return new QSSGRenderSkyMaterialManager(*inContext);
}

//  QSSGRenderSkyMaterialManager::~QSSGRenderSkyMaterialManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManagerD1Ev(
    QSSGRenderSkyMaterialManager *self) {
  delete self;
}

//  void QSSGRenderSkyMaterialManager::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager22releaseCachedResourcesEv(
    QSSGRenderSkyMaterialManager *self) {
  self->releaseCachedResources();
}

//  QSSGRenderImageTexture QSSGRenderSkyMaterialManager::resolve(QSSGRenderSkyMaterial *settings)
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_ZN28QSSGRenderSkyMaterialManager7resolveEP21QSSGRenderSkyMaterial(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterial *settings) {
  return new QSSGRenderImageTexture(self->resolve(settings));
}

//  bool QSSGRenderSkyMaterialManager::ensureEnvironmentMap(QSSGRenderSkyMaterial *settings)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSSGRenderSkyMaterialManager20ensureEnvironmentMapEP21QSSGRenderSkyMaterial(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterial *settings) {
  return self->ensureEnvironmentMap(settings);
}

//  bool QSSGRenderSkyMaterialManager::computeFrameState(QSSGRenderSkyMaterial *inSky, FrameState &fs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSSGRenderSkyMaterialManager17computeFrameStateEP21QSSGRenderSkyMaterialRNS_10FrameStateE(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterial *inSky,
    QSSGRenderSkyMaterialManager::FrameState *fs) {
  return self->computeFrameState(inSky, *fs);
}

//  bool QSSGRenderSkyMaterialManager::ensureTextures(FrameState &fs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSSGRenderSkyMaterialManager14ensureTexturesERNS_10FrameStateE(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterialManager::FrameState *fs) {
  return self->ensureTextures(*fs);
}

//  void QSSGRenderSkyMaterialManager::deriveCycleState(QSSGRenderSkyMaterial *inSky, FrameState &fs)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager16deriveCycleStateEP21QSSGRenderSkyMaterialRNS_10FrameStateE(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterial *inSky,
    QSSGRenderSkyMaterialManager::FrameState *fs) {
  self->deriveCycleState(inSky, *fs);
}

//  void QSSGRenderSkyMaterialManager::validateAndUpdateCacheKey(const FrameState &fs,
//      QSSGRhiShaderPipeline *envShaderPipelineKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager25validateAndUpdateCacheKeyERKNS_10FrameStateEP21QSSGRhiShaderPipeline(
    QSSGRenderSkyMaterialManager *self,
    const QSSGRenderSkyMaterialManager::FrameState *fs,
    QSSGRhiShaderPipeline *envShaderPipelineKey) {
  self->validateAndUpdateCacheKey(*fs, envShaderPipelineKey);
}

//  bool QSSGRenderSkyMaterialManager::ensureSharedResources(FrameState &fs, QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSSGRenderSkyMaterialManager21ensureSharedResourcesERNS_10FrameStateEP17QRhiCommandBuffer(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterialManager::FrameState *fs,
    QRhiCommandBuffer *cb) {
  return self->ensureSharedResources(*fs, cb);
}

//  void QSSGRenderSkyMaterialManager::runEnvironmentMipChain(const FrameState &fs,
//      QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager22runEnvironmentMipChainERKNS_10FrameStateEP17QRhiCommandBuffer(
    QSSGRenderSkyMaterialManager *self,
    const QSSGRenderSkyMaterialManager::FrameState *fs,
    QRhiCommandBuffer *cb) {
  self->runEnvironmentMipChain(*fs, cb);
}

//  bool QSSGRenderSkyMaterialManager::runPrefilterCycle(QSSGRenderSkyMaterial *inSky,
//      const FrameState &fs, QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *&rub)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSSGRenderSkyMaterialManager17runPrefilterCycleEP21QSSGRenderSkyMaterialRKNS_10FrameStateEP17QRhiCommandBufferRP23QRhiResourceUpdateBatch(
    QSSGRenderSkyMaterialManager *self,
    QSSGRenderSkyMaterial *inSky,
    const QSSGRenderSkyMaterialManager::FrameState *fs,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch **rub) {
  return self->runPrefilterCycle(inSky, *fs, cb, *rub);
}

//  void QSSGRenderSkyMaterialManager::initializeTailMips(const FrameState &fs, QRhiCommandBuffer
//      *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager18initializeTailMipsERKNS_10FrameStateEP17QRhiCommandBuffer(
    QSSGRenderSkyMaterialManager *self,
    const QSSGRenderSkyMaterialManager::FrameState *fs,
    QRhiCommandBuffer *cb) {
  self->initializeTailMips(*fs, cb);
}

//  void QSSGRenderSkyMaterialManager::clearPrefilterCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderSkyMaterialManager19clearPrefilterCacheEv(
    QSSGRenderSkyMaterialManager *self) {
  self->clearPrefilterCache();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>
#include <QtCore/qsize.h>
#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>

//  reads the data member const QSSGRenderContextInterface &
//      QSSGRenderSkyMaterialManager::m_context
extern "C" Q_DECL_EXPORT
const QSSGRenderContextInterface *ritual_get_28QSSGRenderSkyMaterialManager9m_context(
    QSSGRenderSkyMaterialManager *self) {
  return &(self->m_context);
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderSkyMaterialManager::m_skyIblTexture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_28QSSGRenderSkyMaterialManager15m_skyIblTexture(
    QSSGRenderSkyMaterialManager *self) {
  return &self->m_skyIblTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderSkyMaterialManager::m_skyIblTexture
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager15m_skyIblTexture(
    QSSGRenderSkyMaterialManager *self,
    const QSSGRenderImageTexture *value) {
  self->m_skyIblTexture = *value;
}

//  reads the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::m_envCubeMap
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_28QSSGRenderSkyMaterialManager12m_envCubeMap(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_envCubeMap;
}

//  writes the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::m_envCubeMap
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager12m_envCubeMap(
    QSSGRenderSkyMaterialManager *self,
    QRhiTexture *value) {
  self->m_envCubeMap = value;
}

//  reads the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_prefilteredCubeMap;
}

//  writes the data member QRhiTexture *
//      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap(
    QSSGRenderSkyMaterialManager *self,
    QRhiTexture *value) {
  self->m_prefilteredCubeMap = value;
}

//  reads the data member QSize QSSGRenderSkyMaterialManager::m_cubeMapSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_28QSSGRenderSkyMaterialManager13m_cubeMapSize(
    QSSGRenderSkyMaterialManager *self) {
  return &self->m_cubeMapSize;
}

//  writes the data member QSize QSSGRenderSkyMaterialManager::m_cubeMapSize
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager13m_cubeMapSize(
    QSSGRenderSkyMaterialManager *self,
    const QSize *value) {
  self->m_cubeMapSize = *value;
}

//  reads the data member int
//      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_prefilteredMipCount;
}

//  writes the data member int
//      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount(
    QSSGRenderSkyMaterialManager *self,
    int value) {
  self->m_prefilteredMipCount = value;
}

//  reads the data member QList<QRhiTexture *>
//      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
extern "C" Q_DECL_EXPORT
QList<QRhiTexture *> *ritual_get_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators(
    QSSGRenderSkyMaterialManager *self) {
  return &self->m_prefilterAccumulators;
}

//  writes the data member QList<QRhiTexture *>
//      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators(
    QSSGRenderSkyMaterialManager *self,
    const QList<QRhiTexture *> *value) {
  self->m_prefilterAccumulators = *value;
}

//  reads the data member bool
//      QSSGRenderSkyMaterialManager::m_finalizeIblPending
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRenderSkyMaterialManager20m_finalizeIblPending(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_finalizeIblPending;
}

//  writes the data member bool
//      QSSGRenderSkyMaterialManager::m_finalizeIblPending
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager20m_finalizeIblPending(
    QSSGRenderSkyMaterialManager *self,
    bool value) {
  self->m_finalizeIblPending = value;
}

//  reads the data member int
//      QSSGRenderSkyMaterialManager::m_accumulatedSamples
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRenderSkyMaterialManager20m_accumulatedSamples(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_accumulatedSamples;
}

//  writes the data member int
//      QSSGRenderSkyMaterialManager::m_accumulatedSamples
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager20m_accumulatedSamples(
    QSSGRenderSkyMaterialManager *self,
    int value) {
  self->m_accumulatedSamples = value;
}

//  reads the data member int
//      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_accumIblSampleCount;
}

//  writes the data member int
//      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount(
    QSSGRenderSkyMaterialManager *self,
    int value) {
  self->m_accumIblSampleCount = value;
}

//  reads the data member bool
//      QSSGRenderSkyMaterialManager::m_haveConvergedResult
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRenderSkyMaterialManager21m_haveConvergedResult(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_haveConvergedResult;
}

//  writes the data member bool
//      QSSGRenderSkyMaterialManager::m_haveConvergedResult
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager21m_haveConvergedResult(
    QSSGRenderSkyMaterialManager *self,
    bool value) {
  self->m_haveConvergedResult = value;
}

//  reads the data member bool
//      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialized(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_envTailMipsInitialized;
}

//  writes the data member bool
//      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialized(
    QSSGRenderSkyMaterialManager *self,
    bool value) {
  self->m_envTailMipsInitialized = value;
}

//  reads the data member bool
//      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsInitialized(
    QSSGRenderSkyMaterialManager *self) {
  return self->m_prefilteredTailMipsInitialized;
}

//  writes the data member bool
//      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsInitialized(
    QSSGRenderSkyMaterialManager *self,
    bool value) {
  self->m_prefilteredTailMipsInitialized = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member PrefilterResourceCache
//      QSSGRenderSkyMaterialManager::m_cache
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterialManager::PrefilterResourceCache *ritual_get_28QSSGRenderSkyMaterialManager7m_cache(
    QSSGRenderSkyMaterialManager *self) {
  return &self->m_cache;
}

//  writes the data member PrefilterResourceCache
//      QSSGRenderSkyMaterialManager::m_cache
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderSkyMaterialManager7m_cache(
    QSSGRenderSkyMaterialManager *self,
    const QSSGRenderSkyMaterialManager::PrefilterResourceCache *value) {
  self->m_cache = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSkyMaterialManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSkyMaterialManager() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSkyMaterialManager>());
}
