//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopath_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qlist.h>

//  QGeoPathPrivateEager::QGeoPathPrivateEager()
extern "C" Q_DECL_EXPORT
QGeoPathPrivateEager *ritual_ZN20QGeoPathPrivateEagerC1Ev() {
  return new QGeoPathPrivateEager();
}

//  QGeoPathPrivateEager::QGeoPathPrivateEager(const QList<QGeoCoordinate>
//      &path, const qreal width)
extern "C" Q_DECL_EXPORT
QGeoPathPrivateEager *ritual_ZN20QGeoPathPrivateEagerC1ERK5QListI14QGeoCoordinateEd(
    const QList<QGeoCoordinate> *path,
    qreal width) {
  return new QGeoPathPrivateEager(*path, width);
}

//  QGeoPathPrivateEager::QGeoPathPrivateEager(const QGeoPathPrivateEager
//      &other)
extern "C" Q_DECL_EXPORT
QGeoPathPrivateEager *ritual_ZN20QGeoPathPrivateEagerC1ERKS_(
    const QGeoPathPrivateEager *other) {
  return new QGeoPathPrivateEager(*other);
}

//  QGeoPathPrivateEager::~QGeoPathPrivateEager()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoPathPrivateEagerD1Ev(QGeoPathPrivateEager *self) {
  delete self;
}

//  QGeoShapePrivate *QGeoPathPrivateEager::clone() const
extern "C" Q_DECL_EXPORT
QGeoShapePrivate *ritual_ZNK20QGeoPathPrivateEager5cloneEv(
    const QGeoPathPrivateEager *self) {
  return self->clone();
}

//  void QGeoPathPrivateEager::translate(double degreesLatitude, double
//      degreesLongitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoPathPrivateEager9translateEdd(
    QGeoPathPrivateEager *self,
    double degreesLatitude,
    double degreesLongitude) {
  self->translate(degreesLatitude, degreesLongitude);
}

//  void QGeoPathPrivateEager::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoPathPrivateEager9markDirtyEv(
    QGeoPathPrivateEager *self) {
  self->markDirty();
}

//  void QGeoPathPrivateEager::addCoordinate(const QGeoCoordinate
//      &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoPathPrivateEager13addCoordinateERK14QGeoCoordinate(
    QGeoPathPrivateEager *self,
    const QGeoCoordinate *coordinate) {
  self->addCoordinate(*coordinate);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<double> QGeoPathPrivateEager::m_deltaXs
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_20QGeoPathPrivateEager9m_deltaXs(
    QGeoPathPrivateEager *self) {
  return &self->m_deltaXs;
}

//  writes the data member QList<double> QGeoPathPrivateEager::m_deltaXs
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoPathPrivateEager9m_deltaXs(
    QGeoPathPrivateEager *self,
    const QList<double> *value) {
  self->m_deltaXs = *value;
}

//  reads the data member double QGeoPathPrivateEager::m_minX
extern "C" Q_DECL_EXPORT
double ritual_get_20QGeoPathPrivateEager6m_minX(QGeoPathPrivateEager *self) {
  return self->m_minX;
}

//  writes the data member double QGeoPathPrivateEager::m_minX
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoPathPrivateEager6m_minX(
    QGeoPathPrivateEager *self,
    double value) {
  self->m_minX = value;
}

//  reads the data member double QGeoPathPrivateEager::m_maxX
extern "C" Q_DECL_EXPORT
double ritual_get_20QGeoPathPrivateEager6m_maxX(QGeoPathPrivateEager *self) {
  return self->m_maxX;
}

//  writes the data member double QGeoPathPrivateEager::m_maxX
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoPathPrivateEager6m_maxX(
    QGeoPathPrivateEager *self,
    double value) {
  self->m_maxX = value;
}

//  reads the data member double QGeoPathPrivateEager::m_minLati
extern "C" Q_DECL_EXPORT
double ritual_get_20QGeoPathPrivateEager9m_minLati(
    QGeoPathPrivateEager *self) {
  return self->m_minLati;
}

//  writes the data member double QGeoPathPrivateEager::m_minLati
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoPathPrivateEager9m_minLati(
    QGeoPathPrivateEager *self,
    double value) {
  self->m_minLati = value;
}

//  reads the data member double QGeoPathPrivateEager::m_maxLati
extern "C" Q_DECL_EXPORT
double ritual_get_20QGeoPathPrivateEager9m_maxLati(
    QGeoPathPrivateEager *self) {
  return self->m_maxLati;
}

//  writes the data member double QGeoPathPrivateEager::m_maxLati
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoPathPrivateEager9m_maxLati(
    QGeoPathPrivateEager *self,
    double value) {
  self->m_maxLati = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPathPrivateEager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPathPrivateEager() {
  return new QMetaType(QMetaType::fromType<QGeoPathPrivateEager>());
}
