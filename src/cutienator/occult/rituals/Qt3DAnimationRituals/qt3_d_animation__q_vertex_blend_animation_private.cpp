//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qvertexblendanimation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qvertexblendanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractanimation.h>
#include "Qt3DAnimation/private/qabstractanimation_p.h"
#include <Qt3DAnimation/qvertexblendanimation.h>
#include <Qt3DAnimation/private/qvertexblendanimation_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractanimation.cpp, line 85, as _ZN13Qt3DAnimation25QAbstractAnimationPrivateC2ENS_18QAbstractAnimation13AnimationTypeE
namespace Qt3DAnimation {
inline QAbstractAnimationPrivate::QAbstractAnimationPrivate(QAbstractAnimation::AnimationType type)
    : QObjectPrivate()
    , m_animationType(type)
    , m_position(0.0f)
    , m_duration(0.0f)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qvertexblendanimation.cpp, line 110, as _ZN13Qt3DAnimation28QVertexBlendAnimationPrivateC1Ev
namespace Qt3DAnimation {
inline QVertexBlendAnimationPrivate::QVertexBlendAnimationPrivate()
    : QAbstractAnimationPrivate(QAbstractAnimation::VertexBlendAnimation)
    , m_interpolator(0.0f)
    , m_target(nullptr)
    , m_currentBase(nullptr)
    , m_currentTarget(nullptr)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qvertexblendanimation.cpp, line 120, as _ZN13Qt3DAnimation28QVertexBlendAnimationPrivate23getAttributesInPositionEfPiS1_Pf
namespace Qt3DAnimation {
inline void QVertexBlendAnimationPrivate::getAttributesInPosition(float position, int *target0,
                                                           int *target1, float *interpolator)
{
    if (position < m_targetPositions.first()) {
        *target0 = 0;
        *target1 = qMin(1, m_targetPositions.size());
        *interpolator = 0.0f;
    } else if (position > m_targetPositions.last()) {
        *target0 = qMax(m_targetPositions.size() - 2, 0);
        *target1 = qMax(m_targetPositions.size() - 1, 0);
        *interpolator = 1.0f;
    } else {
        for (int i = 0; i < m_targetPositions.size() - 1; i++) {
            if (position >= m_targetPositions[i] && position < m_targetPositions[i + 1]) {
                *target0 = i;
                *target1 = i + 1;
                float a = (position - m_targetPositions[i])
                            / (m_targetPositions[i + 1] - m_targetPositions[i]);
                *interpolator = a;
            }
        }
    }
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qvertexblendanimation.cpp, line 144, as _ZN13Qt3DAnimation28QVertexBlendAnimationPrivate15updateAnimationEf
namespace Qt3DAnimation {
inline void QVertexBlendAnimationPrivate::updateAnimation(float position)
{
    Q_Q(QVertexBlendAnimation);
    if (!m_target || !m_target->geometry())
        return;

    Qt3DAnimation::QMorphTarget *base;
    Qt3DAnimation::QMorphTarget *target;
    int target0, target1;
    float interpolator;
    getAttributesInPosition(position, &target0, &target1, &interpolator);

    base = m_morphTargets.at(target0);
    target = m_morphTargets.at(target1);

    Qt3DCore::QGeometry *geometry = m_target->geometry();

    // remove attributes from previous frame
    if (m_currentBase && m_currentTarget &&
        (base != m_currentBase || target != m_currentTarget)) {
        const QList<Qt3DCore::QAttribute *> baseAttributes = m_currentBase->attributeList();
        const QList<Qt3DCore::QAttribute *> targetAttributes = m_currentTarget->attributeList();
        for (int i = 0; i < baseAttributes.size(); ++i) {
            geometry->removeAttribute(baseAttributes.at(i));
            geometry->removeAttribute(targetAttributes.at(i));
        }
    }

    const QList<Qt3DCore::QAttribute *> baseAttributes = base->attributeList();
    const QList<Qt3DCore::QAttribute *> targetAttributes = target->attributeList();
    const QStringList attributeNames = base->attributeNames();

    // add attributes from current frame to the geometry
    if (base != m_currentBase || target != m_currentTarget) {
        for (int i = 0; i < baseAttributes.size(); ++i) {
            const QString baseName = attributeNames.at(i);
            QString targetName = baseName;
            targetName.append(QLatin1String("Target"));

            baseAttributes[i]->setName(baseName);
            geometry->addAttribute(baseAttributes.at(i));
            targetAttributes[i]->setName(targetName);
            geometry->addAttribute(targetAttributes.at(i));
        }
    }
    m_currentBase = base;
    m_currentTarget = target;

    if (!qFuzzyCompare(interpolator, m_interpolator)) {
        m_interpolator = interpolator;
        emit q->interpolatorChanged(interpolator);
    }
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QVertexBlendAnimationPrivate that Python can take functions over in. Every Qt3DAnimation::QVertexBlendAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QVertexBlendAnimationPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QVertexBlendAnimationPrivate : public Qt3DAnimation::QVertexBlendAnimationPrivate {
public:
  using Qt3DAnimation::QVertexBlendAnimationPrivate::QVertexBlendAnimationPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QVertexBlendAnimationPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QVertexBlendAnimationPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QVertexBlendAnimationPrivate::QVertexBlendAnimationPrivate
//      ()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QVertexBlendAnimationPrivate *ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivateC1Ev() {
  return new CuteQt3DAnimation_QVertexBlendAnimationPrivate();
}

//  void Qt3DAnimation::QVertexBlendAnimationPrivate::getAttributesInPosition
//      (float position, int *target0, int *target1, float *interpolator)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate23getAttributesInPositionEfPiS1_Pf(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    float position,
    int *target0,
    int *target1,
    float *interpolator) {
  self->getAttributesInPosition(position, target0, target1, interpolator);
}

//  void Qt3DAnimation::QVertexBlendAnimationPrivate::updateAnimation(float
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate15updateAnimationEf(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    float position) {
  self->updateAnimation(position);
}

//  QVertexBlendAnimation
//      *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QVertexBlendAnimation *ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate6q_funcEv(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->q_func();
}

//  const QVertexBlendAnimation
//      *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QVertexBlendAnimation *ritual_ZNK13Qt3DAnimation28QVertexBlendAnimationPrivate6q_funcEv(
    const Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DAnimation/qmorphtarget.h>
#include <QtCore/qstring.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>

//  reads the data member QList<float>
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate17m_targetPositions(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return &self->m_targetPositions;
}

//  writes the data member QList<float>
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate17m_targetPositions(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    const QList<float> *value) {
  self->m_targetPositions = *value;
}

//  reads the data member QList<Qt3DAnimation::QMorphTarget *>
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QMorphTarget *> *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_morphTargets(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return &self->m_morphTargets;
}

//  writes the data member QList<Qt3DAnimation::QMorphTarget *>
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_morphTargets(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    const QList<Qt3DAnimation::QMorphTarget *> *value) {
  self->m_morphTargets = *value;
}

//  reads the data member float
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_interpolator(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->m_interpolator;
}

//  writes the data member float
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_interpolator(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    float value) {
  self->m_interpolator = value;
}

//  reads the data member Qt3DRender::QGeometryRenderer *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate8m_target(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->m_target;
}

//  writes the data member Qt3DRender::QGeometryRenderer *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate8m_target(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    Qt3DRender::QGeometryRenderer *value) {
  self->m_target = value;
}

//  reads the data member QString
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate12m_targetName(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return new QString(self->m_targetName);
}

//  writes the data member QString
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate12m_targetName(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    const QString *value) {
  self->m_targetName = *value;
}

//  reads the data member QMorphTarget *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate13m_currentBase(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->m_currentBase;
}

//  writes the data member QMorphTarget *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate13m_currentBase(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    Qt3DAnimation::QMorphTarget *value) {
  self->m_currentBase = value;
}

//  reads the data member QMorphTarget *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate15m_currentTarget(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return self->m_currentTarget;
}

//  writes the data member QMorphTarget *
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate15m_currentTarget(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    Qt3DAnimation::QMorphTarget *value) {
  self->m_currentTarget = value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self) {
  return &self->m_positionConnection;
}

//  writes the data member QMetaObject::Connection
//      Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_positionConnection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DAnimation_QVertexBlendAnimationPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QVertexBlendAnimationPrivate(
    Qt3DAnimation::QVertexBlendAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QVertexBlendAnimationPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DAnimation::QVertexBlendAnimationPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QVertexBlendAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QVertexBlendAnimationPrivate>());
}
