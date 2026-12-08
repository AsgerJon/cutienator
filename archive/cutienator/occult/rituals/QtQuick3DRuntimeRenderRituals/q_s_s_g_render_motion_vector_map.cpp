//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermotionvectormap_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermotionvectormap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderMotionVectorMap::QSSGRenderMotionVectorMap(const
//      QSSGRenderContextInterface &inContext)
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap *ritual_ZN25QSSGRenderMotionVectorMapC1ERK26QSSGRenderContextInterface(
    const QSSGRenderContextInterface *inContext) {
  return new QSSGRenderMotionVectorMap(*inContext);
}

//  QSSGRenderMotionVectorMap::~QSSGRenderMotionVectorMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMapD1Ev(
    QSSGRenderMotionVectorMap *self) {
  delete self;
}

//  void QSSGRenderMotionVectorMap::endFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap8endFrameEv(
    QSSGRenderMotionVectorMap *self) {
  self->endFrame();
}

//  MotionResultData QSSGRenderMotionVectorMap::trackMotionData(const void
//      *modelKey, const QMatrix4x4 &currentModelViewProjection, const
//      QMatrix4x4 &currentInstanceLocal, const QMatrix4x4
//      &currentInstanceGlobal, QSSGRenderTextureData
//      *currentBoneTextureData, QSSGRenderInstanceTable
//      *currentInstanceTable, const QVector<float> &currentMorphWeights)
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap::MotionResultData *ritual_ZN25QSSGRenderMotionVectorMap15trackMotionDataEPKvRK10QMatrix4x4S4_S4_P21QSSGRenderTextureDataP23QSSGRenderInstanceTableRK5QListIfE(
    QSSGRenderMotionVectorMap *self,
    const void *modelKey,
    const QMatrix4x4 *currentModelViewProjection,
    const QMatrix4x4 *currentInstanceLocal,
    const QMatrix4x4 *currentInstanceGlobal,
    QSSGRenderTextureData *currentBoneTextureData,
    QSSGRenderInstanceTable *currentInstanceTable,
    const QVector<float> *currentMorphWeights) {
  return new QSSGRenderMotionVectorMap::MotionResultData(
      self->trackMotionData(
          modelKey,
          *currentModelViewProjection,
          *currentInstanceLocal,
          *currentInstanceGlobal,
          currentBoneTextureData,
          currentInstanceTable,
          *currentMorphWeights));
}

//  void QSSGRenderMotionVectorMap::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap22releaseCachedResourcesEv(
    QSSGRenderMotionVectorMap *self) {
  self->releaseCachedResources();
}

//  void QSSGRenderMotionVectorMap::cleanupStaleEntries()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap19cleanupStaleEntriesEv(
    QSSGRenderMotionVectorMap *self) {
  self->cleanupStaleEntries();
}

//  void QSSGRenderMotionVectorMap::releaseEntryResources(MotionStoreData
//      &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap21releaseEntryResourcesERNS_15MotionStoreDataE(
    QSSGRenderMotionVectorMap *self,
    QSSGRenderMotionVectorMap::MotionStoreData *entry) {
  self->releaseEntryResources(*entry);
}

//  QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::loadAndReleaseIfNeeded(const
//      std::shared_ptr<QSSGRenderTextureData> &textureData, QSize lastSize)
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_ZN25QSSGRenderMotionVectorMap22loadAndReleaseIfNeededERKSt10shared_ptrI21QSSGRenderTextureDataE5QSize(
    QSSGRenderMotionVectorMap *self,
    const std::shared_ptr<QSSGRenderTextureData> *textureData,
    const QSize *lastSize) {
  return new QSSGRenderImageTexture(
      self->loadAndReleaseIfNeeded(
          *textureData,
          *lastSize));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QSSGRenderContextInterface &
//      QSSGRenderMotionVectorMap::m_context
extern "C" Q_DECL_EXPORT
const QSSGRenderContextInterface *ritual_get_25QSSGRenderMotionVectorMap9m_context(
    QSSGRenderMotionVectorMap *self) {
  return &(self->m_context);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h>

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_get_QSSGRenderMotionVectorMap__ssp_QSSGRenderTextureData(
    std::shared_ptr<QSSGRenderTextureData> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_share_QSSGRenderMotionVectorMap__ssp_QSSGRenderTextureData(
    QSSGRenderTextureData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self);
}

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderMotionVectorMap__ssp_QSSGRenderTextureData(
    std::shared_ptr<QSSGRenderTextureData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderMotionVectorMap, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderMotionVectorMap() {
  return new QMetaType(QMetaType::fromType<QSSGRenderMotionVectorMap>());
}
