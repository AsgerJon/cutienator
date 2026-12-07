//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qtapsensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qtapsensor.h>

//  bool QTapFilter::filter(QTapReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTapFilter6filterEP11QTapReading(
    QTapFilter *self,
    QTapReading *reading) {
  return self->filter(reading);
}

//  bool QTapFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTapFilter6filterEP14QSensorReading(
    QTapFilter *self,
    QSensorReading *reading) {
  return self->filter(reading);
}

//  bool QTapFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTapFilter6filterEP14QSensorReading(
    QTapFilter *self,
    QSensorReading *reading) {
  return self->QTapFilter::filter(reading);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTapFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTapFilter() {
  return new QMetaType(QMetaType::fromType<QTapFilter>());
}
