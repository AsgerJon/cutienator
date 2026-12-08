//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermotionvectormap_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermotionvectormap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderMotionVectorMap::MotionResultData::~MotionResultData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataD1Ev(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>

//  QSSGRenderMotionVectorMap::MotionResultData::MotionResultData()
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap::MotionResultData *ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataC1Ev() {
  return new QSSGRenderMotionVectorMap::MotionResultData();
}

//  QSSGRenderMotionVectorMap::MotionResultData::MotionResultData(const
//      QSSGRenderMotionVectorMap::MotionResultData &other)
extern "C" Q_DECL_EXPORT
QSSGRenderMotionVectorMap::MotionResultData *ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataC1ERKS0_(
    const QSSGRenderMotionVectorMap::MotionResultData *other) {
  return new QSSGRenderMotionVectorMap::MotionResultData(*other);
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevModelViewProjection
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData23prevModelViewProjection(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevModelViewProjection;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevModelViewProjection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData23prevModelViewProjection(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QMatrix4x4 *value) {
  self->prevModelViewProjection = *value;
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData17prevInstanceLocal(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevInstanceLocal;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData17prevInstanceLocal(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QMatrix4x4 *value) {
  self->prevInstanceLocal = *value;
}

//  reads the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData18prevInstanceGlobal(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevInstanceGlobal;
}

//  writes the data member QMatrix4x4
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData18prevInstanceGlobal(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QMatrix4x4 *value) {
  self->prevInstanceGlobal = *value;
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData15prevBoneTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevBoneTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData15prevBoneTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QSSGRenderImageTexture *value) {
  self->prevBoneTexture = *value;
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData19prevInstanceTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevInstanceTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData19prevInstanceTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QSSGRenderImageTexture *value) {
  self->prevInstanceTexture = *value;
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::currentMorphWeightTextur
//      e
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData25currentMorphWeightTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->currentMorphWeightTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::currentMorphWeightTextur
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData25currentMorphWeightTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QSSGRenderImageTexture *value) {
  self->currentMorphWeightTexture = *value;
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevMorphWeightTexture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_25QSSGRenderMotionVectorMap16MotionResultData22prevMorphWeightTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self) {
  return &self->prevMorphWeightTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderMotionVectorMap::MotionResultData::prevMorphWeightTexture
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderMotionVectorMap16MotionResultData22prevMorphWeightTexture(
    QSSGRenderMotionVectorMap::MotionResultData *self,
    const QSSGRenderImageTexture *value) {
  self->prevMorphWeightTexture = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderMotionVectorMap::MotionResultData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderMotionVectorMap_MotionResultData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderMotionVectorMap::MotionResultData>());
}
