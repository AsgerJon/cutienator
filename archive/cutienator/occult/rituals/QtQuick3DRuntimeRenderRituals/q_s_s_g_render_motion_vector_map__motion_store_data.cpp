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

//  QSSGRenderMotionVectorMap::MotionStoreData::MotionStoreData()
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap::MotionStoreData *ritual_ZN25QSSGRenderMotionVectorMap15MotionStoreDataC1Ev() {
  return new QSSGRenderMotionVectorMap::MotionStoreData();
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevModelViewProjection
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData23prevModelViewProjection(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->prevModelViewProjection;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevModelViewProjection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData23prevModelViewProjection(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QMatrix4x4 *value) {
  self->prevModelViewProjection = *value;
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData17prevInstanceLocal(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->prevInstanceLocal;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData17prevInstanceLocal(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QMatrix4x4 *value) {
  self->prevInstanceLocal = *value;
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData18prevInstanceGlobal(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->prevInstanceGlobal;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData18prevInstanceGlobal(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QMatrix4x4 *value) {
  self->prevInstanceGlobal = *value;
}

//  reads the data member QSize
//      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevBoneTextureDataSi
//      ze
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData27lastPrevBoneTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->lastPrevBoneTextureDataSize;
}

//  writes the data member QSize
//      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevBoneTextureDataSi
//      ze
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData27lastPrevBoneTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QSize *value) {
  self->lastPrevBoneTextureDataSize = *value;
}

//  reads the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::l
//      astPrevInstanceTextureDataSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData31lastPrevInstanceTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->lastPrevInstanceTextureDataSize;
}

//  writes the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::
//      lastPrevInstanceTextureDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData31lastPrevInstanceTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QSize *value) {
  self->lastPrevInstanceTextureDataSize = *value;
}

//  reads the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::l
//      astPrevMorphWeightTextureDataSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData34lastPrevMorphWeightTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->lastPrevMorphWeightTextureDataSize;
}

//  writes the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::
//      lastPrevMorphWeightTextureDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData34lastPrevMorphWeightTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QSize *value) {
  self->lastPrevMorphWeightTextureDataSize = *value;
}

//  reads the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::l
//      astCurrentMorphWeightTextureDataSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData37lastCurrentMorphWeightTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->lastCurrentMorphWeightTextureDataSize;
}

//  writes the data member QSize QSSGRenderMotionVectorMap::MotionStoreData::
//      lastCurrentMorphWeightTextureDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData37lastCurrentMorphWeightTextureDataSize(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QSize *value) {
  self->lastCurrentMorphWeightTextureDataSize = *value;
}

//  reads the data member int
//      QSSGRenderMotionVectorMap::MotionStoreData::frameAge
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData8frameAge(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return self->frameAge;
}

//  writes the data member int
//      QSSGRenderMotionVectorMap::MotionStoreData::frameAge
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData8frameAge(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    int value) {
  self->frameAge = value;
}

//  reads the data member bool
//      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData16visitedThisFrame(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return self->visitedThisFrame;
}

//  writes the data member bool
//      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData16visitedThisFrame(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    bool value) {
  self->visitedThisFrame = value;
}

//  reads the data member MotionResultData
//      QSSGRenderMotionVectorMap::MotionStoreData::cachedResult
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap::MotionResultData *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData12cachedResult(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return &self->cachedResult;
}

//  writes the data member MotionResultData
//      QSSGRenderMotionVectorMap::MotionStoreData::cachedResult
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData12cachedResult(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const QSSGRenderMotionVectorMap::MotionResultData *value) {
  self->cachedResult = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRenderMotionVectorMap::MotionStoreData::~MotionStoreData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap15MotionStoreDataD1Ev(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h>

//  reads the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevBoneTextureData
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData19prevBoneTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self->prevBoneTextureData);
}

//  writes the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevBoneTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData19prevBoneTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const std::shared_ptr<QSSGRenderTextureData> *value) {
  self->prevBoneTextureData = value ? *value : std::shared_ptr<QSSGRenderTextureData>();
}

//  reads the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceTextureData
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData23prevInstanceTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self->prevInstanceTextureData);
}

//  writes the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData23prevInstanceTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const std::shared_ptr<QSSGRenderTextureData> *value) {
  self->prevInstanceTextureData = value ? *value : std::shared_ptr<QSSGRenderTextureData>();
}

//  reads the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::currentMorphWeightTexture
//      Data
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData29currentMorphWeightTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self->currentMorphWeightTextureData);
}

//  writes the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::currentMorphWeightTexture
//      Data
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData29currentMorphWeightTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const std::shared_ptr<QSSGRenderTextureData> *value) {
  self->currentMorphWeightTextureData = value ? *value : std::shared_ptr<QSSGRenderTextureData>();
}

//  reads the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevMorphWeightTextureDat
//      a
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData26prevMorphWeightTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self->prevMorphWeightTextureData);
}

//  writes the data member std::shared_ptr<QSSGRenderTextureData>
//      QSSGRenderMotionVectorMap::MotionStoreData::prevMorphWeightTextureDat
//      a
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData26prevMorphWeightTextureData(
    QSSGRenderMotionVectorMap::MotionStoreData *self,
    const std::shared_ptr<QSSGRenderTextureData> *value) {
  self->prevMorphWeightTextureData = value ? *value : std::shared_ptr<QSSGRenderTextureData>();
}

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_get_QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTextureData(
    std::shared_ptr<QSSGRenderTextureData> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderTextureData> *ritual_share_QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTextureData(
    QSSGRenderTextureData *self) {
  return new std::shared_ptr<QSSGRenderTextureData>(self);
}

//  a std::shared_ptr<QSSGRenderTextureData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTextureData(
    std::shared_ptr<QSSGRenderTextureData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderMotionVectorMap::MotionStoreData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderMotionVectorMap_MotionStoreData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderMotionVectorMap::MotionStoreData>());
}
