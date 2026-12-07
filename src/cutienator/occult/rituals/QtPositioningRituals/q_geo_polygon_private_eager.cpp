//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopolygon_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopolygon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qlist.h>

//  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager()
extern "C" Q_DECL_EXPORT
QGeoPolygonPrivateEager *ritual_ZN23QGeoPolygonPrivateEagerC1Ev() {
  return new QGeoPolygonPrivateEager();
}

//  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
//      QList<QGeoCoordinate> &path)
extern "C" Q_DECL_EXPORT
QGeoPolygonPrivateEager *ritual_ZN23QGeoPolygonPrivateEagerC1ERK5QListI14QGeoCoordinateE(
    const QList<QGeoCoordinate> *path) {
  return new QGeoPolygonPrivateEager(*path);
}

//  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
//      QGeoPolygonPrivateEager &other)
extern "C" Q_DECL_EXPORT
QGeoPolygonPrivateEager *ritual_ZN23QGeoPolygonPrivateEagerC1ERKS_(
    const QGeoPolygonPrivateEager *other) {
  return new QGeoPolygonPrivateEager(*other);
}

//  QGeoPolygonPrivateEager::~QGeoPolygonPrivateEager()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPolygonPrivateEagerD1Ev(QGeoPolygonPrivateEager *self) {
  delete self;
}

//  QGeoShapePrivate *QGeoPolygonPrivateEager::clone() const
extern "C" Q_DECL_EXPORT
QGeoShapePrivate *ritual_ZNK23QGeoPolygonPrivateEager5cloneEv(
    const QGeoPolygonPrivateEager *self) {
  return self->clone();
}

//  void QGeoPolygonPrivateEager::translate(double degreesLatitude, double
//      degreesLongitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPolygonPrivateEager9translateEdd(
    QGeoPolygonPrivateEager *self,
    double degreesLatitude,
    double degreesLongitude) {
  self->translate(degreesLatitude, degreesLongitude);
}

//  void QGeoPolygonPrivateEager::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPolygonPrivateEager9markDirtyEv(
    QGeoPolygonPrivateEager *self) {
  self->markDirty();
}

//  void QGeoPolygonPrivateEager::addCoordinate(const QGeoCoordinate
//      &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPolygonPrivateEager13addCoordinateERK14QGeoCoordinate(
    QGeoPolygonPrivateEager *self,
    const QGeoCoordinate *coordinate) {
  self->addCoordinate(*coordinate);
}

//  void QGeoPolygonPrivateEager::updateBoundingBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPolygonPrivateEager17updateBoundingBoxEv(
    QGeoPolygonPrivateEager *self) {
  self->updateBoundingBox();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<double> QGeoPolygonPrivateEager::m_deltaXs
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_23QGeoPolygonPrivateEager9m_deltaXs(
    QGeoPolygonPrivateEager *self) {
  return &self->m_deltaXs;
}

//  writes the data member QList<double> QGeoPolygonPrivateEager::m_deltaXs
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPolygonPrivateEager9m_deltaXs(
    QGeoPolygonPrivateEager *self,
    const QList<double> *value) {
  self->m_deltaXs = *value;
}

//  reads the data member double QGeoPolygonPrivateEager::m_minX
extern "C" Q_DECL_EXPORT
double ritual_get_23QGeoPolygonPrivateEager6m_minX(
    QGeoPolygonPrivateEager *self) {
  return self->m_minX;
}

//  writes the data member double QGeoPolygonPrivateEager::m_minX
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPolygonPrivateEager6m_minX(
    QGeoPolygonPrivateEager *self,
    double value) {
  self->m_minX = value;
}

//  reads the data member double QGeoPolygonPrivateEager::m_maxX
extern "C" Q_DECL_EXPORT
double ritual_get_23QGeoPolygonPrivateEager6m_maxX(
    QGeoPolygonPrivateEager *self) {
  return self->m_maxX;
}

//  writes the data member double QGeoPolygonPrivateEager::m_maxX
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPolygonPrivateEager6m_maxX(
    QGeoPolygonPrivateEager *self,
    double value) {
  self->m_maxX = value;
}

//  reads the data member double QGeoPolygonPrivateEager::m_minLati
extern "C" Q_DECL_EXPORT
double ritual_get_23QGeoPolygonPrivateEager9m_minLati(
    QGeoPolygonPrivateEager *self) {
  return self->m_minLati;
}

//  writes the data member double QGeoPolygonPrivateEager::m_minLati
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPolygonPrivateEager9m_minLati(
    QGeoPolygonPrivateEager *self,
    double value) {
  self->m_minLati = value;
}

//  reads the data member double QGeoPolygonPrivateEager::m_maxLati
extern "C" Q_DECL_EXPORT
double ritual_get_23QGeoPolygonPrivateEager9m_maxLati(
    QGeoPolygonPrivateEager *self) {
  return self->m_maxLati;
}

//  writes the data member double QGeoPolygonPrivateEager::m_maxLati
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPolygonPrivateEager9m_maxLati(
    QGeoPolygonPrivateEager *self,
    double value) {
  self->m_maxLati = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPolygonPrivateEager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPolygonPrivateEager() {
  return new QMetaType(QMetaType::fromType<QGeoPolygonPrivateEager>());
}
