//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#include <QtQuick/private/qquickanimatorjob_p.h>
#include <QtQuick/private/qquickstatechangescript_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQml/qqmlpropertyvaluesource.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlexpression.h>
#include <QtQml/private/qqmlstringconverters_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQml/private/qqmlvaluetype_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtCore/qfile.h>
#include <QtQml/private/qparallelanimationgroupjob_p.h>
#include <QtQml/private/qsequentialanimationgroupjob_p.h>
#include <QtCore/qset.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1784, as _ZN27QQuickAnimationGroupPrivate27animationCurrentLoopChangedEP21QAbstractAnimationJob
inline void QQuickAnimationGroupPrivate::animationCurrentLoopChanged(QAbstractAnimationJob *)
{
    if (!animationDirty)
        return;
    restartFromCurrentLoop();
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1712, as _ZN27QQuickAnimationGroupPrivate16append_animationEP16QQmlListPropertyI23QQuickAbstractAnimationEPS1_
inline void QQuickAnimationGroupPrivate::append_animation(QQmlListProperty<QQuickAbstractAnimation> *list, QQuickAbstractAnimation *a)
{
    QQuickAnimationGroup *q = qmlobject_cast<QQuickAnimationGroup *>(list->object);
    if (q && a)
        a->setGroup(q);
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1719, as _ZN27QQuickAnimationGroupPrivate12at_animationEP16QQmlListPropertyI23QQuickAbstractAnimationEx
inline QQuickAbstractAnimation *QQuickAnimationGroupPrivate::at_animation(QQmlListProperty<QQuickAbstractAnimation> *list, qsizetype index)
{
    if (auto q = qmlobject_cast<QQuickAnimationGroup *>(list->object))
        return q->d_func()->animations.at(index);
    return nullptr;
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1726, as _ZN27QQuickAnimationGroupPrivate15count_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE
inline qsizetype QQuickAnimationGroupPrivate::count_animation(QQmlListProperty<QQuickAbstractAnimation> *list)
{
    if (auto q = qmlobject_cast<QQuickAnimationGroup *>(list->object))
        return q->d_func()->animations.size();
    return 0;
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1733, as _ZN27QQuickAnimationGroupPrivate15clear_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE
inline void QQuickAnimationGroupPrivate::clear_animation(QQmlListProperty<QQuickAbstractAnimation> *list)
{
    QQuickAnimationGroup *q = qobject_cast<QQuickAnimationGroup *>(list->object);
    if (q) {
        while (q->d_func()->animations.size()) {
            QQuickAbstractAnimation *firstAnim = q->d_func()->animations.at(0);
            firstAnim->setGroup(nullptr);
        }
    }
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1744, as _ZN27QQuickAnimationGroupPrivate17replace_animationEP16QQmlListPropertyI23QQuickAbstractAnimationExPS1_
inline void QQuickAnimationGroupPrivate::replace_animation(QQmlListProperty<QQuickAbstractAnimation> *list,
                                                    qsizetype i, QQuickAbstractAnimation *a)
{
    if (auto *q = qmlobject_cast<QQuickAnimationGroup *>(list->object)) {
        if (QQuickAbstractAnimation *anim = q->d_func()->animations.at(i))
            anim->setGroup(nullptr);
        if (a)
            a->setGroup(q, i);
    }
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1755, as _ZN27QQuickAnimationGroupPrivate20removeLast_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE
inline void QQuickAnimationGroupPrivate::removeLast_animation(QQmlListProperty<QQuickAbstractAnimation> *list)
{
    if (auto *q = qobject_cast<QQuickAnimationGroup *>(list->object))
        q->d_func()->animations.last()->setGroup(nullptr);
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1761, as _ZN27QQuickAnimationGroupPrivate22restartFromCurrentLoopEv
inline void QQuickAnimationGroupPrivate::restartFromCurrentLoop()
{
    Q_Q(QQuickAnimationGroup);
    if (!animationDirty)
        return;

    animationDirty = false;

    Q_ASSERT(animationInstance);
    const int currentLoop = animationInstance->currentLoop();

    QSignalBlocker signalBlocker(q);
    q->stop();
    q->start();

    Q_ASSERT(animationInstance);
    // Restarting adjusts animationInstance's loopCount
    // Since we just want to start it from this loop,
    // it will be restored again.
    if (loopCount != -1)
        animationInstance->setLoopCount(loopCount - currentLoop);
}
//  -----------------------------------------------------------------------

//  A QQuickAnimationGroupPrivate that Python can take functions over in. Every QQuickAnimationGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnimationGroupPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnimationGroupPrivateCall1)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickAnimationGroupPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnimationGroupPrivateCall3)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnimationGroupPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickAnimationGroupPrivate : public QQuickAnimationGroupPrivate {
public:
  using QQuickAnimationGroupPrivate::QQuickAnimationGroupPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentLoopChangedEP21QAbstractAnimationJob")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener17animationFinishedEP21QAbstractAnimationJob")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener21animationStateChangedEP21QAbstractAnimationJobNS0_5StateES2_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentTimeChangedEP21QAbstractAnimationJobi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  void QQuickAnimationGroupPrivate::animationCurrentLoopChanged(QAbstra
  //      ctAnimationJob *job)
  void animationCurrentLoopChanged(QAbstractAnimationJob *job) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickAnimationGroupPrivateCall0 call = reinterpret_cast<CuteQQuickAnimationGroupPrivateCall0>(taken[0]);
      call(this, job, &handled);
      if (handled) return;
    }
    QQuickAnimationGroupPrivate::animationCurrentLoopChanged(job);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickAnimationGroupPrivateCall1 call = reinterpret_cast<CuteQQuickAnimationGroupPrivateCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimationPrivate::animationFinished(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickAnimationGroupPrivateCall2 call = reinterpret_cast<CuteQQuickAnimationGroupPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationStateChanged(QAbstractAnim
  //      ationJob *a0, QAbstractAnimationJob::State a1,
  //      QAbstractAnimationJob::State a2)
  void animationStateChanged(
      QAbstractAnimationJob *a0,
      QAbstractAnimationJob::State a1,
      QAbstractAnimationJob::State a2) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickAnimationGroupPrivateCall3 call = reinterpret_cast<CuteQQuickAnimationGroupPrivateCall3>(taken[3]);
      call(this, a0, static_cast<int>(a1), static_cast<int>(a2), &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationStateChanged(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentTimeChanged(QAbstra
  //      ctAnimationJob *a0, int a1)
  void animationCurrentTimeChanged(
      QAbstractAnimationJob *a0,
      int a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickAnimationGroupPrivateCall4 call = reinterpret_cast<CuteQQuickAnimationGroupPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickAnimationGroup *QQuickAnimationGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickAnimationGroup *ritual_ZN27QQuickAnimationGroupPrivate6q_funcEv(
    QQuickAnimationGroupPrivate *self) {
  return self->q_func();
}

//  const QQuickAnimationGroup *QQuickAnimationGroupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickAnimationGroup *ritual_ZNK27QQuickAnimationGroupPrivate6q_funcEv(
    const QQuickAnimationGroupPrivate *self) {
  return self->q_func();
}

//  QQuickAnimationGroupPrivate::QQuickAnimationGroupPrivate()
extern "C" Q_DECL_EXPORT
QQuickAnimationGroupPrivate *ritual_ZN27QQuickAnimationGroupPrivateC1Ev() {
  return new CuteQQuickAnimationGroupPrivate();
}

//  void QQuickAnimationGroupPrivate::append_animation(QQmlListProperty<QQuic
//      kAbstractAnimation> *list, QQuickAbstractAnimation *role)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate16append_animationEP16QQmlListPropertyI23QQuickAbstractAnimationEPS1_(
    QQmlListProperty<QQuickAbstractAnimation> *list,
    QQuickAbstractAnimation *role) {
  QQuickAnimationGroupPrivate::append_animation(list, role);
}

//  QQuickAbstractAnimation *QQuickAnimationGroupPrivate::at_animation(QQmlLi
//      stProperty<QQuickAbstractAnimation> *list, qsizetype index)
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation *ritual_ZN27QQuickAnimationGroupPrivate12at_animationEP16QQmlListPropertyI23QQuickAbstractAnimationEx(
    QQmlListProperty<QQuickAbstractAnimation> *list,
    qsizetype index) {
  return QQuickAnimationGroupPrivate::at_animation(list, index);
}

//  qsizetype QQuickAnimationGroupPrivate::count_animation(QQmlListProperty<Q
//      QuickAbstractAnimation> *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN27QQuickAnimationGroupPrivate15count_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE(
    QQmlListProperty<QQuickAbstractAnimation> *list) {
  return QQuickAnimationGroupPrivate::count_animation(list);
}

//  void QQuickAnimationGroupPrivate::clear_animation(QQmlListProperty<QQuick
//      AbstractAnimation> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate15clear_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE(
    QQmlListProperty<QQuickAbstractAnimation> *list) {
  QQuickAnimationGroupPrivate::clear_animation(list);
}

//  void QQuickAnimationGroupPrivate::replace_animation(QQmlListProperty<QQui
//      ckAbstractAnimation> *list, qsizetype index, QQuickAbstractAnimation
//      *role)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate17replace_animationEP16QQmlListPropertyI23QQuickAbstractAnimationExPS1_(
    QQmlListProperty<QQuickAbstractAnimation> *list,
    qsizetype index,
    QQuickAbstractAnimation *role) {
  QQuickAnimationGroupPrivate::replace_animation(list, index, role);
}

//  void QQuickAnimationGroupPrivate::removeLast_animation(QQmlListProperty<Q
//      QuickAbstractAnimation> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate20removeLast_animationEP16QQmlListPropertyI23QQuickAbstractAnimationE(
    QQmlListProperty<QQuickAbstractAnimation> *list) {
  QQuickAnimationGroupPrivate::removeLast_animation(list);
}

//  void QQuickAnimationGroupPrivate::restartFromCurrentLoop()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate22restartFromCurrentLoopEv(
    QQuickAnimationGroupPrivate *self) {
  self->restartFromCurrentLoop();
}

//  void QQuickAnimationGroupPrivate::animationCurrentLoopChanged(QAbstractAn
//      imationJob *job)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickAnimationGroupPrivate27animationCurrentLoopChangedEP21QAbstractAnimationJob(
    QQuickAnimationGroupPrivate *self,
    QAbstractAnimationJob *job) {
  self->animationCurrentLoopChanged(job);
}

//  a Python function taken by a CuteQQuickAnimationGroupPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnimationGroupPrivate(
    QQuickAnimationGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnimationGroupPrivate *>(self)->take(key, call);
}

//  void QQuickAnimationGroupPrivate::animationCurrentLoopChanged(QAbstractAn
//      imationJob *job)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickAnimationGroupPrivate27animationCurrentLoopChangedEP21QAbstractAnimationJob(
    QQuickAnimationGroupPrivate *self,
    QAbstractAnimationJob *job) {
  self->QQuickAnimationGroupPrivate::animationCurrentLoopChanged(job);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<QQuickAbstractAnimation *>
//      QQuickAnimationGroupPrivate::animations
extern "C" Q_DECL_EXPORT
QList<QQuickAbstractAnimation *> *ritual_get_27QQuickAnimationGroupPrivate10animations(
    QQuickAnimationGroupPrivate *self) {
  return &self->animations;
}

//  writes the data member QList<QQuickAbstractAnimation *>
//      QQuickAnimationGroupPrivate::animations
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimationGroupPrivate10animations(
    QQuickAnimationGroupPrivate *self,
    const QList<QQuickAbstractAnimation *> *value) {
  self->animations = *value;
}

//  reads the data member bool QQuickAnimationGroupPrivate::animationDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickAnimationGroupPrivate14animationDirty(
    QQuickAnimationGroupPrivate *self) {
  return self->animationDirty;
}

//  writes the data member bool QQuickAnimationGroupPrivate::animationDirty
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimationGroupPrivate14animationDirty(
    QQuickAnimationGroupPrivate *self,
    bool value) {
  self->animationDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickAnimationGroupPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickAnimationGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickAnimationGroupPrivate>());
}
