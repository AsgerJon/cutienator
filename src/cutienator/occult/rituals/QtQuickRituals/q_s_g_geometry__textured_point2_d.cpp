//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>

//  void QSGGeometry::TexturedPoint2D::set(float nx, float ny, float ntx,
//      float nty)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry15TexturedPoint2D3setEffff(
    QSGGeometry::TexturedPoint2D *self,
    float nx,
    float ny,
    float ntx,
    float nty) {
  self->set(nx, ny, ntx, nty);
}

//  QSGGeometry::TexturedPoint2D::~TexturedPoint2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry15TexturedPoint2DD1Ev(
    QSGGeometry::TexturedPoint2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGGeometry::TexturedPoint2D::TexturedPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::TexturedPoint2D *ritual_ZN11QSGGeometry15TexturedPoint2DC1Ev() {
  return new QSGGeometry::TexturedPoint2D();
}

//  QSGGeometry::TexturedPoint2D::TexturedPoint2D(const
//      QSGGeometry::TexturedPoint2D &other)
extern "C" Q_DECL_EXPORT
QSGGeometry::TexturedPoint2D *ritual_ZN11QSGGeometry15TexturedPoint2DC1ERKS0_(
    const QSGGeometry::TexturedPoint2D *other) {
  return new QSGGeometry::TexturedPoint2D(*other);
}

//  reads the data member float QSGGeometry::TexturedPoint2D::x
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry15TexturedPoint2D1x(
    QSGGeometry::TexturedPoint2D *self) {
  return self->x;
}

//  writes the data member float QSGGeometry::TexturedPoint2D::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry15TexturedPoint2D1x(
    QSGGeometry::TexturedPoint2D *self,
    float value) {
  self->x = value;
}

//  reads the data member float QSGGeometry::TexturedPoint2D::y
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry15TexturedPoint2D1y(
    QSGGeometry::TexturedPoint2D *self) {
  return self->y;
}

//  writes the data member float QSGGeometry::TexturedPoint2D::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry15TexturedPoint2D1y(
    QSGGeometry::TexturedPoint2D *self,
    float value) {
  self->y = value;
}

//  reads the data member float QSGGeometry::TexturedPoint2D::tx
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry15TexturedPoint2D2tx(
    QSGGeometry::TexturedPoint2D *self) {
  return self->tx;
}

//  writes the data member float QSGGeometry::TexturedPoint2D::tx
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry15TexturedPoint2D2tx(
    QSGGeometry::TexturedPoint2D *self,
    float value) {
  self->tx = value;
}

//  reads the data member float QSGGeometry::TexturedPoint2D::ty
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry15TexturedPoint2D2ty(
    QSGGeometry::TexturedPoint2D *self) {
  return self->ty;
}

//  writes the data member float QSGGeometry::TexturedPoint2D::ty
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry15TexturedPoint2D2ty(
    QSGGeometry::TexturedPoint2D *self,
    float value) {
  self->ty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry::TexturedPoint2D, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_TexturedPoint2D() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::TexturedPoint2D>());
}
