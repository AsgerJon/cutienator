//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qirproximitysensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qirproximitysensor.h>

//  bool QIRProximityFilter::filter(QIRProximityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QIRProximityFilter6filterEP19QIRProximityReading(
    QIRProximityFilter *self,
    QIRProximityReading *reading) {
  return self->filter(reading);
}

//  bool QIRProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QIRProximityFilter6filterEP14QSensorReading(
    QIRProximityFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QIRProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QIRProximityFilter6filterEP14QSensorReading(
    QIRProximityFilter *self,
    QSensorReading *reading) {
  return self->QIRProximityFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIRProximityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIRProximityFilter() {
  return new QMetaType(QMetaType::fromType<QIRProximityFilter>());
}
