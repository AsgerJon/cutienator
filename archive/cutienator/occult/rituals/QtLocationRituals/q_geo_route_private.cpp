//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoroute_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoroute_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qgeorouterequest.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtLocation/qgeoroutesegment.h>
#include <QtLocation/qgeoroute.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  bool QGeoRoutePrivate::operator==(const QGeoRoutePrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRoutePrivateeqERKS_(
    const QGeoRoutePrivate *self,
    const QGeoRoutePrivate *other) {
  return self->operator==(*other);
}

//  bool QGeoRoutePrivate::equals(const QGeoRoutePrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRoutePrivate6equalsERKS_(
    const QGeoRoutePrivate *self,
    const QGeoRoutePrivate *other) {
  return self->equals(*other);
}

//  void QGeoRoutePrivate::setId(const QString &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate5setIdERK7QString(
    QGeoRoutePrivate *self,
    const QString *id) {
  self->setId(*id);
}

//  QString QGeoRoutePrivate::id() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QGeoRoutePrivate2idEv(const QGeoRoutePrivate *self) {
  return new QString(self->id());
}

//  void QGeoRoutePrivate::setRequest(const QGeoRouteRequest &request)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate10setRequestERK16QGeoRouteRequest(
    QGeoRoutePrivate *self,
    const QGeoRouteRequest *request) {
  self->setRequest(*request);
}

//  QGeoRouteRequest QGeoRoutePrivate::request() const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZNK16QGeoRoutePrivate7requestEv(
    const QGeoRoutePrivate *self) {
  return new QGeoRouteRequest(self->request());
}

//  void QGeoRoutePrivate::setBounds(const QGeoRectangle &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate9setBoundsERK13QGeoRectangle(
    QGeoRoutePrivate *self,
    const QGeoRectangle *bounds) {
  self->setBounds(*bounds);
}

//  QGeoRectangle QGeoRoutePrivate::bounds() const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZNK16QGeoRoutePrivate6boundsEv(
    const QGeoRoutePrivate *self) {
  return new QGeoRectangle(self->bounds());
}

//  void QGeoRoutePrivate::setTravelTime(int travelTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate13setTravelTimeEi(
    QGeoRoutePrivate *self,
    int travelTime) {
  self->setTravelTime(travelTime);
}

//  int QGeoRoutePrivate::travelTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRoutePrivate10travelTimeEv(
    const QGeoRoutePrivate *self) {
  return self->travelTime();
}

//  void QGeoRoutePrivate::setDistance(qreal distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate11setDistanceEd(
    QGeoRoutePrivate *self,
    qreal distance) {
  self->setDistance(distance);
}

//  qreal QGeoRoutePrivate::distance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QGeoRoutePrivate8distanceEv(const QGeoRoutePrivate *self) {
  return self->distance();
}

//  void QGeoRoutePrivate::setTravelMode(QGeoRouteRequest::TravelMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate13setTravelModeEN16QGeoRouteRequest10TravelModeE(
    QGeoRoutePrivate *self,
    QGeoRouteRequest::TravelMode mode) {
  self->setTravelMode(mode);
}

//  QGeoRouteRequest::TravelMode QGeoRoutePrivate::travelMode() const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::TravelMode ritual_ZNK16QGeoRoutePrivate10travelModeEv(
    const QGeoRoutePrivate *self) {
  return self->travelMode();
}

//  void QGeoRoutePrivate::setPath(const QList<QGeoCoordinate> &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate7setPathERK5QListI14QGeoCoordinateE(
    QGeoRoutePrivate *self,
    const QList<QGeoCoordinate> *path) {
  self->setPath(*path);
}

//  QList<QGeoCoordinate> QGeoRoutePrivate::path() const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZNK16QGeoRoutePrivate4pathEv(
    const QGeoRoutePrivate *self) {
  return new QList<QGeoCoordinate>(self->path());
}

//  void QGeoRoutePrivate::setFirstSegment(const QGeoRouteSegment
//      &firstSegment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate15setFirstSegmentERK16QGeoRouteSegment(
    QGeoRoutePrivate *self,
    const QGeoRouteSegment *firstSegment) {
  self->setFirstSegment(*firstSegment);
}

//  QGeoRouteSegment QGeoRoutePrivate::firstSegment() const
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZNK16QGeoRoutePrivate12firstSegmentEv(
    const QGeoRoutePrivate *self) {
  return new QGeoRouteSegment(self->firstSegment());
}

