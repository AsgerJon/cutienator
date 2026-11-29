//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qskeleton_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qskeleton_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QSkeletonData::~QSkeletonData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore13QSkeletonDataD1Ev(Qt3DCore::QSkeletonData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DCore::QSkeletonData::QSkeletonData()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonData *ritual_ZN8Qt3DCore13QSkeletonDataC1Ev() {
  return new Qt3DCore::QSkeletonData();
}

//  Qt3DCore::QSkeletonData::QSkeletonData(const Qt3DCore::QSkeletonData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonData *ritual_ZN8Qt3DCore13QSkeletonDataC1ERKS0_(
    const Qt3DCore::QSkeletonData *other) {
  return new Qt3DCore::QSkeletonData(*other);
}

//  reads the data member QNodeId Qt3DCore::QSkeletonData::rootJointId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore13QSkeletonData11rootJointId(
    Qt3DCore::QSkeletonData *self) {
  return &self->rootJointId;
}

//  writes the data member QNodeId Qt3DCore::QSkeletonData::rootJointId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QSkeletonData11rootJointId(
    Qt3DCore::QSkeletonData *self,
    const Qt3DCore::QNodeId *value) {
  self->rootJointId = *value;
}
