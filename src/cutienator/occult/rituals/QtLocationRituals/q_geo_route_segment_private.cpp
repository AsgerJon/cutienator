//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoroutesegment_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeoroutesegment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtLocation/qgeomaneuver.h>
#include <QtCore/qlist.h>
#include <QtCore/QExplicitlySharedDataPointer>

//  QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate()
extern "C" Q_DECL_EXPORT
QGeoRouteSegmentPrivate *ritual_ZN23QGeoRouteSegmentPrivateC1Ev() {
  return new QGeoRouteSegmentPrivate();
}

//  QGeoRouteSegmentPrivate *QGeoRouteSegmentPrivate::get(QGeoRouteSegment
//      &segment)
extern "C" Q_DECL_EXPORT
QGeoRouteSegmentPrivate *ritual_ZN23QGeoRouteSegmentPrivate3getER16QGeoRouteSegment(
    QGeoRouteSegment *segment) {
  return QGeoRouteSegmentPrivate::get(*segment);
}

//  bool QGeoRouteSegmentPrivate::valid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QGeoRouteSegmentPrivate5validEv(
    const QGeoRouteSegmentPrivate *self) {
  return self->valid();
}

//  void QGeoRouteSegmentPrivate::setValid(bool valid)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate8setValidEb(
    QGeoRouteSegmentPrivate *self,
    bool valid) {
  self->setValid(valid);
}

//  bool QGeoRouteSegmentPrivate::isLegLastSegment() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QGeoRouteSegmentPrivate16isLegLastSegmentEv(
    const QGeoRouteSegmentPrivate *self) {
  return self->isLegLastSegment();
}

//  void QGeoRouteSegmentPrivate::setLegLastSegment(bool lastSegment)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate17setLegLastSegmentEb(
    QGeoRouteSegmentPrivate *self,
    bool lastSegment) {
  self->setLegLastSegment(lastSegment);
}

//  int QGeoRouteSegmentPrivate::travelTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QGeoRouteSegmentPrivate10travelTimeEv(
    const QGeoRouteSegmentPrivate *self) {
  return self->travelTime();
}

//  void QGeoRouteSegmentPrivate::setTravelTime(int travelTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate13setTravelTimeEi(
    QGeoRouteSegmentPrivate *self,
    int travelTime) {
  self->setTravelTime(travelTime);
}

//  qreal QGeoRouteSegmentPrivate::distance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QGeoRouteSegmentPrivate8distanceEv(
    const QGeoRouteSegmentPrivate *self) {
  return self->distance();
}

//  void QGeoRouteSegmentPrivate::setDistance(qreal distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate11setDistanceEd(
    QGeoRouteSegmentPrivate *self,
    qreal distance) {
  self->setDistance(distance);
}

//  QList<QGeoCoordinate> QGeoRouteSegmentPrivate::path() const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZNK23QGeoRouteSegmentPrivate4pathEv(
    const QGeoRouteSegmentPrivate *self) {
  return new QList<QGeoCoordinate>(self->path());
}

//  void QGeoRouteSegmentPrivate::setPath(const QList<QGeoCoordinate> &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate7setPathERK5QListI14QGeoCoordinateE(
    QGeoRouteSegmentPrivate *self,
    const QList<QGeoCoordinate> *path) {
  self->setPath(*path);
}

//  QGeoManeuver QGeoRouteSegmentPrivate::maneuver() const
extern "C" Q_DECL_EXPORT
QGeoManeuver *ritual_ZNK23QGeoRouteSegmentPrivate8maneuverEv(
    const QGeoRouteSegmentPrivate *self) {
  return new QGeoManeuver(self->maneuver());
}

//  void QGeoRouteSegmentPrivate::setManeuver(const QGeoManeuver &maneuver)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate11setManeuverERK12QGeoManeuver(
    QGeoRouteSegmentPrivate *self,
    const QGeoManeuver *maneuver) {
  self->setManeuver(*maneuver);
}

//  QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>
//      QGeoRouteSegmentPrivate::nextRouteSegment() const
extern "C" Q_DECL_EXPORT
QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> *ritual_ZNK23QGeoRouteSegmentPrivate16nextRouteSegmentEv(
    const QGeoRouteSegmentPrivate *self) {
  return new QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>(
      self->nextRouteSegment());
}

