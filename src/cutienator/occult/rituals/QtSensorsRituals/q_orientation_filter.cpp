//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qorientationsensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qorientationsensor.h>

//  bool QOrientationFilter::filter(QOrientationReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QOrientationFilter6filterEP19QOrientationReading(
    QOrientationFilter *self,
    QOrientationReading *reading) {
  return self->filter(reading);
}

//  bool QOrientationFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QOrientationFilter6filterEP14QSensorReading(
    QOrientationFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QOrientationFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QOrientationFilter6filterEP14QSensorReading(
    QOrientationFilter *self,
    QSensorReading *reading) {
  return self->QOrientationFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOrientationFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOrientationFilter() {
  return new QMetaType(QMetaType::fromType<QOrientationFilter>());
}
