//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qaccelerometer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qaccelerometer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAccelerometerPrivate::QAccelerometerPrivate()
extern "C" Q_DECL_EXPORT
QAccelerometerPrivate *ritual_ZN21QAccelerometerPrivateC1Ev() {
  return new QAccelerometerPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAccelerometer::AccelerationMode
//      QAccelerometerPrivate::accelerationMode
extern "C" Q_DECL_EXPORT
QAccelerometer::AccelerationMode ritual_get_21QAccelerometerPrivate16accelerationMode(
    QAccelerometerPrivate *self) {
  return self->accelerationMode;
}

//  writes the data member QAccelerometer::AccelerationMode
//      QAccelerometerPrivate::accelerationMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QAccelerometerPrivate16accelerationMode(
    QAccelerometerPrivate *self,
    QAccelerometer::AccelerationMode value) {
  self->accelerationMode = value;
}
