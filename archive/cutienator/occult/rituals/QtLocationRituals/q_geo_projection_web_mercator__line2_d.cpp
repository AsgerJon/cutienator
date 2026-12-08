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
#include <QtPositioning/private/qdoublevector2d_p.h>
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

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 825, as _ZN25QGeoProjectionWebMercator6Line2DC1Ev
inline QGeoProjectionWebMercator::Line2D::Line2D()
{

}

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 830, as _ZN25QGeoProjectionWebMercator6Line2DC1ERK15QDoubleVector2DS3_
inline QGeoProjectionWebMercator::Line2D::Line2D(const QDoubleVector2D &linePoint, const QDoubleVector2D &lineDirection)
    :   m_point(linePoint), m_direction(lineDirection.normalized())
{

}

//  from ../qtlocation/src/location/maps/qgeoprojection.cpp, line 836, as _ZNK25QGeoProjectionWebMercator6Line2D7isValidEv
inline bool QGeoProjectionWebMercator::Line2D::isValid() const
{
    return (m_direction.length() > 0.5);
}
//  -----------------------------------------------------------------------

//  QGeoProjectionWebMercator::Line2D::Line2D()
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Line2D *ritual_ZN25QGeoProjectionWebMercator6Line2DC1Ev() {
  return new QGeoProjectionWebMercator::Line2D();
}

//  QGeoProjectionWebMercator::Line2D::Line2D(const QDoubleVector2D
//      &linePoint, const QDoubleVector2D &lineDirection)
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Line2D *ritual_ZN25QGeoProjectionWebMercator6Line2DC1ERK15QDoubleVector2DS3_(
    const QDoubleVector2D *linePoint,
    const QDoubleVector2D *lineDirection) {
  return new QGeoProjectionWebMercator::Line2D(*linePoint, *lineDirection);
}

//  bool QGeoProjectionWebMercator::Line2D::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QGeoProjectionWebMercator6Line2D7isValidEv(
    const QGeoProjectionWebMercator::Line2D *self) {
  return self->isValid();
}

//  QGeoProjectionWebMercator::Line2D::~Line2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator6Line2DD1Ev(
    QGeoProjectionWebMercator::Line2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoProjectionWebMercator::Line2D::Line2D(const
//      QGeoProjectionWebMercator::Line2D &other)
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Line2D *ritual_ZN25QGeoProjectionWebMercator6Line2DC1ERKS0_(
    const QGeoProjectionWebMercator::Line2D *other) {
  return new QGeoProjectionWebMercator::Line2D(*other);
}

//  reads the data member QDoubleVector2D
//      QGeoProjectionWebMercator::Line2D::m_point
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_get_25QGeoProjectionWebMercator6Line2D7m_point(
    QGeoProjectionWebMercator::Line2D *self) {
  return &self->m_point;
}

//  writes the data member QDoubleVector2D
//      QGeoProjectionWebMercator::Line2D::m_point
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator6Line2D7m_point(
    QGeoProjectionWebMercator::Line2D *self,
    const QDoubleVector2D *value) {
  self->m_point = *value;
}

//  reads the data member QDoubleVector2D
//      QGeoProjectionWebMercator::Line2D::m_direction
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_get_25QGeoProjectionWebMercator6Line2D11m_direction(
    QGeoProjectionWebMercator::Line2D *self) {
  return &self->m_direction;
}

//  writes the data member QDoubleVector2D
//      QGeoProjectionWebMercator::Line2D::m_direction
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator6Line2D11m_direction(
    QGeoProjectionWebMercator::Line2D *self,
    const QDoubleVector2D *value) {
  self->m_direction = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoProjectionWebMercator::Line2D, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoProjectionWebMercator_Line2D() {
  return new QMetaType(QMetaType::fromType<QGeoProjectionWebMercator::Line2D>());
}
