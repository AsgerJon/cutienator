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

//  A QPinchGesturePrivate that Python can take functions over in. Every QPinchGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPinchGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPinchGesturePrivate : public QPinchGesturePrivate {
public:
  using QPinchGesturePrivate::QPinchGesturePrivate;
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
      CuteQPinchGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQPinchGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPinchGesture *QPinchGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPinchGesture *ritual_ZN20QPinchGesturePrivate6q_funcEv(
    QPinchGesturePrivate *self) {
  return self->q_func();
}

//  const QPinchGesture *QPinchGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPinchGesture *ritual_ZNK20QPinchGesturePrivate6q_funcEv(
    const QPinchGesturePrivate *self) {
  return self->q_func();
}

//  QPinchGesturePrivate::QPinchGesturePrivate()
extern "C" Q_DECL_EXPORT
QPinchGesturePrivate *ritual_ZN20QPinchGesturePrivateC1Ev() {
  return new CuteQPinchGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPinchGesture::ChangeFlags
//      QPinchGesturePrivate::totalChangeFlags
extern "C" Q_DECL_EXPORT
int ritual_get_20QPinchGesturePrivate16totalChangeFlags(
    QPinchGesturePrivate *self) {
  return static_cast<int>(self->totalChangeFlags.toInt());
}

//  writes the data member QPinchGesture::ChangeFlags
//      QPinchGesturePrivate::totalChangeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate16totalChangeFlags(
    QPinchGesturePrivate *self,
    int value) {
  self->totalChangeFlags = QFlags<QPinchGesture::ChangeFlag>::fromInt(value);
}

//  reads the data member QPinchGesture::ChangeFlags
//      QPinchGesturePrivate::changeFlags
extern "C" Q_DECL_EXPORT
int ritual_get_20QPinchGesturePrivate11changeFlags(
    QPinchGesturePrivate *self) {
  return static_cast<int>(self->changeFlags.toInt());
}

//  writes the data member QPinchGesture::ChangeFlags
//      QPinchGesturePrivate::changeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate11changeFlags(
    QPinchGesturePrivate *self,
    int value) {
  self->changeFlags = QFlags<QPinchGesture::ChangeFlag>::fromInt(value);
}

//  reads the data member QPointF QPinchGesturePrivate::startCenterPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_20QPinchGesturePrivate16startCenterPoint(
    QPinchGesturePrivate *self) {
  return &self->startCenterPoint;
}

//  writes the data member QPointF QPinchGesturePrivate::startCenterPoint
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate16startCenterPoint(
    QPinchGesturePrivate *self,
    const QPointF *value) {
  self->startCenterPoint = *value;
}

//  reads the data member QPointF QPinchGesturePrivate::lastCenterPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_20QPinchGesturePrivate15lastCenterPoint(
    QPinchGesturePrivate *self) {
  return &self->lastCenterPoint;
}

//  writes the data member QPointF QPinchGesturePrivate::lastCenterPoint
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate15lastCenterPoint(
    QPinchGesturePrivate *self,
    const QPointF *value) {
  self->lastCenterPoint = *value;
}

//  reads the data member QPointF QPinchGesturePrivate::centerPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_20QPinchGesturePrivate11centerPoint(
    QPinchGesturePrivate *self) {
  return &self->centerPoint;
}

//  writes the data member QPointF QPinchGesturePrivate::centerPoint
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate11centerPoint(
    QPinchGesturePrivate *self,
    const QPointF *value) {
  self->centerPoint = *value;
}

//  reads the data member qreal QPinchGesturePrivate::totalScaleFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate16totalScaleFactor(
    QPinchGesturePrivate *self) {
  return self->totalScaleFactor;
}

//  writes the data member qreal QPinchGesturePrivate::totalScaleFactor
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate16totalScaleFactor(
    QPinchGesturePrivate *self,
    qreal value) {
  self->totalScaleFactor = value;
}

//  reads the data member qreal QPinchGesturePrivate::lastScaleFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate15lastScaleFactor(
    QPinchGesturePrivate *self) {
  return self->lastScaleFactor;
}

//  writes the data member qreal QPinchGesturePrivate::lastScaleFactor
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate15lastScaleFactor(
    QPinchGesturePrivate *self,
    qreal value) {
  self->lastScaleFactor = value;
}

//  reads the data member qreal QPinchGesturePrivate::scaleFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate11scaleFactor(
    QPinchGesturePrivate *self) {
  return self->scaleFactor;
}

//  writes the data member qreal QPinchGesturePrivate::scaleFactor
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate11scaleFactor(
    QPinchGesturePrivate *self,
    qreal value) {
  self->scaleFactor = value;
}

//  reads the data member qreal QPinchGesturePrivate::totalRotationAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate18totalRotationAngle(
    QPinchGesturePrivate *self) {
  return self->totalRotationAngle;
}

//  writes the data member qreal QPinchGesturePrivate::totalRotationAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate18totalRotationAngle(
    QPinchGesturePrivate *self,
    qreal value) {
  self->totalRotationAngle = value;
}

//  reads the data member qreal QPinchGesturePrivate::lastRotationAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate17lastRotationAngle(
    QPinchGesturePrivate *self) {
  return self->lastRotationAngle;
}

//  writes the data member qreal QPinchGesturePrivate::lastRotationAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate17lastRotationAngle(
    QPinchGesturePrivate *self,
    qreal value) {
  self->lastRotationAngle = value;
}

//  reads the data member qreal QPinchGesturePrivate::rotationAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPinchGesturePrivate13rotationAngle(
    QPinchGesturePrivate *self) {
  return self->rotationAngle;
}

//  writes the data member qreal QPinchGesturePrivate::rotationAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate13rotationAngle(
    QPinchGesturePrivate *self,
    qreal value) {
  self->rotationAngle = value;
}

//  reads the data member bool QPinchGesturePrivate::isNewSequence
extern "C" Q_DECL_EXPORT
bool ritual_get_20QPinchGesturePrivate13isNewSequence(
    QPinchGesturePrivate *self) {
  return self->isNewSequence;
}

//  writes the data member bool QPinchGesturePrivate::isNewSequence
extern "C" Q_DECL_EXPORT
void ritual_set_20QPinchGesturePrivate13isNewSequence(
    QPinchGesturePrivate *self,
    bool value) {
  self->isNewSequence = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQPinchGesturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPinchGesturePrivate(
    QPinchGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPinchGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QPinchGesturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPinchGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QPinchGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
