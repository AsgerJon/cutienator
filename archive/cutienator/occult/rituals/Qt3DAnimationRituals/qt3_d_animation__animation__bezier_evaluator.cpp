//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/bezierevaluator_p.h, Qt
//  6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-05: the copied qCbrt was wrapped in
//  '#if defined(Q_OS_LINUX)', so macOS and Windows lacked it and
//  refused the copied findCubicRoots (undeclared 'qCbrt'), which took
//  the whole file down there. Qt's source has no such condition; the
//  wrap is gone, Qt's own Q_OS_ANDROID branch inside stays.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/bezierevaluator_p.h>
#include <Qt3DAnimation/private/keyframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/bezierevaluator_p.h>
#include <Qt3DAnimation/private/keyframe_p.h>
#include <QtCore/qglobal.h>
#include <QtCore/qdebug.h>
#include <cmath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/backend/bezierevaluator.cpp, line 15, as local:bezierevaluator.cpp:qCbrt
namespace {
inline double qCbrt(double x)
{
    // Android is just broken and doesn't define cbrt in std namespace
#if defined(Q_OS_ANDROID)
    if (x > 0.0)
        return std::pow(x, 1.0 / 3.0);
    else if (x < 0.0)
        return -std::pow(-x, 1.0 / 3.0);
    else
        return 0.0;
#else
    return std::cbrt(x);
#endif
}
}  // namespace

