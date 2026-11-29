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

//  QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QTapAndHoldGesture *ritual_ZN25QTapAndHoldGesturePrivate6q_funcEv(
    QTapAndHoldGesturePrivate *self) {
  return self->q_func();
}

//  const QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTapAndHoldGesture *ritual_ZNK25QTapAndHoldGesturePrivate6q_funcEv(
    const QTapAndHoldGesturePrivate *self) {
  return self->q_func();
}

//  QTapAndHoldGesturePrivate::QTapAndHoldGesturePrivate()
extern "C" Q_DECL_EXPORT
QTapAndHoldGesturePrivate *ritual_ZN25QTapAndHoldGesturePrivateC1Ev() {
  return new QTapAndHoldGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QTapAndHoldGesturePrivate::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_25QTapAndHoldGesturePrivate8position(
    QTapAndHoldGesturePrivate *self) {
  return &self->position;
}

//  writes the data member QPointF QTapAndHoldGesturePrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_25QTapAndHoldGesturePrivate8position(
    QTapAndHoldGesturePrivate *self,
    const QPointF *value) {
  self->position = *value;
}

#endif  // !defined(QT_NO_GESTURES)
