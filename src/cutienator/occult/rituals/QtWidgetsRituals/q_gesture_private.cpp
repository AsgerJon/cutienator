//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qgesture.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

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
  return new QGesturePrivate();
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
