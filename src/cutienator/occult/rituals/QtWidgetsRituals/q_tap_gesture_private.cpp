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

//  QTapGesture *QTapGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QTapGesture *ritual_ZN18QTapGesturePrivate6q_funcEv(
    QTapGesturePrivate *self) {
  return self->q_func();
}

//  const QTapGesture *QTapGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTapGesture *ritual_ZNK18QTapGesturePrivate6q_funcEv(
    const QTapGesturePrivate *self) {
  return self->q_func();
}

//  QTapGesturePrivate::QTapGesturePrivate()
extern "C" Q_DECL_EXPORT
QTapGesturePrivate *ritual_ZN18QTapGesturePrivateC1Ev() {
  return new QTapGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QTapGesturePrivate::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QTapGesturePrivate8position(QTapGesturePrivate *self) {
  return &self->position;
}

//  writes the data member QPointF QTapGesturePrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QTapGesturePrivate8position(
    QTapGesturePrivate *self,
    const QPointF *value) {
  self->position = *value;
}

#endif  // !defined(QT_NO_GESTURES)
