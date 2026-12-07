//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qmorphinganimation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qmorphinganimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractanimation.h>
#include "Qt3DAnimation/private/qabstractanimation_p.h"
#include <Qt3DAnimation/qmorphinganimation.h>
#include <Qt3DAnimation/private/qmorphinganimation_p.h>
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

//  from ../qt3d/src/animation/frontend/qmorphinganimation.cpp, line 134, as _ZN13Qt3DAnimation25QMorphingAnimationPrivateC1Ev
namespace Qt3DAnimation {
inline QMorphingAnimationPrivate::QMorphingAnimationPrivate()
    : QAbstractAnimationPrivate(QAbstractAnimation::MorphingAnimation)
    , m_minposition(0.0f)
    , m_maxposition(0.0f)
    , m_flattened(nullptr)
    , m_method(QMorphingAnimation::Relative)
    , m_interpolator(0.0f)
    , m_target(nullptr)
    , m_currentTarget(nullptr)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qmorphinganimation.cpp, line 147, as _ZN13Qt3DAnimation25QMorphingAnimationPrivateD1Ev
namespace Qt3DAnimation {
inline QMorphingAnimationPrivate::~QMorphingAnimationPrivate()
{
    for (QVector<float> *weights : std::as_const(m_weights))
        delete weights;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qmorphinganimation.cpp, line 153, as _ZN13Qt3DAnimation25QMorphingAnimationPrivate15updateAnimationEf
namespace Qt3DAnimation {
inline void QMorphingAnimationPrivate::updateAnimation(float position)
{
    Q_Q(QMorphingAnimation);
    if (!m_target || !m_target->geometry())
        return;

    QVector<int> relevantValues;
    float sum = 0.0f;
    float interpolator = 0.0f;
    m_morphKey.resize(m_morphTargets.size());

    // calculate morph key
    if (position < m_minposition) {
        m_morphKey = *m_weights.first();
    } else if (position >= m_maxposition) {
        m_morphKey = *m_weights.last();
    } else {
        for (int i = 0; i < m_targetPositions.size() - 1; ++i) {
            if (position >= m_targetPositions.at(i) && position < m_targetPositions.at(i + 1)) {
                interpolator = (position - m_targetPositions.at(i))
                        / (m_targetPositions.at(i + 1) - m_targetPositions.at(i));
                interpolator = m_easing.valueForProgress(interpolator);
                float iip = 1.0f - interpolator;

                for (int j = 0; j < m_morphTargets.size(); ++j) {
                    m_morphKey[j] = interpolator * m_weights.at(i + 1)->at(j)
                                        + iip * m_weights.at(i)->at(j);
                }
            }
        }
    }

    // check relevant values
    for (int j = 0; j < m_morphKey.size(); ++j) {
        sum += m_morphKey[j];
        if (!qFuzzyIsNull(m_morphKey[j]))
            relevantValues.push_back(j);
    }

    if (relevantValues.size() == 0 || qFuzzyIsNull(sum)) {
        // only base is used
        interpolator = 0.0f;
    } else if (relevantValues.size() == 1) {
        // one morph target has non-zero weight
        setTargetInterpolated(relevantValues[0]);
        interpolator = sum;
    } else {
        // more than one morph target has non-zero weight
        // flatten morph targets to one
        qWarning() << Q_FUNC_INFO << "Flattening required";
    }

    // Relative method uses negative interpolator, normalized uses positive
    if (m_method == QMorphingAnimation::Relative)
        interpolator = -interpolator;

    if (!qFuzzyCompare(interpolator, m_interpolator)) {
        m_interpolator = interpolator;
        emit q->interpolatorChanged(m_interpolator);
    }
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qmorphinganimation.cpp, line 215, as _ZN13Qt3DAnimation25QMorphingAnimationPrivate21setTargetInterpolatedEi
namespace Qt3DAnimation {
inline void QMorphingAnimationPrivate::setTargetInterpolated(int morphTarget)
{
    QMorphTarget *target = m_morphTargets[morphTarget];
    Qt3DCore::QGeometry *geometry = m_target->geometry();

    // remove attributes from previous frame
    if (m_currentTarget && (target != m_currentTarget)) {
        const QList<Qt3DCore::QAttribute *> targetAttributes = m_currentTarget->attributeList();
        for (int i = 0; i < targetAttributes.size(); ++i)
            geometry->removeAttribute(targetAttributes.at(i));
    }

    const QList<Qt3DCore::QAttribute *> targetAttributes = target->attributeList();

    // add attributes from current frame to the geometry
    if (target != m_currentTarget) {
        for (int i = 0; i < m_attributeNames.size(); ++i) {
            QString targetName = m_attributeNames.at(i);
            targetName.append(QLatin1String("Target"));
            targetAttributes[i]->setName(targetName);
            geometry->addAttribute(targetAttributes.at(i));
        }
    }
    m_currentTarget = target;
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QMorphingAnimationPrivate that Python can take functions over in. Every Qt3DAnimation::QMorphingAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QMorphingAnimationPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QMorphingAnimationPrivate : public Qt3DAnimation::QMorphingAnimationPrivate {
public:
  using Qt3DAnimation::QMorphingAnimationPrivate::QMorphingAnimationPrivate;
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
      CuteQt3DAnimation_QMorphingAnimationPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QMorphingAnimationPrivate::QMorphingAnimationPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphingAnimationPrivate *ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivateC1Ev() {
  return new CuteQt3DAnimation_QMorphingAnimationPrivate();
}

//  Qt3DAnimation::QMorphingAnimationPrivate::~QMorphingAnimationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivateD1Ev(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  delete self;
}

//  void Qt3DAnimation::QMorphingAnimationPrivate::updateAnimation(float
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate15updateAnimationEf(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    float position) {
  self->updateAnimation(position);
}

//  void Qt3DAnimation::QMorphingAnimationPrivate::setTargetInterpolated(int
//      morphTarget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate21setTargetInterpolatedEi(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    int morphTarget) {
  self->setTargetInterpolated(morphTarget);
}

//  QMorphingAnimation *Qt3DAnimation::QMorphingAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphingAnimation *ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate6q_funcEv(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->q_func();
}

//  const QMorphingAnimation
//      *Qt3DAnimation::QMorphingAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QMorphingAnimation *ritual_ZNK13Qt3DAnimation25QMorphingAnimationPrivate6q_funcEv(
    const Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DAnimation/qmorphtarget.h>
#include <QtCore/qeasingcurve.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>

//  reads the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_minposition
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate13m_minposition(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_minposition;
}

//  writes the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_minposition
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate13m_minposition(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    float value) {
  self->m_minposition = value;
}

//  reads the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate13m_maxposition(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_maxposition;
}

//  writes the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate13m_maxposition(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    float value) {
  self->m_maxposition = value;
}

//  reads the data member QVector<float>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate17m_targetPositions(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_targetPositions;
}

//  writes the data member QVector<float>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate17m_targetPositions(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QList<float> *value) {
  self->m_targetPositions = *value;
}

//  reads the data member QVector<float>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate10m_morphKey(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_morphKey;
}

