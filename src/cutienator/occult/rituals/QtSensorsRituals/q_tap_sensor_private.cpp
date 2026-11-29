//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qtapsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qtapsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTapSensorPrivate::QTapSensorPrivate()
extern "C" Q_DECL_EXPORT
QTapSensorPrivate *ritual_ZN17QTapSensorPrivateC1Ev() {
  return new QTapSensorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QTapSensorPrivate::returnDoubleTapEvents
extern "C" Q_DECL_EXPORT
bool ritual_get_17QTapSensorPrivate21returnDoubleTapEvents(
    QTapSensorPrivate *self) {
  return self->returnDoubleTapEvents;
}

//  writes the data member bool QTapSensorPrivate::returnDoubleTapEvents
extern "C" Q_DECL_EXPORT
void ritual_set_17QTapSensorPrivate21returnDoubleTapEvents(
    QTapSensorPrivate *self,
    bool value) {
  self->returnDoubleTapEvents = value;
}
