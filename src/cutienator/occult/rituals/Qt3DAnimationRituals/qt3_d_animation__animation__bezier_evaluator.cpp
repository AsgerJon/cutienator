//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/bezierevaluator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/bezierevaluator_p.h>
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/keyframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::BezierEvaluator::BezierEvaluator(float time0,
//      const Keyframe &keyframe0, float time1, const Keyframe &keyframe1)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::BezierEvaluator *ritual_ZN13Qt3DAnimation9Animation15BezierEvaluatorC1EfRKNS0_8KeyframeEfS4_(
    float time0,
    const Qt3DAnimation::Animation::Keyframe *keyframe0,
    float time1,
    const Qt3DAnimation::Animation::Keyframe *keyframe1) {
  return new Qt3DAnimation::Animation::BezierEvaluator(
      time0,
      *keyframe0,
      time1,
      *keyframe1);
}

//  Qt3DAnimation::Animation::BezierEvaluator::~BezierEvaluator()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation15BezierEvaluatorD1Ev(
    Qt3DAnimation::Animation::BezierEvaluator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::Animation::BezierEvaluator::BezierEvaluator(const
//      Qt3DAnimation::Animation::BezierEvaluator &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::BezierEvaluator *ritual_ZN13Qt3DAnimation9Animation15BezierEvaluatorC1ERKS1_(
    const Qt3DAnimation::Animation::BezierEvaluator *other) {
  return new Qt3DAnimation::Animation::BezierEvaluator(*other);
}

//  reads the data member float
//      Qt3DAnimation::Animation::BezierEvaluator::m_time0
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation15BezierEvaluator7m_time0(
    Qt3DAnimation::Animation::BezierEvaluator *self) {
  return self->m_time0;
}

//  writes the data member float
//      Qt3DAnimation::Animation::BezierEvaluator::m_time0
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15BezierEvaluator7m_time0(
    Qt3DAnimation::Animation::BezierEvaluator *self,
    float value) {
  self->m_time0 = value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::BezierEvaluator::m_time1
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation15BezierEvaluator7m_time1(
    Qt3DAnimation::Animation::BezierEvaluator *self) {
  return self->m_time1;
}

//  writes the data member float
//      Qt3DAnimation::Animation::BezierEvaluator::m_time1
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15BezierEvaluator7m_time1(
    Qt3DAnimation::Animation::BezierEvaluator *self,
    float value) {
  self->m_time1 = value;
}

//  reads the data member const Keyframe &
//      Qt3DAnimation::Animation::BezierEvaluator::m_keyframe0
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Keyframe *ritual_get_13Qt3DAnimation9Animation15BezierEvaluator11m_keyframe0(
    Qt3DAnimation::Animation::BezierEvaluator *self) {
  return new Qt3DAnimation::Animation::Keyframe(self->m_keyframe0);
}

//  reads the data member const Keyframe &
//      Qt3DAnimation::Animation::BezierEvaluator::m_keyframe1
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Keyframe *ritual_get_13Qt3DAnimation9Animation15BezierEvaluator11m_keyframe1(
    Qt3DAnimation::Animation::BezierEvaluator *self) {
  return new Qt3DAnimation::Animation::Keyframe(self->m_keyframe1);
}
