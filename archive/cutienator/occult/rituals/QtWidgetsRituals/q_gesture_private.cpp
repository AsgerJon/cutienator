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

//  A QGesturePrivate that Python can take functions over in. Every QGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGesturePrivate : public QGesturePrivate {
public:
  using QGesturePrivate::QGesturePrivate;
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
      CuteQGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGesture *QGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QGesture *ritual_ZN15QGesturePrivate6q_funcEv(QGesturePrivate *self) {
  return self->q_func();
}

//  const QGesture *QGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGesture *ritual_ZNK15QGesturePrivate6q_funcEv(
    const QGesturePrivate *self) {
  return self->q_func();
}

//  QGesturePrivate::QGesturePrivate()
extern "C" Q_DECL_EXPORT
QGesturePrivate *ritual_ZN15QGesturePrivateC1Ev() {
  return new CuteQGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member Qt::GestureType QGesturePrivate::gestureType
extern "C" Q_DECL_EXPORT
Qt::GestureType ritual_get_15QGesturePrivate11gestureType(
    QGesturePrivate *self) {
  return self->gestureType;
}

//  writes the data member Qt::GestureType QGesturePrivate::gestureType
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate11gestureType(
    QGesturePrivate *self,
    Qt::GestureType value) {
  self->gestureType = value;
}

//  reads the data member Qt::GestureState QGesturePrivate::state
extern "C" Q_DECL_EXPORT
Qt::GestureState ritual_get_15QGesturePrivate5state(QGesturePrivate *self) {
  return self->state;
}

//  writes the data member Qt::GestureState QGesturePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate5state(
    QGesturePrivate *self,
    Qt::GestureState value) {
  self->state = value;
}

//  reads the data member QPointF QGesturePrivate::hotSpot
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_15QGesturePrivate7hotSpot(QGesturePrivate *self) {
  return &self->hotSpot;
}

//  writes the data member QPointF QGesturePrivate::hotSpot
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate7hotSpot(
    QGesturePrivate *self,
    const QPointF *value) {
  self->hotSpot = *value;
}

//  reads the data member QPointF QGesturePrivate::sceneHotSpot
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_15QGesturePrivate12sceneHotSpot(QGesturePrivate *self) {
  return &self->sceneHotSpot;
}

//  writes the data member QPointF QGesturePrivate::sceneHotSpot
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate12sceneHotSpot(
    QGesturePrivate *self,
    const QPointF *value) {
  self->sceneHotSpot = *value;
}

//  reads the data member uint QGesturePrivate::isHotSpotSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QGesturePrivate12isHotSpotSet(QGesturePrivate *self) {
  return self->isHotSpotSet;
}

//  writes the data member uint QGesturePrivate::isHotSpotSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate12isHotSpotSet(
    QGesturePrivate *self,
    uint value) {
  self->isHotSpotSet = value;
}

//  reads the data member uint QGesturePrivate::gestureCancelPolicy
extern "C" Q_DECL_EXPORT
uint ritual_get_15QGesturePrivate19gestureCancelPolicy(
    QGesturePrivate *self) {
  return self->gestureCancelPolicy;
}

//  writes the data member uint QGesturePrivate::gestureCancelPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_15QGesturePrivate19gestureCancelPolicy(
    QGesturePrivate *self,
    uint value) {
  self->gestureCancelPolicy = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQGesturePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGesturePrivate(
    QGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGesturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
