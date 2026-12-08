//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qadditiveclipblend_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qadditiveclipblend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QAdditiveClipBlendData::~QAdditiveClipBlendData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataD1Ev(
    Qt3DAnimation::QAdditiveClipBlendData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAdditiveClipBlendData *ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataC1Ev() {
  return new Qt3DAnimation::QAdditiveClipBlendData();
}

//  Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData(const
//      Qt3DAnimation::QAdditiveClipBlendData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAdditiveClipBlendData *ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataC1ERKS0_(
    const Qt3DAnimation::QAdditiveClipBlendData *other) {
  return new Qt3DAnimation::QAdditiveClipBlendData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAdditiveClipBlendData::baseClipId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation22QAdditiveClipBlendData10baseClipId(
    Qt3DAnimation::QAdditiveClipBlendData *self) {
  return &self->baseClipId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAdditiveClipBlendData::baseClipId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAdditiveClipBlendData10baseClipId(
    Qt3DAnimation::QAdditiveClipBlendData *self,
    const Qt3DCore::QNodeId *value) {
  self->baseClipId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAdditiveClipBlendData::additiveClipId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation22QAdditiveClipBlendData14additiveClipId(
    Qt3DAnimation::QAdditiveClipBlendData *self) {
  return &self->additiveClipId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAdditiveClipBlendData::additiveClipId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAdditiveClipBlendData14additiveClipId(
    Qt3DAnimation::QAdditiveClipBlendData *self,
    const Qt3DCore::QNodeId *value) {
  self->additiveClipId = *value;
}

//  reads the data member float
//      Qt3DAnimation::QAdditiveClipBlendData::additiveFactor
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation22QAdditiveClipBlendData14additiveFactor(
    Qt3DAnimation::QAdditiveClipBlendData *self) {
  return self->additiveFactor;
}

//  writes the data member float
//      Qt3DAnimation::QAdditiveClipBlendData::additiveFactor
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAdditiveClipBlendData14additiveFactor(
    Qt3DAnimation::QAdditiveClipBlendData *self,
    float value) {
  self->additiveFactor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAdditiveClipBlendData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAdditiveClipBlendData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAdditiveClipBlendData>());
}
