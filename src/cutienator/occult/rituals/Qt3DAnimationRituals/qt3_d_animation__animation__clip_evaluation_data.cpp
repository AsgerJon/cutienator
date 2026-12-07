//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::ClipEvaluationData::~ClipEvaluationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataD1Ev(
    Qt3DAnimation::Animation::ClipEvaluationData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipEvaluationData *ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataC1Ev() {
  return new Qt3DAnimation::Animation::ClipEvaluationData();
}

//  Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData(const
//      Qt3DAnimation::Animation::ClipEvaluationData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipEvaluationData *ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataC1ERKS1_(
    const Qt3DAnimation::Animation::ClipEvaluationData *other) {
  return new Qt3DAnimation::Animation::ClipEvaluationData(*other);
}

//  reads the data member int
//      Qt3DAnimation::Animation::ClipEvaluationData::currentLoop
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData11currentLoop(
    Qt3DAnimation::Animation::ClipEvaluationData *self) {
  return self->currentLoop;
}

//  writes the data member int
//      Qt3DAnimation::Animation::ClipEvaluationData::currentLoop
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData11currentLoop(
    Qt3DAnimation::Animation::ClipEvaluationData *self,
    int value) {
  self->currentLoop = value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData19normalizedLocalTime(
    Qt3DAnimation::Animation::ClipEvaluationData *self) {
  return self->normalizedLocalTime;
}

//  writes the data member float
//      Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData19normalizedLocalTime(
    Qt3DAnimation::Animation::ClipEvaluationData *self,
    float value) {
  self->normalizedLocalTime = value;
}

//  reads the data member double
//      Qt3DAnimation::Animation::ClipEvaluationData::localTime
extern "C" Q_DECL_EXPORT
double ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData9localTime(
    Qt3DAnimation::Animation::ClipEvaluationData *self) {
  return self->localTime;
}

//  writes the data member double
//      Qt3DAnimation::Animation::ClipEvaluationData::localTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData9localTime(
    Qt3DAnimation::Animation::ClipEvaluationData *self,
    double value) {
  self->localTime = value;
}

//  reads the data member bool
//      Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData12isFinalFrame(
    Qt3DAnimation::Animation::ClipEvaluationData *self) {
  return self->isFinalFrame;
}

//  writes the data member bool
//      Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData12isFinalFrame(
    Qt3DAnimation::Animation::ClipEvaluationData *self,
    bool value) {
  self->isFinalFrame = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::ClipEvaluationData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_ClipEvaluationData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::ClipEvaluationData>());
}
