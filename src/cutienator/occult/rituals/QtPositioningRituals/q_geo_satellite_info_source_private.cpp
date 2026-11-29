//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/6.12.0/QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoSatelliteInfoSourcePrivate::~QGeoSatelliteInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QGeoSatelliteInfoSourcePrivateD1Ev(
    QGeoSatelliteInfoSourcePrivate *self) {
  delete self;
}

//  size_t QGeoSatelliteInfoSourcePrivate::_qt_property_interval_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN30QGeoSatelliteInfoSourcePrivate28_qt_property_interval_offsetEv() {
  return QGeoSatelliteInfoSourcePrivate::_qt_property_interval_offset();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QGeoSatelliteInfoSourcePrivate::QGeoSatelliteInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoSourcePrivate *ritual_ZN30QGeoSatelliteInfoSourcePrivateC1Ev() {
  return new QGeoSatelliteInfoSourcePrivate();
}

//  reads the data member QString
//      QGeoSatelliteInfoSourcePrivate::providerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QGeoSatelliteInfoSourcePrivate12providerName(
    QGeoSatelliteInfoSourcePrivate *self) {
  return new QString(self->providerName);
}

//  writes the data member QString
//      QGeoSatelliteInfoSourcePrivate::providerName
extern "C" Q_DECL_EXPORT
void ritual_set_30QGeoSatelliteInfoSourcePrivate12providerName(
    QGeoSatelliteInfoSourcePrivate *self,
    const QString *value) {
  self->providerName = *value;
}
