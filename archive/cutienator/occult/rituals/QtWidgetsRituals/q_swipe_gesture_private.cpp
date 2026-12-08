//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qgesture.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgesture_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSwipeGesturePrivate that Python can take functions over in. Every QSwipeGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSwipeGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSwipeGesturePrivate : public QSwipeGesturePrivate {
public:
  using QSwipeGesturePrivate::QSwipeGesturePrivate;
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
      CuteQSwipeGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQSwipeGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSwipeGesture *QSwipeGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QSwipeGesture *ritual_ZN20QSwipeGesturePrivate6q_funcEv(
    QSwipeGesturePrivate *self) {
  return self->q_func();
}

//  const QSwipeGesture *QSwipeGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSwipeGesture *ritual_ZNK20QSwipeGesturePrivate6q_funcEv(
    const QSwipeGesturePrivate *self) {
  return self->q_func();
}

//  QSwipeGesturePrivate::QSwipeGesturePrivate()
extern "C" Q_DECL_EXPORT
QSwipeGesturePrivate *ritual_ZN20QSwipeGesturePrivateC1Ev() {
  return new CuteQSwipeGesturePrivate();
}

//  qreal QSwipeGesturePrivate::velocity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QSwipeGesturePrivate8velocityEv(
    const QSwipeGesturePrivate *self) {
  return self->velocity();
}

//  void QSwipeGesturePrivate::setVelocity(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSwipeGesturePrivate11setVelocityEd(
    QSwipeGesturePrivate *self,
    qreal value) {
  self->setVelocity(value);
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qelapsedtimer.h>

//  reads the data member QSwipeGesture::SwipeDirection
//      QSwipeGesturePrivate::horizontalDirection
extern "C" Q_DECL_EXPORT
QSwipeGesture::SwipeDirection ritual_get_20QSwipeGesturePrivate19horizontalDirection(
    QSwipeGesturePrivate *self) {
  return self->horizontalDirection;
}

//  writes the data member QSwipeGesture::SwipeDirection
//      QSwipeGesturePrivate::horizontalDirection
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate19horizontalDirection(
    QSwipeGesturePrivate *self,
    QSwipeGesture::SwipeDirection value) {
  self->horizontalDirection = value;
}

//  reads the data member QSwipeGesture::SwipeDirection
//      QSwipeGesturePrivate::verticalDirection
extern "C" Q_DECL_EXPORT
QSwipeGesture::SwipeDirection ritual_get_20QSwipeGesturePrivate17verticalDirection(
    QSwipeGesturePrivate *self) {
  return self->verticalDirection;
}

//  writes the data member QSwipeGesture::SwipeDirection
//      QSwipeGesturePrivate::verticalDirection
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate17verticalDirection(
    QSwipeGesturePrivate *self,
    QSwipeGesture::SwipeDirection value) {
  self->verticalDirection = value;
}

//  reads the data member qreal QSwipeGesturePrivate::swipeAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QSwipeGesturePrivate10swipeAngle(
    QSwipeGesturePrivate *self) {
  return self->swipeAngle;
}

//  writes the data member qreal QSwipeGesturePrivate::swipeAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate10swipeAngle(
    QSwipeGesturePrivate *self,
    qreal value) {
  self->swipeAngle = value;
}

//  reads the data member State QSwipeGesturePrivate::state
extern "C" Q_DECL_EXPORT
QSwipeGesturePrivate::State ritual_get_20QSwipeGesturePrivate5state(
    QSwipeGesturePrivate *self) {
  return self->state;
}

//  writes the data member State QSwipeGesturePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate5state(
    QSwipeGesturePrivate *self,
    QSwipeGesturePrivate::State value) {
  self->state = value;
}

//  reads the data member qreal QSwipeGesturePrivate::velocityValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QSwipeGesturePrivate13velocityValue(
    QSwipeGesturePrivate *self) {
  return self->velocityValue;
}

//  writes the data member qreal QSwipeGesturePrivate::velocityValue
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate13velocityValue(
    QSwipeGesturePrivate *self,
    qreal value) {
  self->velocityValue = value;
}

//  reads the data member QElapsedTimer QSwipeGesturePrivate::time
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_20QSwipeGesturePrivate4time(
    QSwipeGesturePrivate *self) {
  return &self->time;
}

//  writes the data member QElapsedTimer QSwipeGesturePrivate::time
extern "C" Q_DECL_EXPORT
void ritual_set_20QSwipeGesturePrivate4time(
    QSwipeGesturePrivate *self,
    const QElapsedTimer *value) {
  self->time = *value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQSwipeGesturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSwipeGesturePrivate(
    QSwipeGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSwipeGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QSwipeGesturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSwipeGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QSwipeGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
