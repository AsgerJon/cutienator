//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qsensor_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSensorReadingPrivate::QSensorReadingPrivate()
extern "C" Q_DECL_EXPORT
QSensorReadingPrivate *ritual_ZN21QSensorReadingPrivateC1Ev() {
  return new QSensorReadingPrivate();
}

//  QSensorReadingPrivate::~QSensorReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSensorReadingPrivateD1Ev(QSensorReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSensorReadingPrivate::QSensorReadingPrivate(const QSensorReadingPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QSensorReadingPrivate *ritual_ZN21QSensorReadingPrivateC1ERKS_(
    const QSensorReadingPrivate *other) {
  return new QSensorReadingPrivate(*other);
}

//  reads the data member quint64 QSensorReadingPrivate::timestamp
extern "C" Q_DECL_EXPORT
quint64 ritual_get_21QSensorReadingPrivate9timestamp(
    QSensorReadingPrivate *self) {
  return self->timestamp;
}

//  writes the data member quint64 QSensorReadingPrivate::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_21QSensorReadingPrivate9timestamp(
    QSensorReadingPrivate *self,
    quint64 value) {
  self->timestamp = value;
}
