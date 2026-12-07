//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationclip_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qanimationclip_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QAnimationClipChangeData::~QAnimationClipChangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataD1Ev(
    Qt3DAnimation::QAnimationClipChangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DAnimation/qanimationclipdata.h>

//  Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipChangeData *ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataC1Ev() {
  return new Qt3DAnimation::QAnimationClipChangeData();
}

//  Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData(const
//      Qt3DAnimation::QAnimationClipChangeData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipChangeData *ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataC1ERKS0_(
    const Qt3DAnimation::QAnimationClipChangeData *other) {
  return new Qt3DAnimation::QAnimationClipChangeData(*other);
}

//  reads the data member QAnimationClipData
//      Qt3DAnimation::QAnimationClipChangeData::clipData
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData *ritual_get_13Qt3DAnimation24QAnimationClipChangeData8clipData(
    Qt3DAnimation::QAnimationClipChangeData *self) {
  return &self->clipData;
}

//  writes the data member QAnimationClipData
//      Qt3DAnimation::QAnimationClipChangeData::clipData
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation24QAnimationClipChangeData8clipData(
    Qt3DAnimation::QAnimationClipChangeData *self,
    const Qt3DAnimation::QAnimationClipData *value) {
  self->clipData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAnimationClipChangeData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAnimationClipChangeData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAnimationClipChangeData>());
}
