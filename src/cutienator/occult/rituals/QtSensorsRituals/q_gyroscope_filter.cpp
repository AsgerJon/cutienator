//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qgyroscope.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qgyroscope.h>

//  bool QGyroscopeFilter::filter(QGyroscopeReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QGyroscopeFilter6filterEP17QGyroscopeReading(
    QGyroscopeFilter *self,
    QGyroscopeReading *reading) {
  return self->filter(reading);
}

//  bool QGyroscopeFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QGyroscopeFilter6filterEP14QSensorReading(
    QGyroscopeFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QGyroscopeFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QGyroscopeFilter6filterEP14QSensorReading(
    QGyroscopeFilter *self,
    QSensorReading *reading) {
  return self->QGyroscopeFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGyroscopeFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGyroscopeFilter() {
  return new QMetaType(QMetaType::fromType<QGyroscopeFilter>());
}
