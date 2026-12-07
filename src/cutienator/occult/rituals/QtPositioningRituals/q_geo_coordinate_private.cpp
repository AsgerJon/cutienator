//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeocoordinate_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeocoordinate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>

//  QGeoCoordinatePrivate::QGeoCoordinatePrivate()
extern "C" Q_DECL_EXPORT
QGeoCoordinatePrivate *ritual_ZN21QGeoCoordinatePrivateC1Ev() {
  return new QGeoCoordinatePrivate();
}

//  QGeoCoordinatePrivate::QGeoCoordinatePrivate(const QGeoCoordinatePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QGeoCoordinatePrivate *ritual_ZN21QGeoCoordinatePrivateC1ERKS_(
    const QGeoCoordinatePrivate *other) {
  return new QGeoCoordinatePrivate(*other);
}

//  QGeoCoordinatePrivate::~QGeoCoordinatePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoCoordinatePrivateD1Ev(QGeoCoordinatePrivate *self) {
  delete self;
}

//  void QGeoCoordinatePrivate::atDistanceAndAzimuth(const QGeoCoordinate
//      &coord, qreal distance, qreal azimuth, double *lon, double *lat)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoCoordinatePrivate20atDistanceAndAzimuthERK14QGeoCoordinateddPdS3_(
    const QGeoCoordinate *coord,
    qreal distance,
    qreal azimuth,
    double *lon,
    double *lat) {
  QGeoCoordinatePrivate::atDistanceAndAzimuth(
      *coord,
      distance,
      azimuth,
      lon,
      lat);
}

//  const QGeoCoordinatePrivate *QGeoCoordinatePrivate::get(const
//      QGeoCoordinate *c)
extern "C" Q_DECL_EXPORT
const QGeoCoordinatePrivate *ritual_ZN21QGeoCoordinatePrivate3getEPK14QGeoCoordinate(
    const QGeoCoordinate *c) {
  return QGeoCoordinatePrivate::get(c);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member double QGeoCoordinatePrivate::lat
extern "C" Q_DECL_EXPORT
double ritual_get_21QGeoCoordinatePrivate3lat(QGeoCoordinatePrivate *self) {
  return self->lat;
}

//  writes the data member double QGeoCoordinatePrivate::lat
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoCoordinatePrivate3lat(
    QGeoCoordinatePrivate *self,
    double value) {
  self->lat = value;
}

//  reads the data member double QGeoCoordinatePrivate::lng
extern "C" Q_DECL_EXPORT
double ritual_get_21QGeoCoordinatePrivate3lng(QGeoCoordinatePrivate *self) {
  return self->lng;
}

//  writes the data member double QGeoCoordinatePrivate::lng
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoCoordinatePrivate3lng(
    QGeoCoordinatePrivate *self,
    double value) {
  self->lng = value;
}

//  reads the data member double QGeoCoordinatePrivate::alt
extern "C" Q_DECL_EXPORT
double ritual_get_21QGeoCoordinatePrivate3alt(QGeoCoordinatePrivate *self) {
  return self->alt;
}

//  writes the data member double QGeoCoordinatePrivate::alt
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoCoordinatePrivate3alt(
    QGeoCoordinatePrivate *self,
    double value) {
  self->alt = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCoordinatePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCoordinatePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoCoordinatePrivate>());
}
