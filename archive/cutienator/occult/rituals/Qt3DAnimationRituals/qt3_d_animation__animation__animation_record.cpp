//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::AnimationRecord::~AnimationRecord()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation15AnimationRecordD1Ev(
    Qt3DAnimation::Animation::AnimationRecord *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::AnimationRecord::AnimationRecord()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationRecord *ritual_ZN13Qt3DAnimation9Animation15AnimationRecordC1Ev() {
  return new Qt3DAnimation::Animation::AnimationRecord();
}

//  Qt3DAnimation::Animation::AnimationRecord::AnimationRecord(const
//      Qt3DAnimation::Animation::AnimationRecord &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationRecord *ritual_ZN13Qt3DAnimation9Animation15AnimationRecordC1ERKS1_(
    const Qt3DAnimation::Animation::AnimationRecord *other) {
  return new Qt3DAnimation::Animation::AnimationRecord(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::AnimationRecord::animatorId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation9Animation15AnimationRecord10animatorId(
    Qt3DAnimation::Animation::AnimationRecord *self) {
  return &self->animatorId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::AnimationRecord::animatorId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord10animatorId(
    Qt3DAnimation::Animation::AnimationRecord *self,
    const Qt3DCore::QNodeId *value) {
  self->animatorId = *value;
}

//  reads the data member QList<TargetChange>
//      Qt3DAnimation::Animation::AnimationRecord::targetChanges
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *ritual_get_13Qt3DAnimation9Animation15AnimationRecord13targetChanges(
    Qt3DAnimation::Animation::AnimationRecord *self) {
  return &self->targetChanges;
}

//  writes the data member QList<TargetChange>
//      Qt3DAnimation::Animation::AnimationRecord::targetChanges
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord13targetChanges(
    Qt3DAnimation::Animation::AnimationRecord *self,
    const QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *value) {
  self->targetChanges = *value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::AnimationRecord::normalizedTime
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation15AnimationRecord14normalizedTime(
    Qt3DAnimation::Animation::AnimationRecord *self) {
  return self->normalizedTime;
}

//  writes the data member float
//      Qt3DAnimation::Animation::AnimationRecord::normalizedTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord14normalizedTime(
    Qt3DAnimation::Animation::AnimationRecord *self,
    float value) {
  self->normalizedTime = value;
}

//  reads the data member bool
//      Qt3DAnimation::Animation::AnimationRecord::finalFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation9Animation15AnimationRecord10finalFrame(
    Qt3DAnimation::Animation::AnimationRecord *self) {
  return self->finalFrame;
}

//  writes the data member bool
//      Qt3DAnimation::Animation::AnimationRecord::finalFrame
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord10finalFrame(
    Qt3DAnimation::Animation::AnimationRecord *self,
    bool value) {
  self->finalFrame = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::AnimationRecord, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AnimationRecord() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AnimationRecord>());
}
