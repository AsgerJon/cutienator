//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qarmature_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qarmature_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QArmatureData::~QArmatureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore13QArmatureDataD1Ev(Qt3DCore::QArmatureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DCore::QArmatureData::QArmatureData()
extern "C" Q_DECL_EXPORT
Qt3DCore::QArmatureData *ritual_ZN8Qt3DCore13QArmatureDataC1Ev() {
  return new Qt3DCore::QArmatureData();
}

//  Qt3DCore::QArmatureData::QArmatureData(const Qt3DCore::QArmatureData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QArmatureData *ritual_ZN8Qt3DCore13QArmatureDataC1ERKS0_(
    const Qt3DCore::QArmatureData *other) {
  return new Qt3DCore::QArmatureData(*other);
}

//  reads the data member QNodeId Qt3DCore::QArmatureData::skeletonId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore13QArmatureData10skeletonId(
    Qt3DCore::QArmatureData *self) {
  return &self->skeletonId;
}

//  writes the data member QNodeId Qt3DCore::QArmatureData::skeletonId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QArmatureData10skeletonId(
    Qt3DCore::QArmatureData *self,
    const Qt3DCore::QNodeId *value) {
  self->skeletonId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QArmatureData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QArmatureData() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QArmatureData>());
}
