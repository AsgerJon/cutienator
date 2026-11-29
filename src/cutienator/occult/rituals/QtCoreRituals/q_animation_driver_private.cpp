//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qabstractanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAnimationDriverPrivate::QAnimationDriverPrivate()
extern "C" Q_DECL_EXPORT
QAnimationDriverPrivate *ritual_ZN23QAnimationDriverPrivateC1Ev() {
  return new QAnimationDriverPrivate();
}

//  QAnimationDriverPrivate::~QAnimationDriverPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAnimationDriverPrivateD1Ev(QAnimationDriverPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qelapsedtimer.h>

//  reads the data member QElapsedTimer QAnimationDriverPrivate::timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_23QAnimationDriverPrivate5timer(
    QAnimationDriverPrivate *self) {
  return &self->timer;
}

//  writes the data member QElapsedTimer QAnimationDriverPrivate::timer
extern "C" Q_DECL_EXPORT
void ritual_set_23QAnimationDriverPrivate5timer(
    QAnimationDriverPrivate *self,
    const QElapsedTimer *value) {
  self->timer = *value;
}

//  reads the data member bool QAnimationDriverPrivate::running
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAnimationDriverPrivate7running(
    QAnimationDriverPrivate *self) {
  return self->running;
}

//  writes the data member bool QAnimationDriverPrivate::running
extern "C" Q_DECL_EXPORT
void ritual_set_23QAnimationDriverPrivate7running(
    QAnimationDriverPrivate *self,
    bool value) {
  self->running = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
