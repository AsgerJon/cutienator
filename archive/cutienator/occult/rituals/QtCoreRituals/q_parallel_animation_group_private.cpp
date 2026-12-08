//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qparallelanimationgroup_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: completed by hand:
//  disconnectUncontrolledAnimations and _q_uncontrolledAnimationFinished,
//  Qt's code taken from its source. Edited by hand on 2026-11-30 (the hand
//  fix): the rituals the cute class calls that this file lacked are added at
//  its end, under the heading of that day: written by
//  dev_tooling.RitualGenerator, with its probe compiled as the summon
//  compiles the file, which its probe of every part at once refused. Kept as
//  it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qparallelanimationgroup.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qparallelanimationgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qanimationgroup.h"
#include <QtCore/qdebug.h>
#include <QtCore/qcoreevent.h>
#include "qanimationgroup_p.h"
#include <algorithm>
#include "qparallelanimationgroup.h"
#include "qparallelanimationgroup_p.h"
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/animation/qanimationgroup.cpp, line 287, as _ZN22QAnimationGroupPrivate16animationRemovedExP18QAbstractAnimation
inline void QAnimationGroupPrivate::animationRemoved(qsizetype index, QAbstractAnimation *)
{
    Q_Q(QAnimationGroup);
    Q_UNUSED(index);
    if (animations.isEmpty()) {
        currentTime = 0;
        q->stop();
    }
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 219, as _ZNK30QParallelAnimationGroupPrivate20shouldAnimationStartEP18QAbstractAnimationb
inline bool QParallelAnimationGroupPrivate::shouldAnimationStart(QAbstractAnimation *animation, bool startIfAtEnd) const
{
    const int dura = animation->totalDuration();
    if (dura == -1)
        return !isUncontrolledAnimationFinished(animation);
    if (startIfAtEnd)
        return currentTime <= dura;
    if (direction == QAbstractAnimation::Forward)
        return currentTime < dura;
    else //direction == QAbstractAnimation::Backward
        return currentTime && currentTime <= dura;
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 232, as _ZN30QParallelAnimationGroupPrivate15applyGroupStateEP18QAbstractAnimation
inline void QParallelAnimationGroupPrivate::applyGroupState(QAbstractAnimation *animation)
{
    switch (state)
    {
    case QAbstractAnimation::Running:
        animation->start();
        break;
    case QAbstractAnimation::Paused:
        animation->pause();
        break;
    case QAbstractAnimation::Stopped:
    default:
        break;
    }
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 249, as _ZNK30QParallelAnimationGroupPrivate31isUncontrolledAnimationFinishedEP18QAbstractAnimation
inline bool QParallelAnimationGroupPrivate::isUncontrolledAnimationFinished(QAbstractAnimation *anim) const
{
    return uncontrolledFinishTime.value(anim, -1) >= 0;
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 209, as _ZN30QParallelAnimationGroupPrivate29connectUncontrolledAnimationsEv
inline void QParallelAnimationGroupPrivate::connectUncontrolledAnimations()
{
    for (auto animation : std::as_const(animations)) {
        if (animation->duration() == -1 || animation->loopCount() < 0) {
            uncontrolledFinishTime[animation] = -1;
            connectUncontrolledAnimation(animation);
        }
    }
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 254, as _ZN30QParallelAnimationGroupPrivate16animationRemovedExP18QAbstractAnimation
inline void QParallelAnimationGroupPrivate::animationRemoved(qsizetype index, QAbstractAnimation *anim)
{
    QAnimationGroupPrivate::animationRemoved(index, anim);
    disconnectUncontrolledAnimation(anim);
    uncontrolledFinishTime.remove(anim);
}
//  from src/corelib/animation/qparallelanimationgroup.cpp, line 201, as _ZN30QParallelAnimationGroupPrivate30disconnectUncontrolledAnimationsEv
inline void QParallelAnimationGroupPrivate::disconnectUncontrolledAnimations()
{
    for (QHash<QAbstractAnimation*, int>::ConstIterator it = uncontrolledFinishTime.constBegin(), cend = uncontrolledFinishTime.constEnd(); it != cend; ++it)
        disconnectUncontrolledAnimation(it.key());

    uncontrolledFinishTime.clear();
}

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 172, as _ZN30QParallelAnimationGroupPrivate32_q_uncontrolledAnimationFinishedEv
inline void QParallelAnimationGroupPrivate::_q_uncontrolledAnimationFinished()
{
    Q_Q(QParallelAnimationGroup);

    QAbstractAnimation *animation = qobject_cast<QAbstractAnimation *>(q->sender());
    Q_ASSERT(animation);

    int uncontrolledRunningCount = 0;
    if (animation->duration() == -1 || animation->loopCount() < 0) {
        for (QHash<QAbstractAnimation*, int>::Iterator it = uncontrolledFinishTime.begin(), cend = uncontrolledFinishTime.end(); it != cend; ++it) {
            if (it.key() == animation) {
                *it = animation->currentTime();
            }
            if (it.value() == -1)
                ++uncontrolledRunningCount;
        }
    }

    if (uncontrolledRunningCount > 0)
        return;

    int maxDuration = 0;
    for (auto ani : std::as_const(animations))
        maxDuration = qMax(maxDuration, ani->totalDuration());

    if (currentTime >= maxDuration)
        q->stop();
}

//  -----------------------------------------------------------------------

//  A QParallelAnimationGroupPrivate that Python can take functions over in. Every QParallelAnimationGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef void (*CuteQParallelAnimationGroupPrivateCall0)(const void *, qsizetype, QAbstractAnimation *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQParallelAnimationGroupPrivateCall1)(const void *, qsizetype, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQParallelAnimationGroupPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQParallelAnimationGroupPrivate : public QParallelAnimationGroupPrivate {
public:
  using QParallelAnimationGroupPrivate::QParallelAnimationGroupPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN22QAnimationGroupPrivate16animationRemovedExP18QAbstractAnimation")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN22QAnimationGroupPrivate19animationInsertedAtEx")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(animation)
  //  void QParallelAnimationGroupPrivate::animationRemoved(qsizetype
  //      index, QAbstractAnimation *a1)
  void animationRemoved(qsizetype index, QAbstractAnimation *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQParallelAnimationGroupPrivateCall0 call = reinterpret_cast<CuteQParallelAnimationGroupPrivateCall0>(taken[0]);
      call(this, index, a1, &handled);
      if (handled) return;
    }
    QParallelAnimationGroupPrivate::animationRemoved(index, a1);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationGroupPrivate::animationInsertedAt(qsizetype a0)
  void animationInsertedAt(qsizetype a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQParallelAnimationGroupPrivateCall1 call = reinterpret_cast<CuteQParallelAnimationGroupPrivateCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAnimationGroupPrivate::animationInsertedAt(a0);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQParallelAnimationGroupPrivateCall2 call = reinterpret_cast<CuteQParallelAnimationGroupPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QParallelAnimationGroup *QParallelAnimationGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QParallelAnimationGroup *ritual_ZN30QParallelAnimationGroupPrivate6q_funcEv(
    QParallelAnimationGroupPrivate *self) {
  return self->q_func();
}

//  const QParallelAnimationGroup *QParallelAnimationGroupPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QParallelAnimationGroup *ritual_ZNK30QParallelAnimationGroupPrivate6q_funcEv(
    const QParallelAnimationGroupPrivate *self) {
  return self->q_func();
}

//  bool
//      QParallelAnimationGroupPrivate::shouldAnimationStart(QAbstractAnimati
//      on *animation, bool startIfAtEnd) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QParallelAnimationGroupPrivate20shouldAnimationStartEP18QAbstractAnimationb(
    const QParallelAnimationGroupPrivate *self,
    QAbstractAnimation *animation,
    bool startIfAtEnd) {
  return self->shouldAnimationStart(animation, startIfAtEnd);
}

//  void QParallelAnimationGroupPrivate::applyGroupState(QAbstractAnimation
//      *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QParallelAnimationGroupPrivate15applyGroupStateEP18QAbstractAnimation(
    QParallelAnimationGroupPrivate *self,
    QAbstractAnimation *animation) {
  self->applyGroupState(animation);
}

//  bool QParallelAnimationGroupPrivate::isUncontrolledAnimationFinished(QAbs
//      tractAnimation *anim) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QParallelAnimationGroupPrivate31isUncontrolledAnimationFinishedEP18QAbstractAnimation(
    const QParallelAnimationGroupPrivate *self,
    QAbstractAnimation *anim) {
  return self->isUncontrolledAnimationFinished(anim);
}

//  void QParallelAnimationGroupPrivate::connectUncontrolledAnimations()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QParallelAnimationGroupPrivate29connectUncontrolledAnimationsEv(
    QParallelAnimationGroupPrivate *self) {
  self->connectUncontrolledAnimations();
}

