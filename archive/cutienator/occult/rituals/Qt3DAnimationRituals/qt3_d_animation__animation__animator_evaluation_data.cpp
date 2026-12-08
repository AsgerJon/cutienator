//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::AnimatorEvaluationData::~AnimatorEvaluationData
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataD1Ev(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::Animation::AnimatorEvaluationData::AnimatorEvaluationData(
//      )
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimatorEvaluationData *ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataC1Ev() {
  return new Qt3DAnimation::Animation::AnimatorEvaluationData();
}

//  Qt3DAnimation::Animation::AnimatorEvaluationData::AnimatorEvaluationData(
//      const Qt3DAnimation::Animation::AnimatorEvaluationData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimatorEvaluationData *ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataC1ERKS1_(
    const Qt3DAnimation::Animation::AnimatorEvaluationData *other) {
  return new Qt3DAnimation::Animation::AnimatorEvaluationData(*other);
}

//  reads the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime
extern "C" Q_DECL_EXPORT
double ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11elapsedTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->elapsedTime;
}

//  writes the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11elapsedTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    double value) {
  self->elapsedTime = value;
}

//  reads the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime
extern "C" Q_DECL_EXPORT
double ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11currentTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->currentTime;
}

//  writes the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11currentTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    double value) {
  self->currentTime = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData9loopCount(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->loopCount;
}

//  writes the data member int
//      Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData9loopCount(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    int value) {
  self->loopCount = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11currentLoop(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->currentLoop;
}

//  writes the data member int
//      Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11currentLoop(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    int value) {
  self->currentLoop = value;
}

//  reads the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate
extern "C" Q_DECL_EXPORT
double ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData12playbackRate(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->playbackRate;
}

//  writes the data member double
//      Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData12playbackRate(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    double value) {
  self->playbackRate = value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::AnimatorEvaluationData::normalizedLocalTime
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData19normalizedLocalTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self) {
  return self->normalizedLocalTime;
}

//  writes the data member float
//      Qt3DAnimation::Animation::AnimatorEvaluationData::normalizedLocalTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData19normalizedLocalTime(
    Qt3DAnimation::Animation::AnimatorEvaluationData *self,
    float value) {
  self->normalizedLocalTime = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::AnimatorEvaluationData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AnimatorEvaluationData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AnimatorEvaluationData>());
}
