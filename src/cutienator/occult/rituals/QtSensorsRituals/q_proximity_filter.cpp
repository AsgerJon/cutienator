//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qproximitysensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qproximitysensor.h>

//  bool QProximityFilter::filter(QProximityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QProximityFilter6filterEP17QProximityReading(
    QProximityFilter *self,
    QProximityReading *reading) {
  return self->filter(reading);
}

//  bool QProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QProximityFilter6filterEP14QSensorReading(
    QProximityFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QProximityFilter6filterEP14QSensorReading(
    QProximityFilter *self,
    QSensorReading *reading) {
  return self->QProximityFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QProximityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProximityFilter() {
  return new QMetaType(QMetaType::fromType<QProximityFilter>());
}
