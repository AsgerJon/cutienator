//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qpressuresensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qpressuresensor.h>

//  bool QPressureFilter::filter(QPressureReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPressureFilter6filterEP16QPressureReading(
    QPressureFilter *self,
    QPressureReading *reading) {
  return self->filter(reading);
}

//  bool QPressureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPressureFilter6filterEP14QSensorReading(
    QPressureFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QPressureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QPressureFilter6filterEP14QSensorReading(
    QPressureFilter *self,
    QSensorReading *reading) {
  return self->QPressureFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPressureFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPressureFilter() {
  return new QMetaType(QMetaType::fromType<QPressureFilter>());
}
