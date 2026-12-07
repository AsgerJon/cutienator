//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemanimation_p.h>
#include <QtQuick/private/qquickitemanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickPathAnimationPrivate that Python can take functions over in. Every QQuickPathAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPathAnimationPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationPrivateCall2)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationPrivateCall3)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickPathAnimationPrivate : public QQuickPathAnimationPrivate {
public:
  using QQuickPathAnimationPrivate::QQuickPathAnimationPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener17animationFinishedEP21QAbstractAnimationJob")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener21animationStateChangedEP21QAbstractAnimationJobNS0_5StateES2_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentLoopChangedEP21QAbstractAnimationJob")) {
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
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPathAnimationPrivateCall0 call = reinterpret_cast<CuteQQuickPathAnimationPrivateCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimationPrivate::animationFinished(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPathAnimationPrivateCall1 call = reinterpret_cast<CuteQQuickPathAnimationPrivateCall1>(taken[1]);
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
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPathAnimationPrivateCall2 call = reinterpret_cast<CuteQQuickPathAnimationPrivateCall2>(taken[2]);
      call(this, a0, static_cast<int>(a1), static_cast<int>(a2), &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationStateChanged(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentLoopChanged(QAbstra
  //      ctAnimationJob *a0)
  void animationCurrentLoopChanged(QAbstractAnimationJob *a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPathAnimationPrivateCall3 call = reinterpret_cast<CuteQQuickPathAnimationPrivateCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentLoopChanged(a0);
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
      CuteQQuickPathAnimationPrivateCall4 call = reinterpret_cast<CuteQQuickPathAnimationPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickPathAnimation *QQuickPathAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPathAnimation *ritual_ZN26QQuickPathAnimationPrivate6q_funcEv(
    QQuickPathAnimationPrivate *self) {
  return self->q_func();
}

//  const QQuickPathAnimation *QQuickPathAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPathAnimation *ritual_ZNK26QQuickPathAnimationPrivate6q_funcEv(
    const QQuickPathAnimationPrivate *self) {
  return self->q_func();
}

//  QQuickPathAnimationPrivate::QQuickPathAnimationPrivate()
extern "C" Q_DECL_EXPORT
QQuickPathAnimationPrivate *ritual_ZN26QQuickPathAnimationPrivateC1Ev() {
  return new CuteQQuickPathAnimationPrivate();
}

//  a Python function taken by a CuteQQuickPathAnimationPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPathAnimationPrivate(
    QQuickPathAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPathAnimationPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#include <QtCore/qpoint.h>
#include <QtCore/qeasingcurve.h>

//  reads the data member QQuickPath * QQuickPathAnimationPrivate::path
extern "C" Q_DECL_EXPORT
QQuickPath *ritual_get_26QQuickPathAnimationPrivate4path(
    QQuickPathAnimationPrivate *self) {
  return self->path;
}

//  writes the data member QQuickPath * QQuickPathAnimationPrivate::path
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate4path(
    QQuickPathAnimationPrivate *self,
    QQuickPath *value) {
  self->path = value;
}

//  reads the data member QQuickItem * QQuickPathAnimationPrivate::target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_26QQuickPathAnimationPrivate6target(
    QQuickPathAnimationPrivate *self) {
  return self->target;
}

//  writes the data member QQuickItem * QQuickPathAnimationPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate6target(
    QQuickPathAnimationPrivate *self,
    QQuickItem *value) {
  self->target = value;
}

//  reads the data member QQuickPathAnimation::Orientation
//      QQuickPathAnimationPrivate::orientation
extern "C" Q_DECL_EXPORT
QQuickPathAnimation::Orientation ritual_get_26QQuickPathAnimationPrivate11orientation(
    QQuickPathAnimationPrivate *self) {
  return self->orientation;
}

//  writes the data member QQuickPathAnimation::Orientation
//      QQuickPathAnimationPrivate::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate11orientation(
    QQuickPathAnimationPrivate *self,
    QQuickPathAnimation::Orientation value) {
  self->orientation = value;
}

//  reads the data member QPointF QQuickPathAnimationPrivate::anchorPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_26QQuickPathAnimationPrivate11anchorPoint(
    QQuickPathAnimationPrivate *self) {
  return &self->anchorPoint;
}

//  writes the data member QPointF QQuickPathAnimationPrivate::anchorPoint
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate11anchorPoint(
    QQuickPathAnimationPrivate *self,
    const QPointF *value) {
  self->anchorPoint = *value;
}

//  reads the data member qreal QQuickPathAnimationPrivate::entryDuration
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickPathAnimationPrivate13entryDuration(
    QQuickPathAnimationPrivate *self) {
  return self->entryDuration;
}

//  writes the data member qreal QQuickPathAnimationPrivate::entryDuration
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate13entryDuration(
    QQuickPathAnimationPrivate *self,
    qreal value) {
  self->entryDuration = value;
}

//  reads the data member qreal QQuickPathAnimationPrivate::exitDuration
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickPathAnimationPrivate12exitDuration(
    QQuickPathAnimationPrivate *self) {
  return self->exitDuration;
}

//  writes the data member qreal QQuickPathAnimationPrivate::exitDuration
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate12exitDuration(
    QQuickPathAnimationPrivate *self,
    qreal value) {
  self->exitDuration = value;
}

//  reads the data member int QQuickPathAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickPathAnimationPrivate8duration(
    QQuickPathAnimationPrivate *self) {
  return self->duration;
}

//  writes the data member int QQuickPathAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate8duration(
    QQuickPathAnimationPrivate *self,
    int value) {
  self->duration = value;
}

//  reads the data member QEasingCurve
//      QQuickPathAnimationPrivate::easingCurve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_26QQuickPathAnimationPrivate11easingCurve(
    QQuickPathAnimationPrivate *self) {
  return &self->easingCurve;
}

//  writes the data member QEasingCurve
//      QQuickPathAnimationPrivate::easingCurve
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate11easingCurve(
    QQuickPathAnimationPrivate *self,
    const QEasingCurve *value) {
  self->easingCurve = *value;
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/qquickitem.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(quick_path)

//  reads the data member QHash<QQuickItem *, QQuickPathAnimationAnimator *>
//      QQuickPathAnimationPrivate::activeAnimations
extern "C" Q_DECL_EXPORT
QHash<QQuickItem *, QQuickPathAnimationAnimator *> *ritual_get_26QQuickPathAnimationPrivate16activeAnimations(
    QQuickPathAnimationPrivate *self) {
  return &self->activeAnimations;
}

//  writes the data member QHash<QQuickItem *, QQuickPathAnimationAnimator *>
//      QQuickPathAnimationPrivate::activeAnimations
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickPathAnimationPrivate16activeAnimations(
    QQuickPathAnimationPrivate *self,
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *value) {
  self->activeAnimations = *value;
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickPathAnimationPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPathAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPathAnimationPrivate>());
}

#endif  // QT_CONFIG(quick_path)
