//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qblendedclipanimator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qblendedclipanimator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QBlendedClipAnimatorData::~QBlendedClipAnimatorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataD1Ev(
    Qt3DAnimation::QBlendedClipAnimatorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QBlendedClipAnimatorData *ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataC1Ev() {
  return new Qt3DAnimation::QBlendedClipAnimatorData();
}

//  Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData(const
//      Qt3DAnimation::QBlendedClipAnimatorData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QBlendedClipAnimatorData *ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataC1ERKS0_(
    const Qt3DAnimation::QBlendedClipAnimatorData *other) {
  return new Qt3DAnimation::QBlendedClipAnimatorData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation24QBlendedClipAnimatorData15blendTreeRootId(
    Qt3DAnimation::QBlendedClipAnimatorData *self) {
  return &self->blendTreeRootId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation24QBlendedClipAnimatorData15blendTreeRootId(
    Qt3DAnimation::QBlendedClipAnimatorData *self,
    const Qt3DCore::QNodeId *value) {
  self->blendTreeRootId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QBlendedClipAnimatorData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QBlendedClipAnimatorData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QBlendedClipAnimatorData>());
}
