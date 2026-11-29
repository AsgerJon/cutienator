//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qlightsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qlightsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLightSensorPrivate::QLightSensorPrivate()
extern "C" Q_DECL_EXPORT
QLightSensorPrivate *ritual_ZN19QLightSensorPrivateC1Ev() {
  return new QLightSensorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QLightSensorPrivate::fieldOfView
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QLightSensorPrivate11fieldOfView(
    QLightSensorPrivate *self) {
  return self->fieldOfView;
}

//  writes the data member qreal QLightSensorPrivate::fieldOfView
extern "C" Q_DECL_EXPORT
void ritual_set_19QLightSensorPrivate11fieldOfView(
    QLightSensorPrivate *self,
    qreal value) {
  self->fieldOfView = value;
}
