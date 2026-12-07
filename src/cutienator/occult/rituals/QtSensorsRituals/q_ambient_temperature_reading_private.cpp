//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qambienttemperaturesensor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qambienttemperaturesensor_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAmbientTemperatureReadingPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAmbientTemperatureReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QAmbientTemperatureReadingPrivate>());
}
