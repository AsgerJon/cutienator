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
  return new QPanGesturePrivate();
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
