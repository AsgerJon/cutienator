//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoroutingmanagerengine_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoroutingmanagerengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoRoutingManagerEnginePrivate::~QGeoRoutingManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGeoRoutingManagerEnginePrivateD1Ev(
    QGeoRoutingManagerEnginePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>

//  QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
QGeoRoutingManagerEnginePrivate *ritual_ZN31QGeoRoutingManagerEnginePrivateC1Ev() {
  return new QGeoRoutingManagerEnginePrivate();
}

//  QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate(const
//      QGeoRoutingManagerEnginePrivate &other)
extern "C" Q_DECL_EXPORT
QGeoRoutingManagerEnginePrivate *ritual_ZN31QGeoRoutingManagerEnginePrivateC1ERKS_(
    const QGeoRoutingManagerEnginePrivate *other) {
  return new QGeoRoutingManagerEnginePrivate(*other);
}

//  reads the data member QString
//      QGeoRoutingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QGeoRoutingManagerEnginePrivate11managerName(
    QGeoRoutingManagerEnginePrivate *self) {
  return new QString(self->managerName);
}

//  writes the data member QString
//      QGeoRoutingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate11managerName(
    QGeoRoutingManagerEnginePrivate *self,
    const QString *value) {
  self->managerName = *value;
}

//  reads the data member int QGeoRoutingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate14managerVersion(
    QGeoRoutingManagerEnginePrivate *self) {
  return self->managerVersion;
}

//  writes the data member int
//      QGeoRoutingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate14managerVersion(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->managerVersion = value;
}

//  reads the data member QGeoRouteRequest::TravelModes
//      QGeoRoutingManagerEnginePrivate::supportedTravelModes
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate20supportedTravelModes(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedTravelModes.toInt());
}

//  writes the data member QGeoRouteRequest::TravelModes
//      QGeoRoutingManagerEnginePrivate::supportedTravelModes
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate20supportedTravelModes(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedTravelModes = QFlags<QGeoRouteRequest::TravelMode>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::FeatureTypes
//      QGeoRoutingManagerEnginePrivate::supportedFeatureTypes
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate21supportedFeatureTypes(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedFeatureTypes.toInt());
}

//  writes the data member QGeoRouteRequest::FeatureTypes
//      QGeoRoutingManagerEnginePrivate::supportedFeatureTypes
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate21supportedFeatureTypes(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedFeatureTypes = QFlags<QGeoRouteRequest::FeatureType>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::FeatureWeights
//      QGeoRoutingManagerEnginePrivate::supportedFeatureWeights
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate23supportedFeatureWeights(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedFeatureWeights.toInt());
}

//  writes the data member QGeoRouteRequest::FeatureWeights
//      QGeoRoutingManagerEnginePrivate::supportedFeatureWeights
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate23supportedFeatureWeights(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedFeatureWeights = QFlags<QGeoRouteRequest::FeatureWeight>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::RouteOptimizations
//      QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate27supportedRouteOptimizations(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedRouteOptimizations.toInt());
}

//  writes the data member QGeoRouteRequest::RouteOptimizations
//      QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate27supportedRouteOptimizations(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedRouteOptimizations = QFlags<QGeoRouteRequest::RouteOptimization>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::SegmentDetails
//      QGeoRoutingManagerEnginePrivate::supportedSegmentDetails
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate23supportedSegmentDetails(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedSegmentDetails.toInt());
}

//  writes the data member QGeoRouteRequest::SegmentDetails
//      QGeoRoutingManagerEnginePrivate::supportedSegmentDetails
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate23supportedSegmentDetails(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedSegmentDetails = QFlags<QGeoRouteRequest::SegmentDetail>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::ManeuverDetails
//      QGeoRoutingManagerEnginePrivate::supportedManeuverDetails
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoRoutingManagerEnginePrivate24supportedManeuverDetails(
    QGeoRoutingManagerEnginePrivate *self) {
  return static_cast<int>(self->supportedManeuverDetails.toInt());
}

//  writes the data member QGeoRouteRequest::ManeuverDetails
//      QGeoRoutingManagerEnginePrivate::supportedManeuverDetails
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate24supportedManeuverDetails(
    QGeoRoutingManagerEnginePrivate *self,
    int value) {
  self->supportedManeuverDetails = QFlags<QGeoRouteRequest::ManeuverDetail>::fromInt(value);
}

//  reads the data member QLocale QGeoRoutingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_31QGeoRoutingManagerEnginePrivate6locale(
    QGeoRoutingManagerEnginePrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QGeoRoutingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate6locale(
    QGeoRoutingManagerEnginePrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member QLocale::MeasurementSystem
//      QGeoRoutingManagerEnginePrivate::measurementSystem
extern "C" Q_DECL_EXPORT
QLocale::MeasurementSystem ritual_get_31QGeoRoutingManagerEnginePrivate17measurementSystem(
    QGeoRoutingManagerEnginePrivate *self) {
  return self->measurementSystem;
}

//  writes the data member QLocale::MeasurementSystem
//      QGeoRoutingManagerEnginePrivate::measurementSystem
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoRoutingManagerEnginePrivate17measurementSystem(
    QGeoRoutingManagerEnginePrivate *self,
    QLocale::MeasurementSystem value) {
  self->measurementSystem = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRoutingManagerEnginePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRoutingManagerEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoRoutingManagerEnginePrivate>());
}
