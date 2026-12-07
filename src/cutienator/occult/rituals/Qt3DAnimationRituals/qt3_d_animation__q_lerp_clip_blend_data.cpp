//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qlerpclipblend_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qlerpclipblend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QLerpClipBlendData::~QLerpClipBlendData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QLerpClipBlendDataD1Ev(
    Qt3DAnimation::QLerpClipBlendData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QLerpClipBlendData *ritual_ZN13Qt3DAnimation18QLerpClipBlendDataC1Ev() {
  return new Qt3DAnimation::QLerpClipBlendData();
}

//  Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData(const
//      Qt3DAnimation::QLerpClipBlendData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QLerpClipBlendData *ritual_ZN13Qt3DAnimation18QLerpClipBlendDataC1ERKS0_(
    const Qt3DAnimation::QLerpClipBlendData *other) {
  return new Qt3DAnimation::QLerpClipBlendData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QLerpClipBlendData::startClipId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation18QLerpClipBlendData11startClipId(
    Qt3DAnimation::QLerpClipBlendData *self) {
  return &self->startClipId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QLerpClipBlendData::startClipId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation18QLerpClipBlendData11startClipId(
    Qt3DAnimation::QLerpClipBlendData *self,
    const Qt3DCore::QNodeId *value) {
  self->startClipId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QLerpClipBlendData::endClipId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation18QLerpClipBlendData9endClipId(
    Qt3DAnimation::QLerpClipBlendData *self) {
  return &self->endClipId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QLerpClipBlendData::endClipId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation18QLerpClipBlendData9endClipId(
    Qt3DAnimation::QLerpClipBlendData *self,
    const Qt3DCore::QNodeId *value) {
  self->endClipId = *value;
}

//  reads the data member float
//      Qt3DAnimation::QLerpClipBlendData::blendFactor
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation18QLerpClipBlendData11blendFactor(
    Qt3DAnimation::QLerpClipBlendData *self) {
  return self->blendFactor;
}

//  writes the data member float
//      Qt3DAnimation::QLerpClipBlendData::blendFactor
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation18QLerpClipBlendData11blendFactor(
    Qt3DAnimation::QLerpClipBlendData *self,
    float value) {
  self->blendFactor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QLerpClipBlendData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QLerpClipBlendData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QLerpClipBlendData>());
}
