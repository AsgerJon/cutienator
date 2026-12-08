//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemanimation_p.h>
#include <QtQuick/private/qquickitemanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickAnchorAnimationPrivate that Python can take functions over in. Every QQuickAnchorAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnchorAnimationPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickAnchorAnimationPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnchorAnimationPrivateCall2)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnchorAnimationPrivateCall3)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickAnchorAnimationPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickAnchorAnimationPrivate : public QQuickAnchorAnimationPrivate {
public:
  using QQuickAnchorAnimationPrivate::QQuickAnchorAnimationPrivate;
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
      CuteQQuickAnchorAnimationPrivateCall0 call = reinterpret_cast<CuteQQuickAnchorAnimationPrivateCall0>(taken[0]);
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
      CuteQQuickAnchorAnimationPrivateCall1 call = reinterpret_cast<CuteQQuickAnchorAnimationPrivateCall1>(taken[1]);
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
      CuteQQuickAnchorAnimationPrivateCall2 call = reinterpret_cast<CuteQQuickAnchorAnimationPrivateCall2>(taken[2]);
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
      CuteQQuickAnchorAnimationPrivateCall3 call = reinterpret_cast<CuteQQuickAnchorAnimationPrivateCall3>(taken[3]);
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
      CuteQQuickAnchorAnimationPrivateCall4 call = reinterpret_cast<CuteQQuickAnchorAnimationPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickAnchorAnimation *QQuickAnchorAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickAnchorAnimation *ritual_ZN28QQuickAnchorAnimationPrivate6q_funcEv(
    QQuickAnchorAnimationPrivate *self) {
  return self->q_func();
}

//  const QQuickAnchorAnimation *QQuickAnchorAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickAnchorAnimation *ritual_ZNK28QQuickAnchorAnimationPrivate6q_funcEv(
    const QQuickAnchorAnimationPrivate *self) {
  return self->q_func();
}

//  QQuickAnchorAnimationPrivate::QQuickAnchorAnimationPrivate()
extern "C" Q_DECL_EXPORT
QQuickAnchorAnimationPrivate *ritual_ZN28QQuickAnchorAnimationPrivateC1Ev() {
  return new CuteQQuickAnchorAnimationPrivate();
}

//  a Python function taken by a CuteQQuickAnchorAnimationPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnchorAnimationPrivate(
    QQuickAnchorAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnchorAnimationPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qeasingcurve.h>
#include <QtQuick/qquickitem.h>
#include <QtCore/qlist.h>

//  reads the data member QVariantAnimation::Interpolator
//      QQuickAnchorAnimationPrivate::interpolator
extern "C" Q_DECL_EXPORT
void *ritual_get_28QQuickAnchorAnimationPrivate12interpolator(
    QQuickAnchorAnimationPrivate *self) {
  return reinterpret_cast<void *>(self->interpolator);
}

//  writes the data member QVariantAnimation::Interpolator
//      QQuickAnchorAnimationPrivate::interpolator
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickAnchorAnimationPrivate12interpolator(
    QQuickAnchorAnimationPrivate *self,
    void *value) {
  self->interpolator = reinterpret_cast<QVariantAnimation::Interpolator>(value);
}

//  reads the data member int QQuickAnchorAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickAnchorAnimationPrivate8duration(
    QQuickAnchorAnimationPrivate *self) {
  return self->duration;
}

//  writes the data member int QQuickAnchorAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickAnchorAnimationPrivate8duration(
    QQuickAnchorAnimationPrivate *self,
    int value) {
  self->duration = value;
}

//  reads the data member QEasingCurve QQuickAnchorAnimationPrivate::easing
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_28QQuickAnchorAnimationPrivate6easing(
    QQuickAnchorAnimationPrivate *self) {
  return &self->easing;
}

//  writes the data member QEasingCurve QQuickAnchorAnimationPrivate::easing
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickAnchorAnimationPrivate6easing(
    QQuickAnchorAnimationPrivate *self,
    const QEasingCurve *value) {
  self->easing = *value;
}

//  reads the data member QList<QQuickItem *>
//      QQuickAnchorAnimationPrivate::targets
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_28QQuickAnchorAnimationPrivate7targets(
    QQuickAnchorAnimationPrivate *self) {
  return &self->targets;
}

//  writes the data member QList<QQuickItem *>
//      QQuickAnchorAnimationPrivate::targets
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickAnchorAnimationPrivate7targets(
    QQuickAnchorAnimationPrivate *self,
    const QList<QQuickItem *> *value) {
  self->targets = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickAnchorAnimationPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickAnchorAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickAnchorAnimationPrivate>());
}
