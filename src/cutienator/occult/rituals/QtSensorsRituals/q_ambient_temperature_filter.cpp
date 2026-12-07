//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qambienttemperaturesensor.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSensors/qambienttemperaturesensor.h>

//  bool QAmbientTemperatureFilter::filter(QAmbientTemperatureReading
//      *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAmbientTemperatureFilter6filterEP26QAmbientTemperatureReading(
    QAmbientTemperatureFilter *self,
    QAmbientTemperatureReading *reading) {
  return self->filter(reading);
}

//  bool QAmbientTemperatureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAmbientTemperatureFilter6filterEP14QSensorReading(
    QAmbientTemperatureFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QAmbientTemperatureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN25QAmbientTemperatureFilter6filterEP14QSensorReading(
    QAmbientTemperatureFilter *self,
    QSensorReading *reading) {
  return self->QAmbientTemperatureFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAmbientTemperatureFilter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAmbientTemperatureFilter() {
  return new QMetaType(QMetaType::fromType<QAmbientTemperatureFilter>());
}
