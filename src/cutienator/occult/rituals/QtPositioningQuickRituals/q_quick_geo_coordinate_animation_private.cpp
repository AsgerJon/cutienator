//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qquickgeocoordinateanimation_p_p.h
//  , Qt 6.12.0. Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/private/qquickgeocoordinateanimation_p.h>
#include <QtPositioningQuick/private/qquickgeocoordinateanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickGeoCoordinateAnimationPrivate that Python can take functions over in. Every QQuickGeoCoordinateAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickGeoCoordinateAnimationPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickGeoCoordinateAnimationPrivateCall1)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickGeoCoordinateAnimationPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickGeoCoordinateAnimationPrivateCall3)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickGeoCoordinateAnimationPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickGeoCoordinateAnimationPrivate : public QQuickGeoCoordinateAnimationPrivate {
public:
  using QQuickGeoCoordinateAnimationPrivate::QQuickGeoCoordinateAnimationPrivate;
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
  //  void QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(QAbs
  //      tractAnimationJob *job)
  void animationCurrentLoopChanged(QAbstractAnimationJob *job) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickGeoCoordinateAnimationPrivateCall0 call = reinterpret_cast<CuteQQuickGeoCoordinateAnimationPrivateCall0>(taken[0]);
      call(this, job, &handled);
      if (handled) return;
    }
    QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(job);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickGeoCoordinateAnimationPrivateCall1 call = reinterpret_cast<CuteQQuickGeoCoordinateAnimationPrivateCall1>(taken[1]);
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
      CuteQQuickGeoCoordinateAnimationPrivateCall2 call = reinterpret_cast<CuteQQuickGeoCoordinateAnimationPrivateCall2>(taken[2]);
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
      CuteQQuickGeoCoordinateAnimationPrivateCall3 call = reinterpret_cast<CuteQQuickGeoCoordinateAnimationPrivateCall3>(taken[3]);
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
      CuteQQuickGeoCoordinateAnimationPrivateCall4 call = reinterpret_cast<CuteQQuickGeoCoordinateAnimationPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickGeoCoordinateAnimation
//      *QQuickGeoCoordinateAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickGeoCoordinateAnimation *ritual_ZN35QQuickGeoCoordinateAnimationPrivate6q_funcEv(
    QQuickGeoCoordinateAnimationPrivate *self) {
  return self->q_func();
}

//  const QQuickGeoCoordinateAnimation
//      *QQuickGeoCoordinateAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickGeoCoordinateAnimation *ritual_ZNK35QQuickGeoCoordinateAnimationPrivate6q_funcEv(
    const QQuickGeoCoordinateAnimationPrivate *self) {
  return self->q_func();
}

//  void QQuickGeoCoordinateAnimationPrivate::setDirection(QQuickGeoCoordinat
//      eAnimation::Direction direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQuickGeoCoordinateAnimationPrivate12setDirectionEN28QQuickGeoCoordinateAnimation9DirectionE(
    QQuickGeoCoordinateAnimationPrivate *self,
    QQuickGeoCoordinateAnimation::Direction direction) {
  self->setDirection(direction);
}

//  void QQuickGeoCoordinateAnimationPrivate::directionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQuickGeoCoordinateAnimationPrivate16directionChangedEv(
    QQuickGeoCoordinateAnimationPrivate *self) {
  self->directionChanged();
}

//  size_t
//      QQuickGeoCoordinateAnimationPrivate::_qt_property_m_direction_offset(
//      )
extern "C" Q_DECL_EXPORT
size_t ritual_ZN35QQuickGeoCoordinateAnimationPrivate31_qt_property_m_direction_offsetEv() {
  return QQuickGeoCoordinateAnimationPrivate::_qt_property_m_direction_offset();
}

//  a Python function taken by a CuteQQuickGeoCoordinateAnimationPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickGeoCoordinateAnimationPrivate(
    QQuickGeoCoordinateAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickGeoCoordinateAnimationPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGeoCoordinateAnimationPrivate::QQuickGeoCoordinateAnimationPrivate(
//      )
extern "C" Q_DECL_EXPORT
QQuickGeoCoordinateAnimationPrivate *ritual_ZN35QQuickGeoCoordinateAnimationPrivateC1Ev() {
  return new CuteQQuickGeoCoordinateAnimationPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGeoCoordinateAnimationPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGeoCoordinateAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickGeoCoordinateAnimationPrivate>());
}
