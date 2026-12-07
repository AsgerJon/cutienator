//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeorouterequest_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeorouterequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qgeorouterequest.h>
#include <QtLocation/private/qgeorouterequest_p.h>
#include <QtPositioning/QGeoCoordinate>
#include <QtPositioning/QGeoRectangle>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeorouterequest.cpp, line 450, as _ZNK23QGeoRouteRequestPrivateeqERKS_
inline bool QGeoRouteRequestPrivate::operator==(const QGeoRouteRequestPrivate &other) const
{
    return ((waypoints == other.waypoints)
            && (excludeAreas == other.excludeAreas)
            && (numberAlternativeRoutes == other.numberAlternativeRoutes)
            && (travelModes == other.travelModes)
            && (featureWeights == other.featureWeights)
            && (routeOptimization == other.routeOptimization)
            && (segmentDetail == other.segmentDetail)
            && (maneuverDetail == other.maneuverDetail));
}
//  -----------------------------------------------------------------------

//  bool QGeoRouteRequestPrivate::operator==(const QGeoRouteRequestPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QGeoRouteRequestPrivateeqERKS_(
    const QGeoRouteRequestPrivate *self,
    const QGeoRouteRequestPrivate *other) {
  return self->operator==(*other);
}

//  QGeoRouteRequestPrivate::~QGeoRouteRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteRequestPrivateD1Ev(QGeoRouteRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>

//  QGeoRouteRequestPrivate::QGeoRouteRequestPrivate()
extern "C" Q_DECL_EXPORT
QGeoRouteRequestPrivate *ritual_ZN23QGeoRouteRequestPrivateC1Ev() {
  return new QGeoRouteRequestPrivate();
}

//  QGeoRouteRequestPrivate::QGeoRouteRequestPrivate(const
//      QGeoRouteRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoRouteRequestPrivate *ritual_ZN23QGeoRouteRequestPrivateC1ERKS_(
    const QGeoRouteRequestPrivate *other) {
  return new QGeoRouteRequestPrivate(*other);
}

//  reads the data member QList<QGeoCoordinate>
//      QGeoRouteRequestPrivate::waypoints
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_get_23QGeoRouteRequestPrivate9waypoints(
    QGeoRouteRequestPrivate *self) {
  return &self->waypoints;
}

//  writes the data member QList<QGeoCoordinate>
//      QGeoRouteRequestPrivate::waypoints
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate9waypoints(
    QGeoRouteRequestPrivate *self,
    const QList<QGeoCoordinate> *value) {
  self->waypoints = *value;
}

//  reads the data member QList<QGeoRectangle>
//      QGeoRouteRequestPrivate::excludeAreas
extern "C" Q_DECL_EXPORT
QList<QGeoRectangle> *ritual_get_23QGeoRouteRequestPrivate12excludeAreas(
    QGeoRouteRequestPrivate *self) {
  return &self->excludeAreas;
}

//  writes the data member QList<QGeoRectangle>
//      QGeoRouteRequestPrivate::excludeAreas
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate12excludeAreas(
    QGeoRouteRequestPrivate *self,
    const QList<QGeoRectangle> *value) {
  self->excludeAreas = *value;
}

//  reads the data member int
//      QGeoRouteRequestPrivate::numberAlternativeRoutes
extern "C" Q_DECL_EXPORT
int ritual_get_23QGeoRouteRequestPrivate23numberAlternativeRoutes(
    QGeoRouteRequestPrivate *self) {
  return self->numberAlternativeRoutes;
}

//  writes the data member int
//      QGeoRouteRequestPrivate::numberAlternativeRoutes
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate23numberAlternativeRoutes(
    QGeoRouteRequestPrivate *self,
    int value) {
  self->numberAlternativeRoutes = value;
}

//  reads the data member QGeoRouteRequest::TravelModes
//      QGeoRouteRequestPrivate::travelModes
extern "C" Q_DECL_EXPORT
int ritual_get_23QGeoRouteRequestPrivate11travelModes(
    QGeoRouteRequestPrivate *self) {
  return static_cast<int>(self->travelModes.toInt());
}

//  writes the data member QGeoRouteRequest::TravelModes
//      QGeoRouteRequestPrivate::travelModes
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate11travelModes(
    QGeoRouteRequestPrivate *self,
    int value) {
  self->travelModes = QFlags<QGeoRouteRequest::TravelMode>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::RouteOptimizations
//      QGeoRouteRequestPrivate::routeOptimization
extern "C" Q_DECL_EXPORT
int ritual_get_23QGeoRouteRequestPrivate17routeOptimization(
    QGeoRouteRequestPrivate *self) {
  return static_cast<int>(self->routeOptimization.toInt());
}

//  writes the data member QGeoRouteRequest::RouteOptimizations
//      QGeoRouteRequestPrivate::routeOptimization
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate17routeOptimization(
    QGeoRouteRequestPrivate *self,
    int value) {
  self->routeOptimization = QFlags<QGeoRouteRequest::RouteOptimization>::fromInt(value);
}

//  reads the data member QGeoRouteRequest::SegmentDetail
//      QGeoRouteRequestPrivate::segmentDetail
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::SegmentDetail ritual_get_23QGeoRouteRequestPrivate13segmentDetail(
    QGeoRouteRequestPrivate *self) {
  return self->segmentDetail;
}

//  writes the data member QGeoRouteRequest::SegmentDetail
//      QGeoRouteRequestPrivate::segmentDetail
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate13segmentDetail(
    QGeoRouteRequestPrivate *self,
    QGeoRouteRequest::SegmentDetail value) {
  self->segmentDetail = value;
}

//  reads the data member QGeoRouteRequest::ManeuverDetail
//      QGeoRouteRequestPrivate::maneuverDetail
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::ManeuverDetail ritual_get_23QGeoRouteRequestPrivate14maneuverDetail(
    QGeoRouteRequestPrivate *self) {
  return self->maneuverDetail;
}

//  writes the data member QGeoRouteRequest::ManeuverDetail
//      QGeoRouteRequestPrivate::maneuverDetail
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate14maneuverDetail(
    QGeoRouteRequestPrivate *self,
    QGeoRouteRequest::ManeuverDetail value) {
  self->maneuverDetail = value;
}

//  reads the data member QDateTime QGeoRouteRequestPrivate::departureTime
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_23QGeoRouteRequestPrivate13departureTime(
    QGeoRouteRequestPrivate *self) {
  return &self->departureTime;
}

//  writes the data member QDateTime QGeoRouteRequestPrivate::departureTime
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate13departureTime(
    QGeoRouteRequestPrivate *self,
    const QDateTime *value) {
  self->departureTime = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMap<QGeoRouteRequest::FeatureType,
//      QGeoRouteRequest::FeatureWeight>
//      QGeoRouteRequestPrivate::featureWeights
extern "C" Q_DECL_EXPORT
QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *ritual_get_23QGeoRouteRequestPrivate14featureWeights(
    QGeoRouteRequestPrivate *self) {
  return &self->featureWeights;
}

//  writes the data member QMap<QGeoRouteRequest::FeatureType,
//      QGeoRouteRequest::FeatureWeight>
//      QGeoRouteRequestPrivate::featureWeights
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteRequestPrivate14featureWeights(
    QGeoRouteRequestPrivate *self,
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *value) {
  self->featureWeights = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRouteRequestPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoRouteRequestPrivate>());
}