//  void QParallelAnimationGroupPrivate::animationRemoved(qsizetype index,
//      QAbstractAnimation *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QParallelAnimationGroupPrivate16animationRemovedExP18QAbstractAnimation(
    QParallelAnimationGroupPrivate *self,
    qsizetype index,
    QAbstractAnimation *a1) {
  self->animationRemoved(index, a1);
}

//  a Python function taken by a CuteQParallelAnimationGroupPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QParallelAnimationGroupPrivate(
    QParallelAnimationGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQParallelAnimationGroupPrivate *>(self)->take(key, call);
}

//  void QParallelAnimationGroupPrivate::animationRemoved(qsizetype index,
//      QAbstractAnimation *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QParallelAnimationGroupPrivate16animationRemovedExP18QAbstractAnimation(
    QParallelAnimationGroupPrivate *self,
    qsizetype index,
    QAbstractAnimation *a1) {
  self->QParallelAnimationGroupPrivate::animationRemoved(index, a1);
}

//  void QParallelAnimationGroupPrivate::disconnectUncontrolledAnim
//      ations()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QParallelAnimationGroupPrivate32disconnectUncontrolledAnimationsEv(
    QParallelAnimationGroupPrivate *self) {
  self->disconnectUncontrolledAnimations();
}

//  void QParallelAnimationGroupPrivate::_q_uncontrolledAnimationF
//      inished()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QParallelAnimationGroupPrivate32_q_uncontrolledAnimationFinishedEv(
    QParallelAnimationGroupPrivate *self) {
  self->_q_uncontrolledAnimationFinished();
}

