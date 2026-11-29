//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qambienttemperaturesensor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qambienttemperaturesensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAmbientTemperatureReadingPrivate::QAmbientTemperatureReadingPrivate()
extern "C" Q_DECL_EXPORT
QAmbientTemperatureReadingPrivate *ritual_ZN33QAmbientTemperatureReadingPrivateC1Ev() {
  return new QAmbientTemperatureReadingPrivate();
}

//  QAmbientTemperatureReadingPrivate::~QAmbientTemperatureReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAmbientTemperatureReadingPrivateD1Ev(
    QAmbientTemperatureReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAmbientTemperatureReadingPrivate::QAmbientTemperatureReadingPrivate(cons
//      t QAmbientTemperatureReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QAmbientTemperatureReadingPrivate *ritual_ZN33QAmbientTemperatureReadingPrivateC1ERKS_(
    const QAmbientTemperatureReadingPrivate *other) {
  return new QAmbientTemperatureReadingPrivate(*other);
}

//  reads the data member qreal
//      QAmbientTemperatureReadingPrivate::temperature
extern "C" Q_DECL_EXPORT
qreal ritual_get_33QAmbientTemperatureReadingPrivate11temperature(
    QAmbientTemperatureReadingPrivate *self) {
  return self->temperature;
}

//  writes the data member qreal
//      QAmbientTemperatureReadingPrivate::temperature
extern "C" Q_DECL_EXPORT
void ritual_set_33QAmbientTemperatureReadingPrivate11temperature(
    QAmbientTemperatureReadingPrivate *self,
    qreal value) {
  self->temperature = value;
}
