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
  return new QPinchGesturePrivate();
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
