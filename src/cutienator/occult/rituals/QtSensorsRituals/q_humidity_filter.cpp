//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qhumiditysensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qhumiditysensor.h>

//  bool QHumidityFilter::filter(QHumidityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHumidityFilter6filterEP16QHumidityReading(
    QHumidityFilter *self,
    QHumidityReading *reading) {
  return self->filter(reading);
}

//  bool QHumidityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHumidityFilter6filterEP14QSensorReading(
    QHumidityFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QHumidityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QHumidityFilter6filterEP14QSensorReading(
    QHumidityFilter *self,
    QSensorReading *reading) {
  return self->QHumidityFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHumidityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHumidityFilter() {
  return new QMetaType(QMetaType::fromType<QHumidityFilter>());
}
