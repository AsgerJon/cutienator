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

//  A QPanGesturePrivate that Python can take functions over in. Every QPanGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPanGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPanGesturePrivate : public QPanGesturePrivate {
public:
  using QPanGesturePrivate::QPanGesturePrivate;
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
      CuteQPanGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQPanGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPanGesture *QPanGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPanGesture *ritual_ZN18QPanGesturePrivate6q_funcEv(
    QPanGesturePrivate *self) {
  return self->q_func();
}

//  const QPanGesture *QPanGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPanGesture *ritual_ZNK18QPanGesturePrivate6q_funcEv(
    const QPanGesturePrivate *self) {
  return self->q_func();
}

//  QPanGesturePrivate::QPanGesturePrivate()
extern "C" Q_DECL_EXPORT
QPanGesturePrivate *ritual_ZN18QPanGesturePrivateC1Ev() {
  return new CuteQPanGesturePrivate();
}

//  qreal QPanGesturePrivate::horizontalVelocity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QPanGesturePrivate18horizontalVelocityEv(
    const QPanGesturePrivate *self) {
  return self->horizontalVelocity();
}

//  void QPanGesturePrivate::setHorizontalVelocity(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPanGesturePrivate21setHorizontalVelocityEd(
    QPanGesturePrivate *self,
    qreal value) {
  self->setHorizontalVelocity(value);
}

//  qreal QPanGesturePrivate::verticalVelocity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QPanGesturePrivate16verticalVelocityEv(
    const QPanGesturePrivate *self) {
  return self->verticalVelocity();
}

//  void QPanGesturePrivate::setVerticalVelocity(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPanGesturePrivate19setVerticalVelocityEd(
    QPanGesturePrivate *self,
    qreal value) {
  self->setVerticalVelocity(value);
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QPanGesturePrivate::lastOffset
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QPanGesturePrivate10lastOffset(
    QPanGesturePrivate *self) {
  return &self->lastOffset;
}

//  writes the data member QPointF QPanGesturePrivate::lastOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate10lastOffset(
    QPanGesturePrivate *self,
    const QPointF *value) {
  self->lastOffset = *value;
}

//  reads the data member QPointF QPanGesturePrivate::offset
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QPanGesturePrivate6offset(QPanGesturePrivate *self) {
  return &self->offset;
}

//  writes the data member QPointF QPanGesturePrivate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate6offset(
    QPanGesturePrivate *self,
    const QPointF *value) {
  self->offset = *value;
}

//  reads the data member QPoint QPanGesturePrivate::startPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18QPanGesturePrivate13startPosition(
    QPanGesturePrivate *self) {
  return &self->startPosition;
}

//  writes the data member QPoint QPanGesturePrivate::startPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate13startPosition(
    QPanGesturePrivate *self,
    const QPoint *value) {
  self->startPosition = *value;
}

//  reads the data member qreal QPanGesturePrivate::acceleration
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QPanGesturePrivate12acceleration(
    QPanGesturePrivate *self) {
  return self->acceleration;
}

//  writes the data member qreal QPanGesturePrivate::acceleration
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate12acceleration(
    QPanGesturePrivate *self,
    qreal value) {
  self->acceleration = value;
}

//  reads the data member qreal QPanGesturePrivate::xVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QPanGesturePrivate9xVelocity(QPanGesturePrivate *self) {
  return self->xVelocity;
}

//  writes the data member qreal QPanGesturePrivate::xVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate9xVelocity(
    QPanGesturePrivate *self,
    qreal value) {
  self->xVelocity = value;
}

//  reads the data member qreal QPanGesturePrivate::yVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QPanGesturePrivate9yVelocity(QPanGesturePrivate *self) {
  return self->yVelocity;
}

//  writes the data member qreal QPanGesturePrivate::yVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate9yVelocity(
    QPanGesturePrivate *self,
    qreal value) {
  self->yVelocity = value;
}

//  reads the data member int QPanGesturePrivate::pointCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QPanGesturePrivate10pointCount(QPanGesturePrivate *self) {
  return self->pointCount;
}

//  writes the data member int QPanGesturePrivate::pointCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QPanGesturePrivate10pointCount(
    QPanGesturePrivate *self,
    int value) {
  self->pointCount = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQPanGesturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPanGesturePrivate(
    QPanGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPanGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QPanGesturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPanGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QPanGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
