//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qtiltsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qtiltsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTiltReadingPrivate::QTiltReadingPrivate()
extern "C" Q_DECL_EXPORT
QTiltReadingPrivate *ritual_ZN19QTiltReadingPrivateC1Ev() {
  return new QTiltReadingPrivate();
}

//  QTiltReadingPrivate::~QTiltReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTiltReadingPrivateD1Ev(QTiltReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTiltReadingPrivate::QTiltReadingPrivate(const QTiltReadingPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QTiltReadingPrivate *ritual_ZN19QTiltReadingPrivateC1ERKS_(
    const QTiltReadingPrivate *other) {
  return new QTiltReadingPrivate(*other);
}

//  reads the data member qreal QTiltReadingPrivate::yRotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QTiltReadingPrivate9yRotation(QTiltReadingPrivate *self) {
  return self->yRotation;
}

//  writes the data member qreal QTiltReadingPrivate::yRotation
extern "C" Q_DECL_EXPORT
void ritual_set_19QTiltReadingPrivate9yRotation(
    QTiltReadingPrivate *self,
    qreal value) {
  self->yRotation = value;
}

//  reads the data member qreal QTiltReadingPrivate::xRotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QTiltReadingPrivate9xRotation(QTiltReadingPrivate *self) {
  return self->xRotation;
}

//  writes the data member qreal QTiltReadingPrivate::xRotation
extern "C" Q_DECL_EXPORT
void ritual_set_19QTiltReadingPrivate9xRotation(
    QTiltReadingPrivate *self,
    qreal value) {
  self->xRotation = value;
}