//  from ../qt3d/src/animation/backend/bezierevaluator.cpp, line 130, as local:bezierevaluator.cpp:almostZero
namespace Qt3DAnimation::Animation {
inline bool almostZero(float value, float threshold=1e-3f)
{
    // 1e-3 might seem excessively fuzzy, but any smaller value will make the
    // factors a, b, and c large enough to knock out the cubic solver.
    return value > -threshold && value < threshold;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/bezierevaluator.cpp, line 46, as _ZNK13Qt3DAnimation9Animation15BezierEvaluator12valueForTimeEf
namespace Qt3DAnimation::Animation {
inline float BezierEvaluator::valueForTime(float time) const
{
    const float u = parameterForTime(time);

    // Calculate powers of u and (1-u) that we need
    const float u2 = u * u;
    const float u3 = u2 * u;
    const float mu = 1.0f - u;
    const float mu2 = mu * mu;
    const float mu3 = mu2 * mu;

    // The cubic Bezier control points
    const float p0 = m_keyframe0.value;
    const float p1 = m_keyframe0.rightControlPoint.y();
    const float p2 = m_keyframe1.leftControlPoint.y();
    const float p3 = m_keyframe1.value;

    // Evaluate the cubic Bezier function
    return p0 * mu3 + 3.0f * p1 * mu2 * u + 3.0f * p2 * mu * u2 + p3 * u3;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/bezierevaluator.cpp, line 100, as _ZNK13Qt3DAnimation9Animation15BezierEvaluator16parameterForTimeEf
namespace Qt3DAnimation::Animation {
inline float BezierEvaluator::parameterForTime(float time) const
{
    Q_ASSERT(time >= m_time0);
    Q_ASSERT(time <= m_time1);

    const float p0 = m_time0;
    const float p1 = m_keyframe0.rightControlPoint.x();
    const float p2 = m_keyframe1.leftControlPoint.x();
    const float p3 = m_time1;

    const float coeffs[4] = {
        p0 - time,                      // d
        3.0f * (p1 - p0),               // c
        3.0f * (p0 - 2.0f * p1 + p2),   // b
        p3 - p0 + 3.0f * (p1 - p2)      // a
    };

    float roots[3];
    const int numberOfRoots = findCubicRoots(coeffs, roots);
    for (int i = 0; i < numberOfRoots; ++i) {
        if (roots[i] >= -0.01f && roots[i] <= 1.01f)
            return qMin(qMax(roots[i], 0.0f), 1.0f);
    }

    qWarning() << "Failed to find root of cubic bezier at time" << time
               << "with coeffs: a =" << coeffs[3] << "b =" << coeffs[2]
               << "c =" << coeffs[1] << "d =" << coeffs[0];
    return 0.0f;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/bezierevaluator.cpp, line 145, as _ZN13Qt3DAnimation9Animation15BezierEvaluator14findCubicRootsEPKfPf
namespace Qt3DAnimation::Animation {
inline int BezierEvaluator::findCubicRoots(const float coeffs[4], float roots[3])
{
    const float a = coeffs[3];
    const float b = coeffs[2];
    const float c = coeffs[1];
    const float d = coeffs[0];

    // Simple cases with linear, quadratic or invalid equations
    if (almostZero(a)) {
        if (almostZero(b)) {
            if (almostZero(c))
                return 0;

            roots[0] = -d / c;
            return 1;
        }
        const float discriminant = c * c - 4.f * b * d;
        if (discriminant < 0.f)
            return 0;

        if (discriminant == 0.f) {
            roots[0] = -c / (2.f * b);
            return 1;
        }

        roots[0] = (-c + std::sqrt(discriminant)) / (2.f * b);
        roots[1] = (-c - std::sqrt(discriminant)) / (2.f * b);
        return 2;
    }

    // See https://en.wikipedia.org/wiki/Cubic_function#General_solution_to_the_cubic_equation_with_real_coefficients
    // for a description. We depress the general cubic to a form that can more easily be solved. Solve it and then
    // substitue the results back to get the roots of the original cubic.
    int numberOfRoots = 0;
    const double oneThird = 1.0 / 3.0;
    const double piByThree = M_PI / 3.0;

    // Put cubic into normal format: x^3 + Ax^2 + Bx + C = 0
    const double A = double(b / a);
    const double B = double(c / a);
    const double C = double(d / a);

    // Substitute x = y - A/3 to eliminate quadratic term (depressed form):
    // x^3 + px + q = 0
    const double Asq = A * A;
    const double p = oneThird * (-oneThird * Asq + B);
    const double q = 1.0 / 2.0 * (2.0 / 27.0 * A * Asq - oneThird * A * B + C);

    // Use Cardano's formula
    const double pCubed = p * p * p;
    const double discriminant = q * q + pCubed;

    if (almostZero(discriminant, 1e-6f)) {
        if (qIsNull(q)) {
            // One repeated triple root
            roots[0] = 0.0;
            numberOfRoots = 1;
        } else {
            // One single and one double root
            double u = qCbrt(-q);
            roots[0] = 2.0 * u;
            roots[1] = -u;
            numberOfRoots = 2;
        }
    } else if (discriminant < 0) {
        // Three real solutions
        double phi = oneThird * std::acos(-q / std::sqrt(-pCubed));
        double t = 2.0 * std::sqrt(-p);

        roots[0] =  t * std::cos(phi);
        roots[1] = -t * std::cos(phi + piByThree);
        roots[2] = -t * std::cos(phi - piByThree);
        numberOfRoots = 3;
    } else {
        // One real solution
        double sqrtDisc = std::sqrt(discriminant);
        double u = qCbrt(sqrtDisc - q);
        double v = -qCbrt(sqrtDisc + q);

        roots[0] = u + v;
        numberOfRoots = 1;
    }

    // Substitute back in
    const double sub = oneThird * A;
    for (int i = 0; i < numberOfRoots; ++i) {
        roots[i] -= sub;
        // Take care of cases where we are close to zero or one
        if (almostZero(roots[i], 1e-6f))
            roots[i] = 0.f;
        if (almostZero(roots[i] - 1.f, 1e-6f))
            roots[i] = 1.f;
    }

    return numberOfRoots;
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  float Qt3DAnimation::Animation::BezierEvaluator::valueForTime(float time)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation9Animation15BezierEvaluator12valueForTimeEf(
    const Qt3DAnimation::Animation::BezierEvaluator *self,
    float time) {
  return self->valueForTime(time);
}

//  float Qt3DAnimation::Animation::BezierEvaluator::parameterForTime(float
//      time) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation9Animation15BezierEvaluator16parameterForTimeEf(
    const Qt3DAnimation::Animation::BezierEvaluator *self,
    float time) {
  return self->parameterForTime(time);
}

//  int Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(const float
//      *coefficients, float *roots)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation9Animation15BezierEvaluator14findCubicRootsEPKfPf(
    const float *coefficients,
    float *roots) {
  return Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(
      coefficients,
      roots);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::BezierEvaluator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_BezierEvaluator() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::BezierEvaluator>());
}
