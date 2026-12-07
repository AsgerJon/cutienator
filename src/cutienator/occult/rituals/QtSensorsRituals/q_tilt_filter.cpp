//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qtiltsensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qtiltsensor.h>

//  bool QTiltFilter::filter(QTiltReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTiltFilter6filterEP12QTiltReading(
    QTiltFilter *self,
    QTiltReading *reading) {
  return self->filter(reading);
}

//  bool QTiltFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTiltFilter6filterEP14QSensorReading(
    QTiltFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QTiltFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QTiltFilter6filterEP14QSensorReading(
    QTiltFilter *self,
    QSensorReading *reading) {
  return self->QTiltFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTiltFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTiltFilter() {
  return new QMetaType(QMetaType::fromType<QTiltFilter>());
}