#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qparallelanimationgroup_p.h>
#include <QtCore/qanimationgroup.h>
#include <QtCore/private/qanimationgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 37, as local:qparallelanimationgroup.cpp:AnimationTimeHashIt
typedef QHash<QAbstractAnimation*, int>::Iterator AnimationTimeHashIt;

//  from src/corelib/animation/qparallelanimationgroup.cpp, line 38, as local:qparallelanimationgroup.cpp:AnimationTimeHashConstIt
typedef QHash<QAbstractAnimation*, int>::ConstIterator AnimationTimeHashConstIt;

//  -----------------------------------------------------------------------

//  QParallelAnimationGroupPrivate::QParallelAnimationGroupPrivate()
extern "C" Q_DECL_EXPORT
QParallelAnimationGroupPrivate *ritual_ZN30QParallelAnimationGroupPrivateC1Ev() {
  return new CuteQParallelAnimationGroupPrivate();
}

//  reads the data member int QParallelAnimationGroupPrivate::lastLoop
extern "C" Q_DECL_EXPORT
int ritual_get_30QParallelAnimationGroupPrivate8lastLoop(
    QParallelAnimationGroupPrivate *self) {
  return self->lastLoop;
}

//  writes the data member int QParallelAnimationGroupPrivate::lastLoop
extern "C" Q_DECL_EXPORT
void ritual_set_30QParallelAnimationGroupPrivate8lastLoop(
    QParallelAnimationGroupPrivate *self,
    int value) {
  self->lastLoop = value;
}

//  reads the data member int QParallelAnimationGroupPrivate::lastCurrentTime
extern "C" Q_DECL_EXPORT
int ritual_get_30QParallelAnimationGroupPrivate15lastCurrentTime(
    QParallelAnimationGroupPrivate *self) {
  return self->lastCurrentTime;
}

//  writes the data member int
//      QParallelAnimationGroupPrivate::lastCurrentTime
extern "C" Q_DECL_EXPORT
void ritual_set_30QParallelAnimationGroupPrivate15lastCurrentTime(
    QParallelAnimationGroupPrivate *self,
    int value) {
  self->lastCurrentTime = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member QHash<QAbstractAnimation *, int>
//      QParallelAnimationGroupPrivate::uncontrolledFinishTime
extern "C" Q_DECL_EXPORT
QHash<QAbstractAnimation *, int> *ritual_get_30QParallelAnimationGroupPrivate22uncontrolledFinishTime(
    QParallelAnimationGroupPrivate *self) {
  return &self->uncontrolledFinishTime;
}

//  writes the data member QHash<QAbstractAnimation *, int>
//      QParallelAnimationGroupPrivate::uncontrolledFinishTime
extern "C" Q_DECL_EXPORT
void ritual_set_30QParallelAnimationGroupPrivate22uncontrolledFinishTime(
    QParallelAnimationGroupPrivate *self,
    const QHash<QAbstractAnimation *, int> *value) {
  self->uncontrolledFinishTime = *value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  the QMetaType of QParallelAnimationGroupPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QParallelAnimationGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QParallelAnimationGroupPrivate>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
