//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qpressuresensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qpressuresensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPressureReadingPrivate::QPressureReadingPrivate()
extern "C" Q_DECL_EXPORT
QPressureReadingPrivate *ritual_ZN23QPressureReadingPrivateC1Ev() {
  return new QPressureReadingPrivate();
}

//  QPressureReadingPrivate::~QPressureReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPressureReadingPrivateD1Ev(QPressureReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPressureReadingPrivate::QPressureReadingPrivate(const
//      QPressureReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QPressureReadingPrivate *ritual_ZN23QPressureReadingPrivateC1ERKS_(
    const QPressureReadingPrivate *other) {
  return new QPressureReadingPrivate(*other);
}

//  reads the data member qreal QPressureReadingPrivate::pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QPressureReadingPrivate8pressure(
    QPressureReadingPrivate *self) {
  return self->pressure;
}

//  writes the data member qreal QPressureReadingPrivate::pressure
extern "C" Q_DECL_EXPORT
void ritual_set_23QPressureReadingPrivate8pressure(
    QPressureReadingPrivate *self,
    qreal value) {
  self->pressure = value;
}

//  reads the data member qreal QPressureReadingPrivate::temperature
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QPressureReadingPrivate11temperature(
    QPressureReadingPrivate *self) {
  return self->temperature;
}

//  writes the data member qreal QPressureReadingPrivate::temperature
extern "C" Q_DECL_EXPORT
void ritual_set_23QPressureReadingPrivate11temperature(
    QPressureReadingPrivate *self,
    qreal value) {
  self->temperature = value;
}
