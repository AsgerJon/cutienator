//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
//  Qt 6.12.0. Edited by hand on 2026-11-25: added by hand, rituals for
//  functions the generator leaves out: 1. Kept as it is when the generator
//  runs again.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qqsbcollection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QByteArray>
#include <QtCore/QFlags>

//  QSSGRhiShaderPipelinePtr QSSGShaderCache::loadBuiltinUncached(const
//      QByteArray &inKey, int viewCount, QSSGRhiShaderPipeline::StageFlags
//      vertexStageFlags)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN15QSSGShaderCache19loadBuiltinUncachedERK10QByteArrayi6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEE(
    QSSGShaderCache *self,
    const QByteArray *inKey,
    int viewCount,
    int vertexStageFlags) {
  return new QSSGRhiShaderPipelinePtr(
      self->loadBuiltinUncached(
          *inKey,
          viewCount,
          QFlags<QSSGRhiShaderPipeline::StageFlag>::fromInt(vertexStageFlags)));
}

//  void QSSGShaderCache::addShaderPreprocessor(QByteArray &str, const
//      QByteArray &inKey, ShaderType shaderType, const QSSGShaderFeatures
//      &inFeatures, const QSSGUserShaderAugmentation &shaderAugmentation,
//      int viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGShaderCache21addShaderPreprocessorER10QByteArrayRKS0_NS_10ShaderTypeERK18QSSGShaderFeaturesRK26QSSGUserShaderAugmentationi(
    QSSGShaderCache *self,
    QByteArray *str,
    const QByteArray *inKey,
    QSSGShaderCache::ShaderType shaderType,
    const QSSGShaderFeatures *inFeatures,
    const QSSGUserShaderAugmentation *shaderAugmentation,
    int viewCount) {
  self->addShaderPreprocessor(
      *str,
      *inKey,
      shaderType,
      *inFeatures,
      *shaderAugmentation,
      viewCount);
}

//  QSSGShaderCache::~QSSGShaderCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGShaderCacheD1Ev(QSSGShaderCache *self) {
  delete self;
}

//  QSSGRhiContext &QSSGShaderCache::rhiContext()
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_ZN15QSSGShaderCache10rhiContextEv(
    QSSGShaderCache *self) {
  return &(self->rhiContext());
}

//  void QSSGShaderCache::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGShaderCache22releaseCachedResourcesEv(
    QSSGShaderCache *self) {
  self->releaseCachedResources();
}

//  QQsbInMemoryCollection &QSSGShaderCache::persistentShaderBakingCache()
extern "C" Q_DECL_EXPORT
QQsbInMemoryCollection *ritual_ZN15QSSGShaderCache27persistentShaderBakingCacheEv(
    QSSGShaderCache *self) {
  return &(self->persistentShaderBakingCache());
}

//  QSSGRhiShaderPipelinePtr QSSGShaderCache::tryGetRhiShaderPipeline(const
//      QByteArray &inKey, const QSSGShaderFeatures &inFeatures)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN15QSSGShaderCache23tryGetRhiShaderPipelineERK10QByteArrayRK18QSSGShaderFeatures(
    QSSGShaderCache *self,
    const QByteArray *inKey,
    const QSSGShaderFeatures *inFeatures) {
  return new QSSGRhiShaderPipelinePtr(
      self->tryGetRhiShaderPipeline(
          *inKey,
          *inFeatures));
}

//  QSSGRhiShaderPipelinePtr
//      QSSGShaderCache::tryNewPipelineFromPersistentCache(const QByteArray
//      &qsbcKey, const QByteArray &inKey, const QSSGShaderFeatures
//      &inFeatures, QSSGRhiShaderPipeline::StageFlags stageFlags)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN15QSSGShaderCache33tryNewPipelineFromPersistentCacheERK10QByteArrayS2_RK18QSSGShaderFeatures6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEE(
    QSSGShaderCache *self,
    const QByteArray *qsbcKey,
    const QByteArray *inKey,
    const QSSGShaderFeatures *inFeatures,
    int stageFlags) {
  return new QSSGRhiShaderPipelinePtr(
      self->tryNewPipelineFromPersistentCache(
          *qsbcKey,
          *inKey,
          *inFeatures,
          QFlags<QSSGRhiShaderPipeline::StageFlag>::fromInt(stageFlags)));
}

//  QSSGRhiShaderPipelinePtr
//      QSSGShaderCache::newPipelineFromPregenerated(const QByteArray &inKey,
//      const QSSGShaderFeatures &inFeatures, QQsbCollection::Entry entry,
//      const QSSGRenderGraphObject &obj, QSSGRhiShaderPipeline::StageFlags
//      stageFlags)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN15QSSGShaderCache27newPipelineFromPregeneratedERK10QByteArrayRK18QSSGShaderFeaturesN14QQsbCollection5EntryERK21QSSGRenderGraphObject6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEE(
    QSSGShaderCache *self,
    const QByteArray *inKey,
    const QSSGShaderFeatures *inFeatures,
    const QQsbCollection::Entry *entry,
    const QSSGRenderGraphObject *obj,
    int stageFlags) {
  return new QSSGRhiShaderPipelinePtr(
      self->newPipelineFromPregenerated(
          *inKey,
          *inFeatures,
          *entry,
          *obj,
          QFlags<QSSGRhiShaderPipeline::StageFlag>::fromInt(stageFlags)));
}

