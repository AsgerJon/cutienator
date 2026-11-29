//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qrotationsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qrotationsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRotationSensorPrivate::QRotationSensorPrivate()
extern "C" Q_DECL_EXPORT
QRotationSensorPrivate *ritual_ZN22QRotationSensorPrivateC1Ev() {
  return new QRotationSensorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QRotationSensorPrivate::hasZ
extern "C" Q_DECL_EXPORT
bool ritual_get_22QRotationSensorPrivate4hasZ(QRotationSensorPrivate *self) {
  return self->hasZ;
}

//  writes the data member bool QRotationSensorPrivate::hasZ
extern "C" Q_DECL_EXPORT
void ritual_set_22QRotationSensorPrivate4hasZ(
    QRotationSensorPrivate *self,
    bool value) {
  self->hasZ = value;
}
