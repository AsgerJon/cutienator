//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>

//  void QSGGeometry::Point2D::set(float nx, float ny)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry7Point2D3setEff(
    QSGGeometry::Point2D *self,
    float nx,
    float ny) {
  self->set(nx, ny);
}

//  QSGGeometry::Point2D::~Point2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry7Point2DD1Ev(QSGGeometry::Point2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGGeometry::Point2D::Point2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::Point2D *ritual_ZN11QSGGeometry7Point2DC1Ev() {
  return new QSGGeometry::Point2D();
}

//  QSGGeometry::Point2D::Point2D(const QSGGeometry::Point2D &other)
extern "C" Q_DECL_EXPORT
QSGGeometry::Point2D *ritual_ZN11QSGGeometry7Point2DC1ERKS0_(
    const QSGGeometry::Point2D *other) {
  return new QSGGeometry::Point2D(*other);
}

//  reads the data member float QSGGeometry::Point2D::x
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry7Point2D1x(QSGGeometry::Point2D *self) {
  return self->x;
}

//  writes the data member float QSGGeometry::Point2D::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry7Point2D1x(
    QSGGeometry::Point2D *self,
    float value) {
  self->x = value;
}

//  reads the data member float QSGGeometry::Point2D::y
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry7Point2D1y(QSGGeometry::Point2D *self) {
  return self->y;
}

//  writes the data member float QSGGeometry::Point2D::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry7Point2D1y(
    QSGGeometry::Point2D *self,
    float value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry::Point2D, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_Point2D() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::Point2D>());
}
