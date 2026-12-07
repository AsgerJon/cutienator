//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qcompass.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qcompass.h>

//  bool QCompassFilter::filter(QCompassReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QCompassFilter6filterEP15QCompassReading(
    QCompassFilter *self,
    QCompassReading *reading) {
  return self->filter(reading);
}

//  bool QCompassFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QCompassFilter6filterEP14QSensorReading(
    QCompassFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QCompassFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14QCompassFilter6filterEP14QSensorReading(
    QCompassFilter *self,
    QSensorReading *reading) {
  return self->QCompassFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCompassFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCompassFilter() {
  return new QMetaType(QMetaType::fromType<QCompassFilter>());
}