//  int QGeoRoutePrivate::segmentsCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRoutePrivate13segmentsCountEv(
    const QGeoRoutePrivate *self) {
  return self->segmentsCount();
}

//  QList<QGeoRouteSegment> QGeoRoutePrivate::segments() const
extern "C" Q_DECL_EXPORT
QList<QGeoRouteSegment> *ritual_ZNK16QGeoRoutePrivate8segmentsEv(
    const QGeoRoutePrivate *self) {
  return new QList<QGeoRouteSegment>(self->segments());
}

//  void QGeoRoutePrivate::setRouteLegs(const QList<QGeoRoute> &legs)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate12setRouteLegsERK5QListI9QGeoRouteE(
    QGeoRoutePrivate *self,
    const QList<QGeoRoute> *legs) {
  self->setRouteLegs(*legs);
}

//  QList<QGeoRoute> QGeoRoutePrivate::routeLegs() const
extern "C" Q_DECL_EXPORT
QList<QGeoRoute> *ritual_ZNK16QGeoRoutePrivate9routeLegsEv(
    const QGeoRoutePrivate *self) {
  return new QList<QGeoRoute>(self->routeLegs());
}

//  void QGeoRoutePrivate::setExtendedAttributes(const QVariantMap
//      &extendedAttributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate21setExtendedAttributesERK4QMapI7QString8QVariantE(
    QGeoRoutePrivate *self,
    const QMap<QString, QVariant> *extendedAttributes) {
  self->setExtendedAttributes(*extendedAttributes);
}

//  QVariantMap QGeoRoutePrivate::extendedAttributes() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK16QGeoRoutePrivate18extendedAttributesEv(
    const QGeoRoutePrivate *self) {
  return new QMap<QString, QVariant>(self->extendedAttributes());
}

//  void QGeoRoutePrivate::setLegIndex(int idx)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate11setLegIndexEi(
    QGeoRoutePrivate *self,
    int idx) {
  self->setLegIndex(idx);
}

//  int QGeoRoutePrivate::legIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRoutePrivate8legIndexEv(const QGeoRoutePrivate *self) {
  return self->legIndex();
}

//  void QGeoRoutePrivate::setContainingRoute(const QGeoRoute &route)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRoutePrivate18setContainingRouteERK9QGeoRoute(
    QGeoRoutePrivate *self,
    const QGeoRoute *route) {
  self->setContainingRoute(*route);
}

//  QGeoRoute QGeoRoutePrivate::containingRoute() const
extern "C" Q_DECL_EXPORT
QGeoRoute *ritual_ZNK16QGeoRoutePrivate15containingRouteEv(
    const QGeoRoutePrivate *self) {
  return new QGeoRoute(self->containingRoute());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoRoutePrivate::QGeoRoutePrivate()
extern "C" Q_DECL_EXPORT
QGeoRoutePrivate *ritual_ZN16QGeoRoutePrivateC1Ev() {
  return new QGeoRoutePrivate();
}

//  reads the data member QString QGeoRoutePrivate::m_id
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QGeoRoutePrivate4m_id(QGeoRoutePrivate *self) {
  return new QString(self->m_id);
}

//  writes the data member QString QGeoRoutePrivate::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate4m_id(
    QGeoRoutePrivate *self,
    const QString *value) {
  self->m_id = *value;
}

//  reads the data member QGeoRouteRequest QGeoRoutePrivate::m_request
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_get_16QGeoRoutePrivate9m_request(
    QGeoRoutePrivate *self) {
  return &self->m_request;
}

//  writes the data member QGeoRouteRequest QGeoRoutePrivate::m_request
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate9m_request(
    QGeoRoutePrivate *self,
    const QGeoRouteRequest *value) {
  self->m_request = *value;
}

//  reads the data member QGeoRectangle QGeoRoutePrivate::m_bounds
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_get_16QGeoRoutePrivate8m_bounds(
    QGeoRoutePrivate *self) {
  return &self->m_bounds;
}

//  writes the data member QGeoRectangle QGeoRoutePrivate::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate8m_bounds(
    QGeoRoutePrivate *self,
    const QGeoRectangle *value) {
  self->m_bounds = *value;
}

//  reads the data member QList<QGeoRouteSegment>
//      QGeoRoutePrivate::m_routeSegments
extern "C" Q_DECL_EXPORT
QList<QGeoRouteSegment> *ritual_get_16QGeoRoutePrivate15m_routeSegments(
    QGeoRoutePrivate *self) {
  return &self->m_routeSegments;
}

