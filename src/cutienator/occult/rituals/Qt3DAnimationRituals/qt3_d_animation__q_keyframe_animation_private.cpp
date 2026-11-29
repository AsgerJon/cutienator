//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qkeyframeanimation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/qkeyframeanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractanimation.h>
#include "Qt3DAnimation/private/qabstractanimation_p.h"
#include <Qt3DAnimation/qkeyframeanimation.h>
#include "Qt3DAnimation/private/qkeyframeanimation_p.h"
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

//  from ../qt3d/src/animation/frontend/qkeyframeanimation.cpp, line 125, as _ZN13Qt3DAnimation25QKeyframeAnimationPrivateC1Ev
namespace Qt3DAnimation {
inline QKeyframeAnimationPrivate::QKeyframeAnimationPrivate()
    : QAbstractAnimationPrivate(QAbstractAnimation::KeyframeAnimation)
    , m_target(nullptr)
    , m_minposition(0.0f)
    , m_maxposition(0.0f)
    , m_startMode(QKeyframeAnimation::Constant)
    , m_endMode(QKeyframeAnimation::Constant)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qkeyframeanimation.cpp, line 200, as _ZN13Qt3DAnimation25QKeyframeAnimationPrivate14calculateFrameEf
namespace Qt3DAnimation {
inline void QKeyframeAnimationPrivate::calculateFrame(float position)
{
    if (m_target && m_framePositions.size() > 0
        && m_keyframes.size() == m_framePositions.size()) {
        if (position < m_minposition) {
            if (m_startMode == QKeyframeAnimation::None) {
                return;
            } else if (m_startMode == QKeyframeAnimation::Constant) {
                m_target->setRotation(m_keyframes.first()->rotation());
                m_target->setScale3D(m_keyframes.first()->scale3D());
                m_target->setTranslation(m_keyframes.first()->translation());
                return;
            } else {
                // must be repeat
                position = std::fmod(-(position - m_minposition), m_maxposition - m_minposition)
                                     + m_minposition;
            }
        } else if (position >= m_maxposition) {
            if (m_endMode == QKeyframeAnimation::None) {
                return;
            } else if (m_endMode == QKeyframeAnimation::Constant) {
                m_target->setRotation(m_keyframes.last()->rotation());
                m_target->setScale3D(m_keyframes.last()->scale3D());
                m_target->setTranslation(m_keyframes.last()->translation());
                return;
            } else {
                // must be repeat
                position = std::fmod(position - m_minposition, m_maxposition - m_minposition)
                                     + m_minposition;
            }
        }
        if (position >= m_minposition && position < m_maxposition) {
            for (int i = 0; i < m_framePositions.size() - 1; i++) {
                if (position >= m_framePositions.at(i)
                    && position < m_framePositions.at(i+1)) {
                    float ip = (position - m_framePositions.at(i))
                                / (m_framePositions.at(i+1) - m_framePositions.at(i));
                    float eIp = m_easing.valueForProgress(ip);
                    float eIip = 1.0f - eIp;

                    Qt3DCore::QTransform *a = m_keyframes.at(i);
                    Qt3DCore::QTransform *b = m_keyframes.at(i+1);

                    QVector3D s = a->scale3D() * eIip + b->scale3D() * eIp;
                    QVector3D t = a->translation() * eIip + b->translation() * eIp;
                    QQuaternion r = QQuaternion::slerp(a->rotation(), b->rotation(), eIp);

                    m_target->setRotation(r);
                    m_target->setScale3D(s);
                    m_target->setTranslation(t);
                    return;
                }
            }
        }
    }
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::QKeyframeAnimationPrivate::QKeyframeAnimationPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimationPrivate *ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivateC1Ev() {
  return new Qt3DAnimation::QKeyframeAnimationPrivate();
}

//  void Qt3DAnimation::QKeyframeAnimationPrivate::calculateFrame(float
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivate14calculateFrameEf(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    float position) {
  self->calculateFrame(position);
}

//  QKeyframeAnimation *Qt3DAnimation::QKeyframeAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation *ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivate6q_funcEv(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->q_func();
}

//  const QKeyframeAnimation
//      *Qt3DAnimation::QKeyframeAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QKeyframeAnimation *ritual_ZNK13Qt3DAnimation25QKeyframeAnimationPrivate6q_funcEv(
    const Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qtransform.h>
#include <QtCore/qeasingcurve.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>

//  reads the data member QList<float>
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate16m_framePositions(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_framePositions;
}

//  writes the data member QList<float>
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate16m_framePositions(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QList<float> *value) {
  self->m_framePositions = *value;
}

//  reads the data member QList<Qt3DCore::QTransform *>
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QTransform *> *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_keyframes(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_keyframes;
}

//  writes the data member QList<Qt3DCore::QTransform *>
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_keyframes(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QList<Qt3DCore::QTransform *> *value) {
  self->m_keyframes = *value;
}

//  reads the data member Qt3DCore::QTransform *
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransform *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate8m_target(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->m_target;
}

//  writes the data member Qt3DCore::QTransform *
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate8m_target(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    Qt3DCore::QTransform *value) {
  self->m_target = value;
}

//  reads the data member QEasingCurve
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_easing
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate8m_easing(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_easing;
}

//  writes the data member QEasingCurve
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_easing
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate8m_easing(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QEasingCurve *value) {
  self->m_easing = *value;
}

//  reads the data member QString
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate15m_animationName(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return new QString(self->m_animationName);
}

//  writes the data member QString
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate15m_animationName(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QString *value) {
  self->m_animationName = *value;
}

//  reads the data member QString
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate12m_targetName(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return new QString(self->m_targetName);
}

//  writes the data member QString
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate12m_targetName(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QString *value) {
  self->m_targetName = *value;
}

//  reads the data member float
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate13m_minposition(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->m_minposition;
}

//  writes the data member float
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate13m_minposition(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    float value) {
  self->m_minposition = value;
}

//  reads the data member float
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate13m_maxposition(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->m_maxposition;
}

//  writes the data member float
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate13m_maxposition(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    float value) {
  self->m_maxposition = value;
}

//  reads the data member QKeyframeAnimation::RepeatMode
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation::RepeatMode ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_startMode(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->m_startMode;
}

//  writes the data member QKeyframeAnimation::RepeatMode
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_startMode(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode value) {
  self->m_startMode = value;
}

//  reads the data member QKeyframeAnimation::RepeatMode
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation::RepeatMode ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate9m_endMode(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return self->m_endMode;
}

//  writes the data member QKeyframeAnimation::RepeatMode
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate9m_endMode(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode value) {
  self->m_endMode = value;
}

//  reads the data member QVector3D
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_baseScale(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_baseScale;
}

//  writes the data member QVector3D
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_baseScale(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QVector3D *value) {
  self->m_baseScale = *value;
}

//  reads the data member QVector3D
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate17m_baseTranslation(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_baseTranslation;
}

//  writes the data member QVector3D
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate17m_baseTranslation(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QVector3D *value) {
  self->m_baseTranslation = *value;
}

//  reads the data member QQuaternion
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate14m_baseRotation(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_baseRotation;
}

//  writes the data member QQuaternion
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate14m_baseRotation(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QQuaternion *value) {
  self->m_baseRotation = *value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QKeyframeAnimationPrivate *self) {
  return &self->m_positionConnection;
}

//  writes the data member QMetaObject::Connection
//      Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QKeyframeAnimationPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_positionConnection = *value;
}