//  QSSGRhiShaderPipelinePtr QSSGShaderCache::compileForRhi(const QByteArray
//      &inKey, const QByteArray &inVert, const QByteArray &inFrag, const
//      QSSGShaderFeatures &inFeatures, QSSGRhiShaderPipeline::StageFlags
//      stageFlags, const QSSGUserShaderAugmentation &shaderAugmentation, int
//      viewCount, bool perTargetCompilation)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN15QSSGShaderCache13compileForRhiERK10QByteArrayS2_S2_RK18QSSGShaderFeatures6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEERK26QSSGUserShaderAugmentationib(
    QSSGShaderCache *self,
    const QByteArray *inKey,
    const QByteArray *inVert,
    const QByteArray *inFrag,
    const QSSGShaderFeatures *inFeatures,
    int stageFlags,
    const QSSGUserShaderAugmentation *shaderAugmentation,
    int viewCount,
    bool perTargetCompilation) {
  return new QSSGRhiShaderPipelinePtr(
      self->compileForRhi(
          *inKey,
          *inVert,
          *inFrag,
          *inFeatures,
          QFlags<QSSGRhiShaderPipeline::StageFlag>::fromInt(stageFlags),
          *shaderAugmentation,
          viewCount,
          perTargetCompilation));
}

//  QSSGBuiltInRhiShaderCache &QSSGShaderCache::getBuiltInRhiShaders()
extern "C" Q_DECL_EXPORT
QSSGBuiltInRhiShaderCache *ritual_ZN15QSSGShaderCache20getBuiltInRhiShadersEv(
    QSSGShaderCache *self) {
  return &(self->getBuiltInRhiShaders());
}

//  QByteArray QSSGShaderCache::resourceFolder()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QSSGShaderCache14resourceFolderEv() {
  return new QByteArray(QSSGShaderCache::resourceFolder());
}

//  QByteArray QSSGShaderCache::shaderCollectionFile()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QSSGShaderCache20shaderCollectionFileEv() {
  return new QByteArray(QSSGShaderCache::shaderCollectionFile());
}

//  QByteArray QSSGShaderCache::particleShaderCollectionFile()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QSSGShaderCache28particleShaderCollectionFileEv() {
  return new QByteArray(QSSGShaderCache::particleShaderCollectionFile());
}

//  void QSSGShaderCache::initBakerForPersistentUse(QShaderBaker *baker, QRhi
//      *rhi)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGShaderCache25initBakerForPersistentUseEP12QShaderBakerP4QRhi(
    QShaderBaker *baker,
    QRhi *rhi) {
  QSSGShaderCache::initBakerForPersistentUse(baker, rhi);
}

//  a QSSGRhiShaderPipelinePtr a ritual of QSSGShaderCache gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGShaderCache__QSSGRhiShaderPipelinePtr(
    QSSGRhiShaderPipelinePtr *self) {
  delete self;
}

//  QSSGShaderCache::QSSGShaderCache(QSSGRhiContext &ctx, const InitBakerFunc
//      initBakeFn)
extern "C" Q_DECL_EXPORT
QSSGShaderCache *ritual_ZN15QSSGShaderCacheC1ER14QSSGRhiContextPFvP12QShaderBakerP4QRhiE(
    QSSGRhiContext *ctx,
    void *initBakeFn) {
  return new QSSGShaderCache(
      *ctx, reinterpret_cast<QSSGShaderCache::InitBakerFunc>(initBakeFn));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QSSGRhiContext & QSSGShaderCache::m_rhiContext
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_get_15QSSGShaderCache12m_rhiContext(
    QSSGShaderCache *self) {
  return &(self->m_rhiContext);
}

//  reads the data member QByteArray QSSGShaderCache::m_insertStr
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QSSGShaderCache11m_insertStr(
    QSSGShaderCache *self) {
  return &self->m_insertStr;
}

//  writes the data member QByteArray QSSGShaderCache::m_insertStr
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderCache11m_insertStr(
    QSSGShaderCache *self,
    const QByteArray *value) {
  self->m_insertStr = *value;
}

//  reads the data member QByteArray QSSGShaderCache::m_cacheKeyStr
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QSSGShaderCache13m_cacheKeyStr(
    QSSGShaderCache *self) {
  return &self->m_cacheKeyStr;
}

//  writes the data member QByteArray QSSGShaderCache::m_cacheKeyStr
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderCache13m_cacheKeyStr(
    QSSGShaderCache *self,
    const QByteArray *value) {
  self->m_cacheKeyStr = *value;
}

//  reads the data member InitBakerFunc QSSGShaderCache::m_initBaker
extern "C" Q_DECL_EXPORT
void *ritual_get_15QSSGShaderCache11m_initBaker(QSSGShaderCache *self) {
  return reinterpret_cast<void *>(self->m_initBaker);
}

//  writes the data member InitBakerFunc QSSGShaderCache::m_initBaker
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderCache11m_initBaker(
    QSSGShaderCache *self,
    void *value) {
  self->m_initBaker = reinterpret_cast<QSSGShaderCache::InitBakerFunc>(value);
}

//  reads the data member QString
//      QSSGShaderCache::m_persistentShaderStorageFileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSSGShaderCache33m_persistentShaderStorageFileName(
    QSSGShaderCache *self) {
  return new QString(self->m_persistentShaderStorageFileName);
}

//  writes the data member QString
//      QSSGShaderCache::m_persistentShaderStorageFileName
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderCache33m_persistentShaderStorageFileName(
    QSSGShaderCache *self,
    const QString *value) {
  self->m_persistentShaderStorageFileName = *value;
}

//  reads the data member QSSGBuiltInRhiShaderCache
//      QSSGShaderCache::m_builtInShaders
extern "C" Q_DECL_EXPORT
QSSGBuiltInRhiShaderCache *ritual_get_15QSSGShaderCache16m_builtInShaders(
    QSSGShaderCache *self) {
  return &self->m_builtInShaders;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderCache() {
  return new QMetaType(QMetaType::fromType<QSSGShaderCache>());
}