//  writes the data member QList<QGeoRouteSegment>
//      QGeoRoutePrivate::m_routeSegments
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate15m_routeSegments(
    QGeoRoutePrivate *self,
    const QList<QGeoRouteSegment> *value) {
  self->m_routeSegments = *value;
}

//  reads the data member int QGeoRoutePrivate::m_travelTime
extern "C" Q_DECL_EXPORT
int ritual_get_16QGeoRoutePrivate12m_travelTime(QGeoRoutePrivate *self) {
  return self->m_travelTime;
}

//  writes the data member int QGeoRoutePrivate::m_travelTime
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate12m_travelTime(
    QGeoRoutePrivate *self,
    int value) {
  self->m_travelTime = value;
}

//  reads the data member qreal QGeoRoutePrivate::m_distance
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QGeoRoutePrivate10m_distance(QGeoRoutePrivate *self) {
  return self->m_distance;
}

//  writes the data member qreal QGeoRoutePrivate::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate10m_distance(
    QGeoRoutePrivate *self,
    qreal value) {
  self->m_distance = value;
}

//  reads the data member QGeoRouteRequest::TravelMode
//      QGeoRoutePrivate::m_travelMode
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::TravelMode ritual_get_16QGeoRoutePrivate12m_travelMode(
    QGeoRoutePrivate *self) {
  return self->m_travelMode;
}

//  writes the data member QGeoRouteRequest::TravelMode
//      QGeoRoutePrivate::m_travelMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate12m_travelMode(
    QGeoRoutePrivate *self,
    QGeoRouteRequest::TravelMode value) {
  self->m_travelMode = value;
}

//  reads the data member QList<QGeoCoordinate> QGeoRoutePrivate::m_path
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_get_16QGeoRoutePrivate6m_path(
    QGeoRoutePrivate *self) {
  return &self->m_path;
}

//  writes the data member QList<QGeoCoordinate> QGeoRoutePrivate::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate6m_path(
    QGeoRoutePrivate *self,
    const QList<QGeoCoordinate> *value) {
  self->m_path = *value;
}

//  reads the data member QList<QGeoRoute> QGeoRoutePrivate::m_legs
extern "C" Q_DECL_EXPORT
QList<QGeoRoute> *ritual_get_16QGeoRoutePrivate6m_legs(
    QGeoRoutePrivate *self) {
  return &self->m_legs;
}

//  writes the data member QList<QGeoRoute> QGeoRoutePrivate::m_legs
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate6m_legs(
    QGeoRoutePrivate *self,
    const QList<QGeoRoute> *value) {
  self->m_legs = *value;
}

//  reads the data member QGeoRouteSegment QGeoRoutePrivate::m_firstSegment
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_get_16QGeoRoutePrivate14m_firstSegment(
    QGeoRoutePrivate *self) {
  return &self->m_firstSegment;
}

//  writes the data member QGeoRouteSegment QGeoRoutePrivate::m_firstSegment
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate14m_firstSegment(
    QGeoRoutePrivate *self,
    const QGeoRouteSegment *value) {
  self->m_firstSegment = *value;
}

//  reads the data member int QGeoRoutePrivate::m_numSegments
extern "C" Q_DECL_EXPORT
int ritual_get_16QGeoRoutePrivate13m_numSegments(QGeoRoutePrivate *self) {
  return self->m_numSegments;
}

//  writes the data member int QGeoRoutePrivate::m_numSegments
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate13m_numSegments(
    QGeoRoutePrivate *self,
    int value) {
  self->m_numSegments = value;
}

//  reads the data member QVariantMap QGeoRoutePrivate::m_extendedAttributes
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_16QGeoRoutePrivate20m_extendedAttributes(
    QGeoRoutePrivate *self) {
  return &self->m_extendedAttributes;
}

//  writes the data member QVariantMap QGeoRoutePrivate::m_extendedAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate20m_extendedAttributes(
    QGeoRoutePrivate *self,
    const QMap<QString, QVariant> *value) {
  self->m_extendedAttributes = *value;
}

//  reads the data member int QGeoRoutePrivate::m_legIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16QGeoRoutePrivate10m_legIndex(QGeoRoutePrivate *self) {
  return self->m_legIndex;
}

//  writes the data member int QGeoRoutePrivate::m_legIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QGeoRoutePrivate10m_legIndex(
    QGeoRoutePrivate *self,
    int value) {
  self->m_legIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRoutePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRoutePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoRoutePrivate>());
}
