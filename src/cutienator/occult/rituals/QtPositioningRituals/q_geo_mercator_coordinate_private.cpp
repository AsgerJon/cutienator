//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeocoordinate_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeocoordinate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoMercatorCoordinatePrivate::QGeoMercatorCoordinatePrivate()
extern "C" Q_DECL_EXPORT
QGeoMercatorCoordinatePrivate *ritual_ZN29QGeoMercatorCoordinatePrivateC1Ev() {
  return new QGeoMercatorCoordinatePrivate();
}

//  QGeoMercatorCoordinatePrivate::QGeoMercatorCoordinatePrivate(const
//      QGeoMercatorCoordinatePrivate &other)
extern "C" Q_DECL_EXPORT
QGeoMercatorCoordinatePrivate *ritual_ZN29QGeoMercatorCoordinatePrivateC1ERKS_(
    const QGeoMercatorCoordinatePrivate *other) {
  return new QGeoMercatorCoordinatePrivate(*other);
}

//  QGeoMercatorCoordinatePrivate::~QGeoMercatorCoordinatePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoMercatorCoordinatePrivateD1Ev(
    QGeoMercatorCoordinatePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member double QGeoMercatorCoordinatePrivate::m_mercatorX
extern "C" Q_DECL_EXPORT
double ritual_get_29QGeoMercatorCoordinatePrivate11m_mercatorX(
    QGeoMercatorCoordinatePrivate *self) {
  return self->m_mercatorX;
}

//  writes the data member double QGeoMercatorCoordinatePrivate::m_mercatorX
extern "C" Q_DECL_EXPORT
void ritual_set_29QGeoMercatorCoordinatePrivate11m_mercatorX(
    QGeoMercatorCoordinatePrivate *self,
    double value) {
  self->m_mercatorX = value;
}

//  reads the data member double QGeoMercatorCoordinatePrivate::m_mercatorY
extern "C" Q_DECL_EXPORT
double ritual_get_29QGeoMercatorCoordinatePrivate11m_mercatorY(
    QGeoMercatorCoordinatePrivate *self) {
  return self->m_mercatorY;
}

//  writes the data member double QGeoMercatorCoordinatePrivate::m_mercatorY
extern "C" Q_DECL_EXPORT
void ritual_set_29QGeoMercatorCoordinatePrivate11m_mercatorY(
    QGeoMercatorCoordinatePrivate *self,
    double value) {
  self->m_mercatorY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMercatorCoordinatePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMercatorCoordinatePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoMercatorCoordinatePrivate>());
}
