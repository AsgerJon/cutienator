//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoprojection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoprojection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoprojection_p.h>
#include <QtCore/QSize>
#include <QtGui/QMatrix4x4>
#include <QtPositioning/QGeoPolygon>
#include <QtPositioning/QGeoRectangle>
#include <QtPositioning/private/qwebmercator_p.h>
#include <QtPositioning/private/qlocationutils_p.h>
#include <QtPositioning/private/qclipperutils_p.h>
#include <cmath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 847, as _ZN25QGeoProjectionWebMercator5PlaneC1Ev
inline QGeoProjectionWebMercator::Plane::Plane()
{

}

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 852, as _ZN25QGeoProjectionWebMercator5PlaneC1ERK15QDoubleVector3DS3_
inline QGeoProjectionWebMercator::Plane::Plane(const QDoubleVector3D &planePoint, const QDoubleVector3D &planeNormal)
    :   m_point(planePoint), m_normal(planeNormal.normalized()) { }

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 855, as _ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK15QDoubleVector3DS3_
inline QDoubleVector3D QGeoProjectionWebMercator::Plane::lineIntersection(const QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection) const
{
    double s;
    return lineIntersection(linePoint, lineDirection, s);
}

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 861, as _ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK15QDoubleVector3DS3_Rd
inline QDoubleVector3D QGeoProjectionWebMercator::Plane::lineIntersection(const QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection, double &s) const
{
    QDoubleVector3D w = linePoint - m_point;
    // s = -n.dot(w) / n.dot(u).  p = p0 + su; u is lineDirection
    s = QDoubleVector3D::dotProduct(-m_normal, w) / QDoubleVector3D::dotProduct(m_normal, lineDirection);
    return linePoint + lineDirection * s;
}

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 883, as _ZNK25QGeoProjectionWebMercator5Plane7isValidEv
inline bool QGeoProjectionWebMercator::Plane::isValid() const
{
    return (m_normal.length() > 0.5);
}
//  -----------------------------------------------------------------------

//  QGeoProjectionWebMercator::Plane::Plane()
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Plane *ritual_ZN25QGeoProjectionWebMercator5PlaneC1Ev() {
  return new QGeoProjectionWebMercator::Plane();
}

//  QGeoProjectionWebMercator::Plane::Plane(const QDoubleVector3D
//      &planePoint, const QDoubleVector3D &planeNormal)
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Plane *ritual_ZN25QGeoProjectionWebMercator5PlaneC1ERK15QDoubleVector3DS3_(
    const QDoubleVector3D *planePoint,
    const QDoubleVector3D *planeNormal) {
  return new QGeoProjectionWebMercator::Plane(*planePoint, *planeNormal);
}

//  QDoubleVector3D QGeoProjectionWebMercator::Plane::lineIntersection(const
//      QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection)
//      const
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK15QDoubleVector3DS3_(
    const QGeoProjectionWebMercator::Plane *self,
    const QDoubleVector3D *linePoint,
    const QDoubleVector3D *lineDirection) {
  return new QDoubleVector3D(
      self->lineIntersection(
          *linePoint,
          *lineDirection));
}

//  QDoubleVector3D QGeoProjectionWebMercator::Plane::lineIntersection(const
//      QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection,
//      double &s) const
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK15QDoubleVector3DS3_Rd(
    const QGeoProjectionWebMercator::Plane *self,
    const QDoubleVector3D *linePoint,
    const QDoubleVector3D *lineDirection,
    double *s) {
  return new QDoubleVector3D(
      self->lineIntersection(
          *linePoint,
          *lineDirection,
          *s));
}

//  bool QGeoProjectionWebMercator::Plane::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QGeoProjectionWebMercator5Plane7isValidEv(
    const QGeoProjectionWebMercator::Plane *self) {
  return self->isValid();
}

//  QGeoProjectionWebMercator::Plane::~Plane()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator5PlaneD1Ev(
    QGeoProjectionWebMercator::Plane *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoProjectionWebMercator::Plane::Plane(const
//      QGeoProjectionWebMercator::Plane &other)
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Plane *ritual_ZN25QGeoProjectionWebMercator5PlaneC1ERKS0_(
    const QGeoProjectionWebMercator::Plane *other) {
  return new QGeoProjectionWebMercator::Plane(*other);
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::Plane::m_point
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator5Plane7m_point(
    QGeoProjectionWebMercator::Plane *self) {
  return &self->m_point;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::Plane::m_point
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator5Plane7m_point(
    QGeoProjectionWebMercator::Plane *self,
    const QDoubleVector3D *value) {
  self->m_point = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::Plane::m_normal
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator5Plane8m_normal(
    QGeoProjectionWebMercator::Plane *self) {
  return &self->m_normal;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::Plane::m_normal
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator5Plane8m_normal(
    QGeoProjectionWebMercator::Plane *self,
    const QDoubleVector3D *value) {
  self->m_normal = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoProjectionWebMercator::Plane, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoProjectionWebMercator_Plane() {
  return new QMetaType(QMetaType::fromType<QGeoProjectionWebMercator::Plane>());
}
