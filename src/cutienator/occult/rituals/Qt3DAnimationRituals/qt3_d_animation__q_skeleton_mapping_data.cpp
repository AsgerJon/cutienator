//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qskeletonmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qskeletonmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QSkeletonMappingData::~QSkeletonMappingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QSkeletonMappingDataD1Ev(
    Qt3DAnimation::QSkeletonMappingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QSkeletonMappingData *ritual_ZN13Qt3DAnimation20QSkeletonMappingDataC1Ev() {
  return new Qt3DAnimation::QSkeletonMappingData();
}

//  Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData(const
//      Qt3DAnimation::QSkeletonMappingData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QSkeletonMappingData *ritual_ZN13Qt3DAnimation20QSkeletonMappingDataC1ERKS0_(
    const Qt3DAnimation::QSkeletonMappingData *other) {
  return new Qt3DAnimation::QSkeletonMappingData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QSkeletonMappingData::skeletonId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation20QSkeletonMappingData10skeletonId(
    Qt3DAnimation::QSkeletonMappingData *self) {
  return &self->skeletonId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QSkeletonMappingData::skeletonId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QSkeletonMappingData10skeletonId(
    Qt3DAnimation::QSkeletonMappingData *self,
    const Qt3DCore::QNodeId *value) {
  self->skeletonId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QSkeletonMappingData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QSkeletonMappingData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QSkeletonMappingData>());
}