//  writes the data member QVector<float>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate10m_morphKey(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QList<float> *value) {
  self->m_morphKey = *value;
}

//  reads the data member QStringList
//      Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate16m_attributeNames(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_attributeNames;
}

//  writes the data member QStringList
//      Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate16m_attributeNames(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QList<QString> *value) {
  self->m_attributeNames = *value;
}

//  reads the data member QVector<Qt3DAnimation::QMorphTarget *>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QMorphTarget *> *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate14m_morphTargets(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_morphTargets;
}

//  writes the data member QVector<Qt3DAnimation::QMorphTarget *>
//      Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate14m_morphTargets(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QList<Qt3DAnimation::QMorphTarget *> *value) {
  self->m_morphTargets = *value;
}

//  reads the data member QMorphTarget *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_flattened
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate11m_flattened(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_flattened;
}

//  writes the data member QMorphTarget *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_flattened
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate11m_flattened(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    Qt3DAnimation::QMorphTarget *value) {
  self->m_flattened = value;
}

//  reads the data member QMorphingAnimation::Method
//      Qt3DAnimation::QMorphingAnimationPrivate::m_method
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphingAnimation::Method ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_method(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_method;
}

//  writes the data member QMorphingAnimation::Method
//      Qt3DAnimation::QMorphingAnimationPrivate::m_method
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_method(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    Qt3DAnimation::QMorphingAnimation::Method value) {
  self->m_method = value;
}

//  reads the data member QEasingCurve
//      Qt3DAnimation::QMorphingAnimationPrivate::m_easing
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_easing(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_easing;
}

//  writes the data member QEasingCurve
//      Qt3DAnimation::QMorphingAnimationPrivate::m_easing
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_easing(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QEasingCurve *value) {
  self->m_easing = *value;
}

//  reads the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate14m_interpolator(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_interpolator;
}

//  writes the data member float
//      Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate14m_interpolator(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    float value) {
  self->m_interpolator = value;
}

//  reads the data member Qt3DRender::QGeometryRenderer *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_target(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_target;
}

//  writes the data member Qt3DRender::QGeometryRenderer *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_target(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    Qt3DRender::QGeometryRenderer *value) {
  self->m_target = value;
}

//  reads the data member QString
//      Qt3DAnimation::QMorphingAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate12m_targetName(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return new QString(self->m_targetName);
}

//  writes the data member QString
//      Qt3DAnimation::QMorphingAnimationPrivate::m_targetName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate12m_targetName(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QString *value) {
  self->m_targetName = *value;
}

//  reads the data member QMorphTarget *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate15m_currentTarget(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return self->m_currentTarget;
}

//  writes the data member QMorphTarget *
//      Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate15m_currentTarget(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    Qt3DAnimation::QMorphTarget *value) {
  self->m_currentTarget = value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QMorphingAnimationPrivate *self) {
  return &self->m_positionConnection;
}

//  writes the data member QMetaObject::Connection
//      Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate20m_positionConnection(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_positionConnection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DAnimation_QMorphingAnimationPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QMorphingAnimationPrivate(
    Qt3DAnimation::QMorphingAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QMorphingAnimationPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DAnimation::QMorphingAnimationPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QMorphingAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QMorphingAnimationPrivate>());
}
