//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qmagnetometer.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qmagnetometer.h>

//  bool QMagnetometerFilter::filter(QMagnetometerReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMagnetometerFilter6filterEP20QMagnetometerReading(
    QMagnetometerFilter *self,
    QMagnetometerReading *reading) {
  return self->filter(reading);
}

//  bool QMagnetometerFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMagnetometerFilter6filterEP14QSensorReading(
    QMagnetometerFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QMagnetometerFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QMagnetometerFilter6filterEP14QSensorReading(
    QMagnetometerFilter *self,
    QSensorReading *reading) {
  return self->QMagnetometerFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMagnetometerFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMagnetometerFilter() {
  return new QMetaType(QMetaType::fromType<QMagnetometerFilter>());
}