//  void QGeoRouteSegmentPrivate::setNextRouteSegment(const
//      QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> &next)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivate19setNextRouteSegmentERK28QExplicitlySharedDataPointerIS_E(
    QGeoRouteSegmentPrivate *self,
    const QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> *next) {
  self->setNextRouteSegment(*next);
}

//  QGeoRouteSegmentPrivate::~QGeoRouteSegmentPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoRouteSegmentPrivateD1Ev(QGeoRouteSegmentPrivate *self) {
  delete self;
}

//  a QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> a ritual of
//      QGeoRouteSegmentPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoRouteSegmentPrivate__QExplicitlySharedDataPointer_QGeoRouteSegmentPrivate(
    QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate(const
//      QGeoRouteSegmentPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoRouteSegmentPrivate *ritual_ZN23QGeoRouteSegmentPrivateC1ERKS_(
    const QGeoRouteSegmentPrivate *other) {
  return new QGeoRouteSegmentPrivate(*other);
}

//  reads the data member bool QGeoRouteSegmentPrivate::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_23QGeoRouteSegmentPrivate7m_valid(
    QGeoRouteSegmentPrivate *self) {
  return self->m_valid;
}

//  writes the data member bool QGeoRouteSegmentPrivate::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate7m_valid(
    QGeoRouteSegmentPrivate *self,
    bool value) {
  self->m_valid = value;
}

//  reads the data member bool QGeoRouteSegmentPrivate::m_legLastSegment
extern "C" Q_DECL_EXPORT
bool ritual_get_23QGeoRouteSegmentPrivate16m_legLastSegment(
    QGeoRouteSegmentPrivate *self) {
  return self->m_legLastSegment;
}

//  writes the data member bool QGeoRouteSegmentPrivate::m_legLastSegment
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate16m_legLastSegment(
    QGeoRouteSegmentPrivate *self,
    bool value) {
  self->m_legLastSegment = value;
}

//  reads the data member int QGeoRouteSegmentPrivate::m_travelTime
extern "C" Q_DECL_EXPORT
int ritual_get_23QGeoRouteSegmentPrivate12m_travelTime(
    QGeoRouteSegmentPrivate *self) {
  return self->m_travelTime;
}

//  writes the data member int QGeoRouteSegmentPrivate::m_travelTime
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate12m_travelTime(
    QGeoRouteSegmentPrivate *self,
    int value) {
  self->m_travelTime = value;
}

//  reads the data member qreal QGeoRouteSegmentPrivate::m_distance
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QGeoRouteSegmentPrivate10m_distance(
    QGeoRouteSegmentPrivate *self) {
  return self->m_distance;
}

//  writes the data member qreal QGeoRouteSegmentPrivate::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate10m_distance(
    QGeoRouteSegmentPrivate *self,
    qreal value) {
  self->m_distance = value;
}

//  reads the data member QList<QGeoCoordinate>
//      QGeoRouteSegmentPrivate::m_path
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_get_23QGeoRouteSegmentPrivate6m_path(
    QGeoRouteSegmentPrivate *self) {
  return &self->m_path;
}

//  writes the data member QList<QGeoCoordinate>
//      QGeoRouteSegmentPrivate::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate6m_path(
    QGeoRouteSegmentPrivate *self,
    const QList<QGeoCoordinate> *value) {
  self->m_path = *value;
}

//  reads the data member QGeoManeuver QGeoRouteSegmentPrivate::m_maneuver
extern "C" Q_DECL_EXPORT
QGeoManeuver *ritual_get_23QGeoRouteSegmentPrivate10m_maneuver(
    QGeoRouteSegmentPrivate *self) {
  return &self->m_maneuver;
}

//  writes the data member QGeoManeuver QGeoRouteSegmentPrivate::m_maneuver
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoRouteSegmentPrivate10m_maneuver(
    QGeoRouteSegmentPrivate *self,
    const QGeoManeuver *value) {
  self->m_maneuver = *value;
}
